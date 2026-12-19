"""MG-REL-04 local-memory growth, matched controls and resumable cheap rows."""
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
import argparse
import json
import sys
import time

import numpy as np

HERE = Path(__file__).resolve().parent
PARENT = HERE.parent / "mg-rel-03"
sys.path.insert(0, str(PARENT))
import run
import trap_audit

DATA = HERE / "data"
FAMILY = 8
HISTORIES = tuple(range(121, 127))
PAIRS = ((75, 10), (75, 25), (50, 25), (25, 50))
ROOTS = (0, 1)
BRANCHES = ("candidate", "balanced", "identity", "shuffle")
GENERATIONS = (3, 4, 5, 6, 7)
TARGETS = (174, 1038, 6222, 37326, 223950)


def rng(rep, stream, model=None):
    return run.seed(FAMILY, rep, stream, model)


def configure():
    run.core.rng = lambda model, rep, stream: rng(rep, stream, model)
    run.model_number = lambda family, model: model
    trap_audit.HERE = HERE


def pair_code(pair):
    return 100 * pair[0] + pair[1]


def folder(pair, root, rep, branch):
    name = f"q{pair[0]:03}-e{pair[1]:03}-r{root}" if pair else "reference"
    return DATA / f"{name}-h{rep}-{branch}"


def namespace(pair, root):
    # Common diagnostic randomness within a matched candidate/control set.
    return 100000 + 2 * pair_code(pair) + root if pair else 90000


class TaggedGraph:
    """Stable edge ordering and local incidence sets; boundary degrees are invariant."""

    def __init__(self, root):
        self.edges = [(0, 1)]
        self.tags = {(0, 1): root}
        self.incident = [{(0, 1)}, {(0, 1)}]
        self.n = 2
        self.d_count = root
        self.interface_sum = 0.0

    def neighbors(self, edge):
        u, v = edge
        return (self.incident[u] | self.incident[v]) - {edge}

    def line_degree(self, edge):
        return len(self.incident[edge[0]]) + len(self.incident[edge[1]]) - 2

    def contribution(self, edge, other):
        return ((self.tags[other] - self.tags[edge]) *
                (1 / self.line_degree(edge) - 1 / self.line_degree(other)))

    @property
    def delta(self):
        return self.interface_sum / len(self.edges)

    def replace(self, index, birth):
        edge = self.edges[index]
        old_tag = self.tags[edge]
        self.interface_sum -= sum(self.contribution(edge, f) for f in self.neighbors(edge))
        old_degrees = [len(self.incident[v]) for v in edge]
        for v in edge:
            self.incident[v].remove(edge)
        self.edges[index] = self.edges[-1]
        self.edges.pop()
        del self.tags[edge]
        patch, next_n = run.insert(edge, run.GADGETS["D" if birth else "T"][0], self.n)
        self.incident.extend(set() for _ in range(next_n - self.n))
        # Preserve the source insertion orientation and list order exactly.
        self.edges.extend(patch)
        for child in patch:
            self.tags[child] = birth
            for v in child:
                self.incident[v].add(child)
        assert old_degrees == [len(self.incident[v]) for v in edge]
        patch_set = set(patch)
        for e in patch:
            for f in self.neighbors(e):
                if f not in patch_set or e < f:
                    self.interface_sum += self.contribution(e, f)
        self.d_count += 6 * birth - old_tag
        self.n = next_n

    def check(self):
        # Independently recompute the pair and row-kernel identities at saved sizes.
        assert len(self.edges) == len(self.tags)
        assert self.d_count == sum(self.tags.values())
        assert all(1 <= len(s) <= 3 for s in self.incident)
        pair_sum = 0.0
        row_sum = 0.0
        for e in self.edges:
            neighbors = self.neighbors(e)
            if neighbors:
                row_sum += sum(self.tags[f] for f in neighbors) / len(neighbors) - self.tags[e]
                pair_sum += sum(self.contribution(e, f) for f in neighbors if e < f)
        count = len(self.edges)
        assert abs(pair_sum / count - self.delta) < 1e-10
        assert abs(row_sum / count - self.delta) < 1e-10
        return dict(pair_delta=pair_sum / count, kernel_delta=row_sum / count)


