"""MG5 task runner. Single task entry point for the campaign's shared scheduler."""
from collections import Counter, defaultdict
from pathlib import Path
import argparse
import hashlib
import json
import time

import numpy as np

import mechanisms as m

HERE = m.HERE
DATA = HERE / "data"


def task_folder(task):
    return DATA / task.key


def load_row(path):
    return json.loads(path.read_text()) if path.exists() else None


def sha_sequence(events):
    return hashlib.sha256(np.asarray(events, dtype=np.uint8).tobytes()).hexdigest()


def event_count(target):
    return (target-2)//4


def schedule_ages(task, tmax, edge_draw=None):
    """Replay topology-independent parent selection on an edge-birth-time list."""
    draw = m.rng(task, 0) if edge_draw is None else edge_draw
    ages = np.empty(tmax, dtype=np.int64)
    births = [0]
    for t in range(1, tmax+1):
        idx = int(draw.integers(len(births)))
        ages[t-1] = t-births[idx]
        births[idx] = births[-1]
        births.pop()
        births.extend([t]*6)
    return ages


def make_matched_sequence(task, events, targets=m.TARGETS):
    events = np.asarray(events, dtype=np.uint8)
    assert len(events) == event_count(targets[-1])
    shuffled = events.copy()
    rng = m.rng(task, 5 if task.kernel == "age_shuffle" else 4)
    ages = schedule_ages(task, len(events)) if task.kernel == "age_shuffle" else None
    strata = []
    start = 0
    for target in targets:
        stop = event_count(target)
        if ages is None:
            grouped = {"all": list(range(start, stop))}
        else:
            grouped = defaultdict(list)
            for i in range(start, stop):
                grouped[str(m.age_bin(int(ages[i])))].append(i)
        order = sorted(grouped, key=lambda group: int(group)) if ages is not None else ("all",)
        for age_class in order:
            idx = grouped[age_class]
            idx = np.asarray(idx, dtype=int)
            shuffled[idx] = rng.permutation(events[idx])
            assert shuffled[idx].sum() == events[idx].sum()
            strata.append(dict(start=start, stop=stop, age_bin=age_class, count=len(idx),
                               D_count=int(events[idx].sum()), changed=int(np.count_nonzero(shuffled[idx]!=events[idx]))))
        assert shuffled[start:stop].sum() == events[start:stop].sum()
        start = stop
    return shuffled, strata


def growth(task, targets=m.TARGETS, sequence=None, grammar=m.TD, edge_draw=None, detailed=True):
    if grammar.name != task.grammar:
        raise ValueError("Task and grammar definition disagree")
    if task.kernel in m.MATCHES and sequence is None:
        raise ValueError("Exact matched control needs its frozen sequence")
    graph = m.TrackedGraph(task.root, grammar)
    edge_rng = m.rng(task, 0) if edge_draw is None else edge_draw
    branch_rng, neighbor_rng, accept_rng = (m.rng(task, i) for i in (1, 2, 3))
    q, a, b = task.q/100, task.a/100, task.b/100
    events = []
    ages = []
    counts = Counter()
    cumulative = dict(innovation=0., copy=0., normalized_copy=0., asymmetric_copy_gate=0., realized=0.)
    exposure = dict(positive=0., negative=0., boundary=0., net=0.)
    for target in targets:
        while graph.n < target:
            index = int(edge_rng.integers(len(graph.edges)))
            edge = graph.edges[index]
            parent = graph.tags[edge]
            birth = parent
            M = len(graph.edges)
            share = graph.d_count/M
            ages.append(graph.parent_age(index))
            factor = 6/(M+5)/(m.LATTICE*M)
            for name in ("positive", "negative", "boundary"):
                exposure[name] += factor*graph.counts[name]
            exposure["net"] += 6/(M+5)*graph.delta
            if task.kernel in m.KERNELS:
                u, v = graph.masses(task.kernel)
                terms = m.drift_terms(q,a,b,share,u,v,M)
                for name, value in terms.items():
                    cumulative[name] += value
                inheritance, innovation = branch_rng.random(2)
                proposal, accept = neighbor_rng.random(), accept_rng.random()
                if inheritance < q:
                    counts["inherit"] += 1
                elif innovation < (b if parent else a):
                    birth = 1-parent
                    counts["flip_D_to_T" if parent else "flip_T_to_D"] += 1
                elif task.kernel == "identity":
                    counts["identity"] += 1
                else:
                    adjacent = sorted(graph.neighbors(edge))
                    if not adjacent:
                        counts["isolated"] += 1
                    else:
                        other = adjacent[int(proposal*len(adjacent))]
                        if accept >= m.acceptance(task.kernel, len(adjacent), graph.line_degree(other)):
                            counts["rejected"] += 1
                        else:
                            birth = graph.tags[other]
                            counts["copy"] += 1
                            if birth != parent:
                                counts["copy_D_to_T" if parent else "copy_T_to_D"] += 1
            elif task.kernel in m.MATCHES:
                birth = int(sequence[len(events)])
            else:
                birth = int(task.kernel == "pure_d")
            graph.replace(index, birth)
            cumulative["realized"] += graph.d_count/len(graph.edges)-share
            events.append(birth)
        assert graph.n == target
        interface = graph.verify(detailed=detailed)
        assert abs(exposure["net"]-(exposure["positive"]-exposure["negative"]+exposure["boundary"])) < 1e-10
        local = dict(active_D_count=graph.d_count, active_D_share=graph.d_count/len(graph.edges),
                     delta=graph.delta, interface=interface,
                     branch_counts=dict(counts), cumulative_drift=dict(cumulative),
                     cumulative_structure_exposure=dict(exposure),
                     drift_residual=cumulative["realized"]-cumulative["innovation"]-cumulative["copy"] if task.kernel in m.KERNELS else None,
                     frozen_graph_interventions=graph.frozen_intervention(q,a,b))
        if task.kernel == "identity":
            local["identity_exact_mean"] = m.identity_expected(task.root,q,a,b,len(events))
        yield graph.n, graph.edges.copy(), np.asarray(events, dtype=np.uint8), np.asarray(ages), local


