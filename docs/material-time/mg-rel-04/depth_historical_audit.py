"""Independent stored-diagnostic audit of the MG4 historical depth remainder."""
from collections import Counter
import numpy as np
import depth_prefix as prefix
import depth
import successor as s
from a4_review import check_modes, check_spectrum, raw_hash


def main():
    all_tasks = prefix.full_plan()
    focused, pair, _ = prefix.joint_focus(all_tasks, prefix.load_cheap_summary()[0])
    assert tuple(pair) == (50, 25)
    assert len(focused) == 324 and len(all_tasks) == 1984
    tasks = [task for task in all_tasks if task not in focused]
    assert len(tasks) == 1660
    counts = Counter()
    records = []
    source_cache = {}
    for task in tasks:
        params, root, rep, branch, g, tag, kind = task
        path = depth.result_path(task)
        result = s.load_row(path)
        if result is None:
            counts["pending"] += 1
            records.append(dict(task=task, status="PENDING"))
            continue
        if result["status"] != "COMPUTED":
            counts["blocked"] += 1
            records.append(dict(task=task, status=result["status"]))
            continue
        basic = path.parent / f"g{g}-{'base' if tag == 'random' else tag}.json"
        snap = basic.with_suffix(".npz")
        if snap not in source_cache:
            row = s.load_row(basic)
            assert s.run.hash_file(snap) == row["snapshot_sha256"]
            source_cache[snap] = raw_hash(snap)
        digest, n, degrees = source_cache[snap]
        assert digest == result["source_graph_sha256"]
        if tag == "random":
            snap_random = path.with_suffix(".npz")
            assert s.run.hash_file(snap_random) == result["snapshot_sha256"]
            actual, n2, d2 = raw_hash(snap_random)
            assert n == n2 and np.array_equal(degrees,d2)
            assert result["control"]["trials"] <= 256
        else:
            actual = digest
        assert actual == result["graph_sha256"]
        counts["recorded_graph_checks"] += 1
        if kind == "spectrum":
            counts["spectra"] += 1
            counts["nested_stages"] += check_spectrum(result,n)
            if "numeric_continuation" in result["spectrum"]:
                counts["exact_prefix_spectra"] += 1
        else:
            counts["mode_records"] += 1
            verified = check_modes(result)
            counts["verified_projector_ranks"] += verified
            if verified != 2:
                counts["unverified_mode_records"] += 1
        records.append(dict(task=task,status="CHECKED"))
    output = dict(excluded_focused_tasks=len(focused), historical_tasks=len(tasks), full_tasks=len(all_tasks), counts=dict(counts), records=records,
                  code_sha256=s.run.hash_file(s.HERE/"depth_historical_audit.py"))
    s.run.atomic_json(s.HERE/"depth-historical-audit.json",output)
    print(dict(counts))


if __name__ == "__main__":
    main()
