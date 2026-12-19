"""Independent checkpoint audit, using saved sequences/snapshots and original A1 gate."""
from collections import Counter
from pathlib import Path
import argparse
import json
import resource

import numpy as np
from scipy.sparse.csgraph import connected_components
import successor as s
import summarize as summary
import extend as prior_extension


def replay_tags(events, root, rep, generation):
    """Independent edge-index/tag-only replay; no graph construction or geometry."""
    draw = s.rng(rep, 0)
    tags = [root]
    active = root
    checkpoints = {}
    sizes = {((n - 2) // 4): g for g, n in zip(s.GENERATIONS, s.TARGETS)}
    for t, birth in enumerate(events, 1):
        birth = int(birth)
        index = int(draw.integers(len(tags)))
        active += 6 * birth - tags[index]
        tags[index] = tags[-1]
        tags.pop()
        tags.extend([birth] * 6)
        if t in sizes:
            assert active == sum(tags)
            checkpoints[sizes[t]] = active
    assert set(checkpoints) == set(s.GENERATIONS[:generation-2])
    return checkpoints


def check_snapshot(path, row):
    snapshot = path.with_suffix(".npz")
    assert s.run.hash_file(snapshot) == row["snapshot_sha256"]
    with np.load(snapshot) as data:
        n, edges = int(data["n"]), data["edges"]
    assert n == row["n"] == s.TARGETS[row["generation"]-3]
    assert edges.shape == (6**row["generation"], 2)
    assert 0 <= edges.min() and edges.max() < n
    assert np.all(edges[:, 0] != edges[:, 1])
    canonical = np.sort(edges, axis=1)
    assert len(np.unique(canonical, axis=0)) == len(edges)
    assert s.run.hash_edges(edges) == row["graph_sha256"]
    degrees = np.bincount(edges.ravel(), minlength=n)
    assert degrees.min() >= 1 and degrees.max() <= 3
    assert np.bincount(degrees).tolist() == row["degree_histogram"]
    adjacency, _ = s.run.core.adjacency(edges, n)
    assert connected_components(adjacency, directed=False, return_labels=False) == 1
    return canonical, degrees


def origin_gate(pair, root, rep, branch):
    """Run the frozen source gate against the successor's persisted rows."""
    saved_rows = s.run.get_rows
    try:
        rows = {(g, tag): item for g in s.GENERATIONS for tag in ("base", "10")
                if (item := summary.row(pair, root, rep, branch, g, tag)) is not None}
        s.run.get_rows = lambda *args: rows
        return prior_extension.gate(s.FAMILY, None, rep, branch)
    finally:
        s.run.get_rows = saved_rows
        s.configure()


def inspect(task, generation):
    pair, root, rep, branch = task
    directory = s.folder(*task)
    sequence = s.load_sequence(directory / f"sequence-g{generation}.npy")
    counts = Counter()
    known_paths = list(s.expected_paths(*task, generation))
    if sequence is not None:
        assert len(sequence) == (s.TARGETS[generation-3]-2)//4
        assert np.all((sequence == 0) | (sequence == 1))
        if generation == 7:
            earlier = s.load_sequence(directory / "sequence-g6.npy")
            assert earlier is not None
            np.testing.assert_array_equal(earlier, sequence[:len(earlier)])
        active_counts = replay_tags(sequence, root, rep, generation)
        if branch == "shuffle":
            candidate = s.load_sequence(s.folder(pair, root, rep, "candidate") / f"sequence-g{generation}.npy")
            assert candidate is not None
            start = 0
            for n in s.TARGETS[:generation-2]:
                stop = (n-2)//4
                assert sequence[start:stop].sum() == candidate[start:stop].sum()
                start = stop
        if branch == "identity":
            other = s.load_sequence(s.folder(pair, 1-root, rep, branch) / f"sequence-g{generation}.npy")
            if other is not None:
                np.testing.assert_array_equal(sequence, 1-other)
        if branch in ("pure_d", "pure_t"):
            assert np.all(sequence == root)
    for g in s.GENERATIONS[:generation-2]:
        previous_edges = previous_degrees = previous_row = None
        for tag in ("base", "10"):
            path = directory / f"g{g}-{tag}.json"
            row = s.load_row(path)
            if row is None:
                counts["PENDING"] += 1
                continue
            counts[row["status"]] += 1
            assert row["pair"] == (list(pair) if pair else None)
            assert (row["root"], row["history"], row["branch"], row["generation"]) == (root, rep, branch, g)
            assert row["p"] is None and row["fraction"] == (0 if tag == "base" else .10)
            t = (s.TARGETS[g-3]-2)//4
            assert row["total_substitutions"] == t
            assert np.isclose(row["realized_p"], row["D_count"]/t, rtol=0, atol=1e-14)
            local = row["local"]
            M = 1+5*t
            if sequence is not None:
                assert row["D_count"] == sequence[:t].sum()
                assert local["active_D_count"] == active_counts[g]
            assert np.isclose(local["active_D_share"], local["active_D_count"]/M, rtol=0, atol=1e-14)
            assert np.isclose(local["delta"], local["delta_checks"]["pair_delta"], rtol=0, atol=1e-10)
            assert np.isclose(local["delta"], local["delta_checks"]["kernel_delta"], rtol=0, atol=1e-10)
            assert np.isclose(local["cumulative_drift"]["realized"], local["active_D_share"]-root, rtol=0, atol=1e-10)
            if branch in s.BRANCHES[:3]:
                assert sum(local["branch_counts"].values()) == t
                d = local["cumulative_drift"]
                assert np.isclose(local["drift_residual"], d["realized"]-d["interface"]-d["innovation"], rtol=0, atol=1e-10)
                if branch != "candidate":
                    assert d["interface"] == 0
            assert row["status"] in ("COMPUTED", "BLOCKED")
            if row["status"] == "BLOCKED":
                assert not row["perturbation"]["reached"]
                continue
            assert row["perturbation"]["reached"]
            edges, degrees = check_snapshot(path, row)
            if tag == "base":
                previous_edges, previous_degrees, previous_row = edges, degrees, row
            else:
                assert previous_edges is not None
                assert previous_row["local"] == local
                assert previous_row["D_count"] == row["D_count"]
                np.testing.assert_array_equal(previous_degrees, degrees)
                changed = len(set(map(tuple, previous_edges)) - set(map(tuple, edges)))
                assert changed == row["perturbation"]["changed"]
                assert np.isclose(changed/len(edges), row["perturbation"]["achieved"], rtol=0, atol=1e-14)
                if not row["intermediate_2_percent"]["reached"]:
                    counts["INTERMEDIATE_BLOCKED"] += 1
            if g in (6, 7):
                audit = s.load_row(path.with_name(path.stem+"-trap.json"))
                if audit is None:
                    counts["AUDIT_PENDING"] += 1
                else:
                    assert (audit["n"], audit["D_count"], audit["bridge_count"]) == (row["n"], row["D_count"], row["bridges"]["count"])
                    for cutoff in (16, 64):
                        assert np.isclose(audit["F"][str(cutoff)], row["bridges"][f"F{cutoff}"], rtol=0, atol=1e-14)
                    counts["AUDIT_COMPUTED"] += 1
    if generation == 7:
        assert summary.gate(pair, root, rep, branch) == origin_gate(pair, root, rep, branch)
    return dict(task=task, sequence_verified=sequence is not None, counts=dict(counts), paths=len(known_paths))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", choices=("breadth", "extension"), default="extension")
    args = parser.parse_args()
    generation = 6 if args.stage == "breadth" else 7
    counts = Counter()
    reports = []
    errors = []
    for task in s.tasks():
        try:
            report = inspect(task, generation)
            reports.append(report)
            counts.update(report["counts"])
        except Exception as exc:
            errors.append(dict(task=task, error=repr(exc)))
            print(errors[-1], flush=True)
    summary_path = s.HERE / "cheap-results.json"
    if generation == 7 and summary_path.exists() and not errors:
        result = json.loads(summary_path.read_text())
        assert sum(result["rows"].values()) == result["expected_rows"] == 2040
        for state in ("COMPUTED", "BLOCKED", "PENDING"):
            assert result["rows"].get(state, 0) == counts[state]
    output = dict(stage=args.stage, generation=generation, tasks=len(list(s.tasks())), counts=dict(counts),
                  checked=reports, errors=errors, limit_as=list(resource.getrlimit(resource.RLIMIT_AS)),
                  code_sha256=s.run.hash_file(Path(__file__)))
    s.run.atomic_json(s.HERE/f"audit-{args.stage}.json", output)
    print(dict(counts), f"errors={len(errors)}", flush=True)
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
