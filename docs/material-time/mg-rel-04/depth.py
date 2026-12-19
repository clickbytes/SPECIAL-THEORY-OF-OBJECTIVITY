"""Conditional MG-REL-04 full G1 stage using the existing A4 numerical routines."""
from concurrent.futures import ProcessPoolExecutor, as_completed
from collections import Counter
import argparse
import json
import time

import numpy as np
from scipy.sparse import diags, eye
import successor as s
import summarize as cheap


def plan():
    depths = []
    for pair in s.PAIRS:
        for branch in s.BRANCHES:
            qualified = {root: [rep for rep in s.HISTORIES if cheap.gate(pair, root, rep, branch)["status"] == "PASS"]
                         for root in s.ROOTS}
            if not all(len(qualified[root]) >= 4 for root in s.ROOTS):
                continue
            for root in s.ROOTS:
                for rep in qualified[root]:
                    for g in (6, 7):
                        depths.extend((pair, root, rep, branch, g, tag, "spectrum") for tag in ("base", "10", "random"))
                        depths.extend((pair, root, rep, branch, g, tag, "modes") for tag in ("base", "10"))
    if not depths:
        return []
    # T comparator shared across all branches of the same growth history;
    # pure D is also checked with the same unchanged reference diagnostics.
    refs = []
    for rep in s.HISTORIES:
        for g in (6, 7):
            refs.extend((None, 0, rep, "pure_t", g, "base", kind) for kind in ("spectrum", "modes"))
            if cheap.gate(None, 1, rep, "pure_d")["status"] == "PASS":
                refs.extend((None, 1, rep, "pure_d", g, tag, "spectrum") for tag in ("base", "10", "random"))
                refs.extend((None, 1, rep, "pure_d", g, tag, "modes") for tag in ("base", "10"))
    return refs + depths


def result_path(task):
    pair, root, rep, branch, g, tag, kind = task
    return s.folder(pair, root, rep, branch) / f"g{g}-{tag}-{kind}.json"


def job(task):
    s.configure()
    pair, root, rep, branch, g, tag, kind = task
    result_path_ = result_path(task)
    if result_path_.exists():
        return dict(task=task, status="EXISTS")
    model = s.namespace(pair, root)
    source = s.folder(pair, root, rep, branch) / f"g{g}-{'base' if tag == 'random' else tag}.json"
    basic = s.load_row(source)
    assert cheap.measured(basic)
    assert s.run.hash_file(source.with_suffix(".npz")) == basic["snapshot_sha256"]
    with np.load(source.with_suffix(".npz")) as data:
        n, edges = int(data["n"]), data["edges"]
    assert basic["graph_sha256"] == s.run.hash_edges(edges)
    start = time.monotonic()
    result = dict(pair=pair, root=root, history=rep, branch=branch, generation=g, tag=tag, kind=kind,
                  source_graph_sha256=basic["graph_sha256"], status="COMPUTED")
    if tag == "random":
        degree = np.bincount(edges.ravel(), minlength=n)
        edges, info = s.run.core.random_graph(degree, s.rng(rep, 400+g, model))
        result["control"] = info
        if edges is None:
            result["status"] = "BLOCKED"
            s.run.atomic_json(result_path_, result)
            return result
        assert np.array_equal(degree, np.bincount(np.asarray(edges).ravel(), minlength=n))
        s.run.atomic_edges(result_path_.with_suffix(".npz"), edges, n)
        result["snapshot_sha256"] = s.run.hash_file(result_path_.with_suffix(".npz"))
        model += 1000000
    adjacency, degree = s.run.core.adjacency(edges, n)
    lap = (eye(n) - diags(1/np.sqrt(degree)) @ adjacency @ diags(1/np.sqrt(degree))).tocsr()
    zero = np.sqrt(degree/degree.sum())
    assert np.linalg.norm(lap @ zero) < 1e-10
    result["graph_sha256"] = s.run.hash_edges(edges)
    if kind == "spectrum":
        result["spectrum"] = s.run.core.spectrum(lap, degree, model, rep, g)
    else:
        bridge, masks = s.run.core.bridges(adjacency, degree)
        assert bridge["F64"] == basic["bridges"]["F64"]
        result["modes"] = s.run.core.projectors(lap, adjacency, degree, masks, model, rep, g)
    result["seconds"] = time.monotonic() - start
    s.run.atomic_json(result_path_, result)
    return dict(task=task, status=result["status"], seconds=result["seconds"])


def get(pair, root, rep, branch, g, tag, kind):
    return s.load_row(result_path((pair, root, rep, branch, g, tag, kind)))