def growth(pair, root, rep, branch, sequence=None, targets=TARGETS):
    graph = TaggedGraph(root)
    edge_rng, branch_rng, neighbor_rng, accept_rng = (rng(rep, i) for i in range(4))
    events = []
    counts = Counter()
    cumulative = dict(interface=0.0, innovation=0.0, realized=0.0)
    for target in targets:
        while graph.n < target:
            index = int(edge_rng.integers(len(graph.edges)))
            edge = graph.edges[index]
            parent = graph.tags[edge]
            birth = parent
            n_edges = len(graph.edges)
            share = graph.d_count / n_edges
            if branch in BRANCHES[:3]:
                q, epsilon = (v / 100 for v in pair)
                factor = 6 * (1 - q) / (n_edges + 5)
                cumulative["interface"] += factor * (1 - epsilon) * graph.delta if branch == "candidate" else 0.0
                cumulative["innovation"] += factor * epsilon * (1 - 2 * share)
                inheritance, innovation = branch_rng.random(2)
                # Always consume one uniform neighbor and one acceptance draw.
                proposal, acceptance = neighbor_rng.random(), accept_rng.random()
                if inheritance < q:
                    counts["inherit"] += 1
                elif innovation < epsilon:
                    birth = 1 - parent
                    counts["flip"] += 1
                elif branch == "identity":
                    counts["identity"] += 1
                else:
                    adjacent = sorted(graph.neighbors(edge))
                    if adjacent:
                        other = adjacent[int(proposal * len(adjacent))]
                        if branch == "balanced" and acceptance >= min(1.0, len(adjacent) / graph.line_degree(other)):
                            counts["rejected"] += 1
                        else:
                            birth = graph.tags[other]
                            counts["copy"] += 1
                    else:
                        counts["isolated"] += 1
            elif branch == "shuffle":
                birth = int(sequence[len(events)])
            else:
                assert branch in ("pure_d", "pure_t")
                birth = int(branch == "pure_d")
            graph.replace(index, birth)
            cumulative["realized"] += graph.d_count / len(graph.edges) - share
            events.append(birth)
        assert graph.n == target
        checks = graph.check()
        yield graph.n, graph.edges.copy(), np.asarray(events, dtype=np.uint8), dict(
            active_D_count=graph.d_count, active_D_share=graph.d_count / len(graph.edges),
            delta=graph.delta, delta_checks=checks, branch_counts=dict(counts),
            cumulative_drift=dict(cumulative), drift_residual=cumulative["realized"] - cumulative["interface"] - cumulative["innovation"] if branch in BRANCHES[:3] else None,
        )


def matched_sequence(events, rep, targets=TARGETS):
    shuffled = events.copy()
    generator = rng(rep, 4)
    start = 0
    for n in targets:
        stop = (n - 2) // 4
        shuffled[start:stop] = generator.permutation(events[start:stop])
        assert shuffled[start:stop].sum() == events[start:stop].sum()
        start = stop
    return shuffled


def atomic_sequence(path, events):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    with tmp.open("wb") as stream:
        np.save(stream, events)
    tmp.replace(path)
    run.atomic_json(path.with_suffix(".json"), dict(sha256=run.hash_file(path), count=len(events), D_count=int(events.sum())))


def load_sequence(path):
    manifest = load_row(path.with_suffix(".json"))
    if not path.exists() or manifest is None:
        return None
    assert manifest["sha256"] == run.hash_file(path)
    events = np.load(path)
    assert len(events) == manifest["count"] and int(events.sum()) == manifest["D_count"]
    return events


def expected_paths(pair, root, rep, branch, max_generation=7):
    directory = folder(pair, root, rep, branch)
    for g in GENERATIONS[:max_generation - 2]:
        for tag in ("base", "10"):
            yield directory / f"g{g}-{tag}.json"


def load_row(path):
    return json.loads(path.read_text()) if path.exists() else None


def done(path):
    row = load_row(path)
    if row is None:
        return False
    if row["status"] == "BLOCKED":
        return True
    if row["status"] != "COMPUTED":
        return False
    assert run.hash_file(path.with_suffix(".npz")) == row["snapshot_sha256"]
    if row["generation"] in (6, 7):
        audit = load_row(path.with_name(path.stem + "-trap.json"))
        return audit is not None
    return True