def atomic_sequence(path, events, provenance=None):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    with tmp.open("wb") as stream:
        np.save(stream, events)
    tmp.replace(path)
    info = dict(sha256=m.mg4.run.hash_file(path), sequence_sha256=sha_sequence(events),
                count=len(events), D_count=int(events.sum()), provenance=provenance)
    m.mg4.run.atomic_json(path.with_suffix(".json"), info)
    return info


def load_sequence(path):
    info = load_row(path.with_suffix(".json"))
    if not path.exists() or info is None:
        return None
    assert m.mg4.run.hash_file(path) == info["sha256"]
    events = np.load(path)
    assert len(events) == info["count"] and int(events.sum()) == info["D_count"]
    assert sha_sequence(events) == info["sequence_sha256"]
    return events


def configure(task):
    m.mg4.run.core.rng = lambda model, history, stream: np.random.default_rng(np.random.SeedSequence(
        [20261222, task.family, history, stream, model, m.grammar_word(task.grammar)]))
    m.mg4.run.model_number = lambda family, model: model
    m.mg4.trap_audit.HERE = HERE


def growth_row_path(task, g):
    return task_folder(task)/f"g{g}-growth.json"


def cheap_path(task, g, tag):
    return task_folder(task)/f"g{g}-{tag}.json"


def expected_paths(task, gmax, metrics):
    for g in m.ALL_GENERATIONS[:gmax-2]:
        yield growth_row_path(task, g)
        if metrics == "cheap":
            for tag in ("base", "10"):
                yield cheap_path(task,g,tag)


def row_complete(path):
    row = load_row(path)
    if row is None:
        return False
    if path.stem.endswith("-growth"):
        return row["status"] == "COMPUTED"
    if row["status"] == "BLOCKED":
        return True
    if row["status"] != "COMPUTED":
        return False
    assert m.mg4.run.hash_file(path.with_suffix(".npz")) == row["snapshot_sha256"]
    return row["generation"] < 6 or path.with_name(path.stem+"-trap.json").exists()


def complete(task, gmax, metrics):
    sequence = task_folder(task)/f"sequence-g{gmax}.npy"
    return load_sequence(sequence) is not None and all(row_complete(path) for path in expected_paths(task,gmax,metrics))


