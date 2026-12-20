#!/usr/bin/env python3
"""Recreate one noncampaign MG5 g7 probe under a caller-provided /tmp root."""
import json
import resource
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
import mechanisms as m
import runner
import scaling


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: run_scratch_probe.py EMPTY_DIRECT_CHILD_OF_TMP")
    scratch = Path(sys.argv[1]).resolve()
    if scratch.parent != Path("/tmp") or not scratch.is_dir() or any(scratch.iterdir()):
        raise SystemExit("refusing: scratch root must be a fresh, empty direct child of /tmp")
    task = m.Task(family=50, history=208, root=0, q=12.34, a=17.89, b=31.23,
                  kernel="candidate", grammar="TD", schedule="uniform_edge",
                  initial_graph="single_edge")
    task_dict = task.as_dict()
    for ledger_name in ("tasks.jsonl", "tasks-addendum.jsonl"):
        for line in (HERE / ledger_name).read_text().splitlines():
            if not line.strip():
                continue
            row = json.loads(line)
            if row.get("task") == task_dict or row.get("id", "").startswith((f"grow:{task.key}", f"probe:{task.key}")):
                raise SystemExit(f"refusing: fixture key collides with {ledger_name}: {task.key}")

    namespace = 0xE705A11

    def scratch_rng(*words):
        return np.random.default_rng(np.random.SeedSequence([namespace, *map(int, words)]))

    def configure_scratch(_task):
        m.mg4.run.core.rng = lambda model, history, stream: scratch_rng(1, model, history, stream)
        m.mg4.run.model_number = lambda family, model: model
        m.mg4.trap_audit.HERE = scratch

    runner.configure = configure_scratch
    m.rng = lambda _task, stream, diagnostic=False: scratch_rng(
        2, stream, int(diagnostic), m.grammar_word(task.grammar))
    scaling._seed_words = lambda _task, generation, tag: [
        namespace, 3, int(generation), 0 if tag == "base" else 1]
    scaling._rng = lambda _task, generation, tag: scratch_rng(
        *scaling._seed_words(task, generation, tag))
    original_tag_correlation = scaling._tag_geometry_correlation
    scaling._tag_geometry_correlation = lambda n, edges, tags, seed=0, **kw: original_tag_correlation(
        n, edges, tags, seed=namespace + int(seed), **kw)
    runner.DATA = scratch
    task_root = runner.task_folder(task).resolve()
    if not task_root.is_relative_to(scratch):
        raise SystemExit("refusing: runner task path escaped the scratch root")

    growth_start = time.monotonic()
    runner.run_task(task, gmax=7, metrics="cheap")
    growth_seconds = time.monotonic() - growth_start
    probe_start = time.monotonic()
    record = scaling.job(task, 7, "base")
    probe_seconds = time.monotonic() - probe_start
    if not all(path.resolve().is_relative_to(scratch) for path in scratch.rglob("*") if path.is_file()):
        raise SystemExit("refusing: an output escaped the scratch root")
    print(json.dumps({
        "task_key": task.key,
        "scratch_root": str(scratch),
        "growth_seconds": growth_seconds,
        "probe_seconds": probe_seconds,
        "probe_status": record.get("status"),
        "n": record.get("n"),
        "m": record.get("m"),
        "source_graph_sha256": record.get("source_graph_sha256"),
        "scratch_bytes": sum(path.stat().st_size for path in scratch.rglob("*") if path.is_file()),
        "peak_rss_kib": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        "ancestry_rng_note": "scaling._ancestry_summary uses its separate fixed default_rng(0)",
    }, sort_keys=True))


if __name__ == "__main__":
    main()