def history(pair, root, rep, branch, max_generation):
    configure()
    start = time.monotonic()
    directory = folder(pair, root, rep, branch)
    targets = TARGETS[:max_generation - 2]
    sequence_name = f"sequence-g{max_generation}.npy"
    prior = None
    if branch == "shuffle":
        # Reconstruct candidate on the same RNG stream if its sequence is not yet saved.
        source = folder(pair, root, rep, "candidate") / sequence_name
        prior = load_sequence(source)
        if prior is None:
            for _, _, prior, _ in growth(pair, root, rep, "candidate", targets=targets):
                pass
        sequence = matched_sequence(prior, rep, targets)
    else:
        sequence = None
    model = namespace(pair, root)
    for g, (n, edges, events, local) in zip(GENERATIONS, growth(pair, root, rep, branch, sequence, targets)):
        if prior is not None:
            assert events.sum() == prior[:len(events)].sum()
        paths = [directory / f"g{g}-{tag}.json" for tag in ("base", "10")]
        if all(done(path) for path in paths):
            base = load_row(paths[0])
            assert base["D_count"] == int(events.sum())
            assert base["local"] == local
            if base["status"] == "COMPUTED":
                assert base["graph_sha256"] == run.hash_edges(edges)
            continue
        old_degree = np.bincount(np.asarray(edges).ravel(), minlength=n)
        perturb = run.core.Perturbation(edges, n, rng(rep, 10 + g, model))
        for fraction in (0., .02, .10):
            info = perturb.advance(fraction)
            if fraction == .02:
                intermediate = info
                continue
            path = paths[int(bool(fraction))]
            existing = load_row(path)
            if existing is None:
                row = dict(family=FAMILY, p=None, pair=pair, root=root, history=rep, branch=branch,
                           generation=g, fraction=fraction, perturbation=info, D_count=int(events.sum()),
                           total_substitutions=len(events), realized_p=float(events.mean()), local=local)
                if fraction:
                    row["intermediate_2_percent"] = intermediate
                if info["reached"]:
                    row.update(run.cheap(perturb.edges, n, model, rep, FAMILY, g))
                    assert np.array_equal(old_degree, np.bincount(np.asarray(perturb.edges).ravel(), minlength=n))
                    run.atomic_edges(path.with_suffix(".npz"), perturb.edges, n)
                    row["snapshot_sha256"] = run.hash_file(path.with_suffix(".npz"))
                    row["status"] = "COMPUTED"
                else:
                    row["status"] = "BLOCKED"
                run.atomic_json(path, row)
            else:
                row = existing
                assert row["D_count"] == int(events.sum())
                if row["status"] == "COMPUTED":
                    assert run.hash_edges(perturb.edges) == row["graph_sha256"]
                    assert run.hash_file(path.with_suffix(".npz")) == row["snapshot_sha256"]
            if g in (6, 7) and row["status"] == "COMPUTED":
                audit_path = path.with_name(path.stem + "-trap.json")
                if not audit_path.exists():
                    run.atomic_json(audit_path, trap_audit.audit(path))
    if max_generation == 7:
        assert np.array_equal(load_sequence(directory / "sequence-g6.npy"), events[:(TARGETS[-2]-2)//4])
    atomic_sequence(directory / sequence_name, events)
    return dict(pair=pair, root=root, history=rep, branch=branch, max_generation=max_generation,
                seconds=time.monotonic() - start)


def tasks():
    for rep in HISTORIES:
        yield None, 0, rep, "pure_t"
        yield None, 1, rep, "pure_d"
        for pair in PAIRS:
            for root in ROOTS:
                for branch in BRANCHES:
                    yield pair, root, rep, branch


def complete(task, max_generation):
    return load_sequence(folder(*task) / f"sequence-g{max_generation}.npy") is not None and all(
        done(path) for path in expected_paths(*task, max_generation))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, choices=(1, 2, 3), default=3)
    parser.add_argument("--budget", type=float, default=540, help="Stop admitting new tasks after this many seconds.")
    parser.add_argument("--stage", choices=("breadth", "extension"), default="breadth")
    parser.add_argument("--status", action="store_true", help="Report checkpoint coverage without running measurements.")
    args = parser.parse_args()
    all_tasks = list(tasks())
    max_generation = 6 if args.stage == "breadth" else 7
    pending = [task for task in all_tasks if not complete(task, max_generation)]
    print(f"Completed {len(all_tasks)-len(pending)}/{len(all_tasks)} branch histories", flush=True)
    if args.status or not pending:
        return
    if max_generation == 7 and any(not complete(task, 6) for task in all_tasks):
        parser.error("Complete all breadth checkpoints before beginning the predeclared g7 extension.")
    start = time.monotonic()
    queue = iter(pending)
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        active = {}
        for _ in range(args.workers):
            task = next(queue, None)
            if task:
                active[pool.submit(history, *task, max_generation)] = task
        while active:
            future = next(as_completed(active))
            task = active.pop(future)
            try:
                print(json.dumps(future.result()), flush=True)
            except Exception as exc:
                print(json.dumps(dict(task=task, error=repr(exc))), flush=True)
                run.atomic_json(HERE / "failures" / f"{time.time_ns()}.json", dict(task=task, error=repr(exc)))
            if time.monotonic() - start < args.budget:
                task = next(queue, None)
                if task:
                    active[pool.submit(history, *task, max_generation)] = task
    print(f"Completed {sum(complete(task, max_generation) for task in all_tasks)}/{len(all_tasks)} branch histories", flush=True)


if __name__ == "__main__":
    main()