def full_gate(pair, root, rep, branch):
    cheap_result = cheap.gate(pair, root, rep, branch)
    if cheap_result["status"] != "PASS":
        return dict(status=cheap_result["status"], cheap=cheap_result)
    checks = []
    details = []
    for g in (6, 7):
        spec = [get(pair, root, rep, branch, g, tag, "spectrum") for tag in ("base", "10", "random")]
        spec.append(get(None, 0, rep, "pure_t", g, "base", "spectrum"))
        modes = [get(pair, root, rep, branch, g, tag, "modes") for tag in ("base", "10")]
        modes.append(get(None, 0, rep, "pure_t", g, "base", "modes"))
        record = dict(g=g, checks={}, plateaux={}, PR={}, trap_share={})
        for name, value in zip(("base", "10", "random", "T"), spec):
            record["plateaux"][name] = value["spectrum"]["plateau"] if cheap.measured(value) else None
        a, b, c = (record["plateaux"][key] for key in ("base", "10", "random"))
        record["checks"]["plateau_minimum"] = None if a is None or b is None else a["octaves"] >= 2 and b["octaves"] >= 2
        record["checks"]["random_distinction"] = None if c is None else c["octaves"] < 2
        record["checks"]["T_spectrum_available"] = None if record["plateaux"]["T"] is None else True
        changes = [s.run.relative(a[key], b[key]) for key in ("octaves", "median")] if a is not None and b is not None else [None,None]
        record["checks"]["spectral_change"] = False if any(x is not None and x > .20 for x in changes) else (None if any(x is None for x in changes) else True)
        record["spectral_relative_changes"] = changes
        mode_ok = []
        for name, value in zip(("base", "10", "T"), modes):
            for rank in ("8", "16"):
                m = value.get("modes", {}).get(rank) if cheap.measured(value) else None
                mode_ok.append(m is not None and m.get("status") == "COMPUTED")
                if rank == "16":
                    record["PR"][name] = m["PR"] if cheap.measured(m) else None
                    record["trap_share"][name] = m["trap_share"]["64"] if cheap.measured(m) else None
        record["checks"]["projector"] = True if all(mode_ok) else None
        shares = record["trap_share"]
        record["checks"]["trap_share"] = None if any(v is None for v in shares.values()) else shares["base"] < shares["T"] and shares["10"] < shares["T"]
        t_basic = cheap.row(None, 0, rep, "pure_t", g, "base")
        record["checks"]["trap_fraction"] = None if not cheap.measured(t_basic) else all(
            cheap.row(pair, root, rep, branch, g, tag)["bridges"]["F64"] < t_basic["bridges"]["F64"] for tag in ("base", "10"))
        checks.extend(record["checks"].values())
        details.append(record)
    status = "FAIL" if False in checks else ("UNAVAILABLE" if None in checks else "PASS")
    return dict(status=status, cheap=cheap_result, details=details)


def summary(tasks):
    states = []
    for task in tasks:
        value = s.load_row(result_path(task))
        status = value["status"] if value else "PENDING"
        if status == "COMPUTED" and task[-1] == "modes" and any(
            value.get("modes", {}).get(rank, {}).get("status") != "COMPUTED" for rank in ("8", "16")):
            status = "UNVERIFIED_MODES"
        states.append(dict(task=task, status=status))
    gates = [dict(pair=pair, branch=branch, roots={str(root): {str(rep): full_gate(pair, root, rep, branch)
                                                              for rep in s.HISTORIES} for root in s.ROOTS})
             for pair in s.PAIRS for branch in s.BRANCHES]
    by_pair_branch = {(x["pair"], x["branch"]): x for x in gates}
    screens = []
    for pair in s.PAIRS:
        candidate = by_pair_branch[pair, "candidate"]["roots"]
        shuffled = by_pair_branch[pair, "shuffle"]["roots"]
        mixed = {}
        benefit = {}
        for root in s.ROOTS:
            key = str(root)
            mixed[key] = sum(gate["status"] == "PASS" and .05 <= cheap.row(pair, root, int(rep), "candidate", 7, "base")["realized_p"] <= .95
                             for rep, gate in candidate[key].items())
            benefit[key] = cheap.paired(pair, root, 7, "10", "shuffle")["F64"]
        counts = {branch: {root: dict(Counter(gate["status"] for gate in values.values())) for root, values in by_pair_branch[pair, branch]["roots"].items()}
                  for branch in s.BRANCHES}
        common = cheap.roots(pair, "candidate", 7)
        interior = all(n >= 4 for n in mixed.values())
        joint = all(all(counts[b][str(root)].get("PASS", 0) >= 4 for root in s.ROOTS) for b in ("candidate", "shuffle"))
        ordering = joint and all(v is not None and v["n"] == 6 and v["mean"] >= .10 and v["ci95"][0] > 0 for v in benefit.values())
        screens.append(dict(pair=pair, counts=counts, mixed_full_passes=mixed, root_equivalence=common,
                            F64_benefit=benefit, interior_geometry_criteria_met=interior,
                            common_composition_criteria_met=interior and common["equivalence_screen"],
                            ordering_criteria_met=ordering))
    pure_d = {str(rep): full_gate(None, 1, rep, "pure_d") for rep in s.HISTORIES}
    s.run.atomic_json(s.HERE/"depth-results.json", dict(tasks=states, gates=gates, pure_d=pure_d, screens=screens,
                     protocol_sha256=s.run.hash_file(s.HERE/"PROTOCOL.md"),
                     code_sha256=s.run.hash_file(s.HERE/"depth.py")))
    return states


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--status", action="store_true", help="Summarize eligible cells without running solvers.")
    parser.add_argument("--workers", type=int, choices=(1, 2, 3), default=3)
    parser.add_argument("--budget", type=float, default=540)
    args = parser.parse_args()
    if any(not s.complete(task, 7) for task in s.tasks()):
        parser.error("Complete all cheap extension records before determining eligible full diagnostics.")
    tasks = plan()
    states = summary(tasks)
    pending = iter(task for task in tasks if not result_path(task).exists())
    print(f"Full stage plan: {len(tasks)} cells; {sum(r['status']=='PENDING' for r in states)} pending", flush=True)
    if args.status:
        return
    start = time.monotonic()
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        active = {}
        for _ in range(args.workers):
            task = next(pending, None)
            if task:
                active[pool.submit(job, task)] = task
        while active:
            future = next(as_completed(active))
            task = active.pop(future)
            try:
                print(json.dumps(future.result()), flush=True)
            except Exception as exc:
                print(json.dumps(dict(task=task, error=repr(exc))), flush=True)
                s.run.atomic_json(s.HERE/"failures"/f"depth-{time.time_ns()}.json", dict(task=task, error=repr(exc)))
            if time.monotonic()-start < args.budget:
                task = next(pending, None)
                if task:
                    active[pool.submit(job, task)] = task
    summary(tasks)


if __name__ == "__main__":
    main()