def cheap_rows(task, g, n, edges, common):
    paths = [cheap_path(task,g,tag) for tag in ("base", "10")]
    if all(row_complete(p) for p in paths):
        row = load_row(paths[0])
        assert row["graph_sha256"] == common["graph_sha256"]
        return
    old_degree = np.bincount(np.asarray(edges).ravel(), minlength=n)
    perturb = m.mg4.run.core.Perturbation(edges,n,m.rng(task,10+g,diagnostic=True))
    for fraction in (0., .02, .10):
        info = perturb.advance(fraction)
        if fraction == .02:
            intermediate = info
            continue
        path = paths[int(bool(fraction))]
        row = load_row(path)
        if row is None:
            row = dict(common, fraction=fraction, perturbation=info)
            if fraction:
                row["intermediate_2_percent"] = intermediate
            if info["reached"]:
                row.update(m.mg4.run.cheap(perturb.edges,n,task.model_word,task.history,task.family,g))
                assert np.array_equal(old_degree,np.bincount(np.asarray(perturb.edges).ravel(),minlength=n))
                m.mg4.run.atomic_edges(path.with_suffix(".npz"),perturb.edges,n)
                row["snapshot_sha256"] = m.mg4.run.hash_file(path.with_suffix(".npz"))
                row["status"] = "COMPUTED"
            else:
                row["status"] = "BLOCKED"
            m.mg4.run.atomic_json(path,row)
        elif row["status"] == "COMPUTED":
            assert row["graph_sha256"] == m.mg4.run.hash_edges(perturb.edges)
            assert m.mg4.run.hash_file(path.with_suffix(".npz")) == row["snapshot_sha256"]
        if g >= 6 and row["status"] == "COMPUTED":
            audit = path.with_name(path.stem+"-trap.json")
            if not audit.exists():
                m.mg4.run.atomic_json(audit,m.mg4.trap_audit.audit(path))


def grammar_from_file(path):
    value = json.loads(Path(path).read_text())
    return m.Grammar(value["name"],tuple(tuple(e) for e in value["zero"]),tuple(tuple(e) for e in value["one"]))


def run_task(task, gmax=7, metrics="cheap", grammar=m.TD):
    if gmax not in m.ALL_GENERATIONS or metrics not in ("growth", "cheap"):
        raise ValueError("Expected gmax 3..9 and metrics growth/cheap")
    if gmax > 7 and metrics != "growth":
        raise ValueError("g8/g9 are benchmark-gated growth-only extensions")
    configure(task)
    start = time.monotonic()
    folder = task_folder(task)
    targets = m.targets_through(gmax)
    sequence = None
    provenance = None
    if task.kernel in m.MATCHES:
        source_path = task_folder(task.source)/f"sequence-g{gmax}.npy"
        source = load_sequence(source_path)
        if source is None:
            raise FileNotFoundError(f"Matched control requires completed source sequence {source_path}")
        sequence, strata = make_matched_sequence(task,source,targets)
        provenance = dict(source_task=task.source.as_dict(),source_sha256=sha_sequence(source),mode=task.kernel,strata=strata)
    for g,(n,edges,events,ages,local) in zip(m.ALL_GENERATIONS,growth(task,targets,sequence,grammar)):
        row_path = growth_row_path(task,g)
        graph_hash = m.mg4.run.hash_edges(edges)
        common = dict(task=task.as_dict(),family=task.family,p=None,history=task.history,root=task.root,branch=task.kernel,
                      generation=g,n=n,D_count=int(events.sum()),total_substitutions=len(events),realized_p=float(events.mean()),
                      graph_sha256=graph_hash,sequence_sha256=sha_sequence(events),local=local,status="COMPUTED",
                      parent_age_sha256=hashlib.sha256(np.asarray(ages,dtype="<i8").tobytes()).hexdigest())
        old = load_row(row_path)
        if old is not None:
            assert old == common, f"Growth replay disagrees with saved record {row_path}"
        else:
            m.mg4.run.atomic_json(row_path,common)
        if metrics == "cheap":
            cheap_rows(task,g,n,edges,common)
        previous = load_sequence(folder/f"sequence-g{g}.npy")
        if previous is not None:
            np.testing.assert_array_equal(previous,events)
        else:
            atomic_sequence(folder/f"sequence-g{g}.npy",events,provenance)
    return dict(task=task.as_dict(),gmax=gmax,metrics=metrics,seconds=time.monotonic()-start)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task-json", required=True, help="Path to one Task JSON object")
    parser.add_argument("--gmax", type=int, choices=m.ALL_GENERATIONS, default=7)
    parser.add_argument("--metrics", choices=("growth","cheap"), default="cheap")
    parser.add_argument("--grammar-json")
    parser.add_argument("--status", action="store_true")
    args = parser.parse_args()
    task = m.Task(**json.loads(Path(args.task_json).read_text()))
    grammar = grammar_from_file(args.grammar_json) if args.grammar_json else m.TD
    if args.status:
        print(json.dumps(dict(task=task.as_dict(),complete=complete(task,args.gmax,args.metrics))))
    else:
        print(json.dumps(run_task(task,args.gmax,args.metrics,grammar)),flush=True)


if __name__ == "__main__":
    main()
