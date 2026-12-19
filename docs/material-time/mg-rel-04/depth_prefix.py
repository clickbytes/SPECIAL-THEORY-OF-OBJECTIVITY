"""Optional MG4 exact-prefix spectral runner; original depth.py remains authoritative."""
from concurrent.futures import ProcessPoolExecutor, as_completed
from functools import partial
from pathlib import Path
import argparse
import hashlib
import json
import sys
import time

import numpy as np
from scipy.sparse import diags, eye
import depth
import successor as s

OPT = s.PARENT / "optimization"
VALIDATION = s.HERE / "depth-prefix-validation.json"


def load_prefix():
    # MG3's bench module imports extend.configure(), which sets family-5
    # routing and other module globals as an import side effect. Restore all
    # affected state before configuring the MG4 family-8 namespace explicitly.
    run = s.run
    keys = ("TARGETS", "GENERATIONS", "DATA", "model_number")
    previous = {key: getattr(run, key) for key in keys}
    previous_rng = run.core.rng
    sys.path.insert(0, str(OPT))
    try:
        from exact_prefix import Probe
        from fast_spectrum import spectrum
    finally:
        for key, value in previous.items():
            setattr(run, key, value)
        run.core.rng = previous_rng
        sys.path.remove(str(OPT))
    s.configure()
    return partial(spectrum, probe_class=Probe)


def seed_check():
    """Independent seed-word check without graphs or spectral measurements."""
    models = [s.namespace(pair, root) for pair in s.PAIRS for root in s.ROOTS] + [90000]
    for model in models:
        for word in (model, model + 1000000):
            for stream in (206, 207, 406, 407):
                expected = np.random.default_rng(np.random.SeedSequence([20261221, 8, 121, stream, word]))
                actual = s.run.core.rng(word, 121, stream)
                assert np.array_equal(expected.integers(0, 2, 64, dtype=np.int8), actual.integers(0, 2, 64, dtype=np.int8))


def sources():
    files = [Path(__file__), s.HERE / "depth.py", s.HERE / "successor.py", s.HERE / "PROTOCOL.md",
             s.HERE / "summarize.py", s.HERE / "audit.py",
             OPT / "exact_prefix.py", OPT / "fast_spectrum.py", OPT / "bench.py",
             s.PARENT / "extend.py", s.PARENT / "run.py", s.PARENT.parent / "grammar_spectral.py",
             s.PARENT.parent / "mg-next" / "MG2-01" / "run.py"]
    return {str(path.relative_to(s.HERE.parent)): s.run.hash_file(path) for path in files}


def full_plan():
    if any(not s.complete(task, 7) for task in s.tasks()):
        raise RuntimeError("Complete every cheap extension record before planning MG4 depth.")
    return depth.plan()


def validation_task(tasks):
    # First local eligible g6 base spectrum in the native frozen order.
    return next((t for t in tasks if t[0] is not None and t[4:] == (6, "base", "spectrum")), None)


def comparable(value):
    serial = s.run.core.gs.serial(value)
    serial = {key: item for key, item in serial.items() if key != "numeric_continuation"}
    return json.loads(json.dumps(serial, allow_nan=False))


def validate(tasks, context):
    task = validation_task(tasks)
    if task is None:
        raise RuntimeError("No eligible local MG4 g6 spectrum; validation is unperformed.")
    original = s.run.core.spectrum
    optimized = load_prefix()
    seed_check()
    report = dict(task=task, source_sha256=sources(), evidence_context=context,
                  validation="FULL_GRID_EXACT", status="UNAVAILABLE")
    path = depth.result_path(task)
    source = path.parent / "g6-base.json"
    basic = s.load_row(source)
    assert s.run.hash_file(source.with_suffix(".npz")) == basic["snapshot_sha256"]
    report.update(graph_sha256=basic["graph_sha256"], snapshot_sha256=basic["snapshot_sha256"])

    def compare(lap, degree, model, rep, generation):
        report["seed_words"] = [20261221, 8, rep, 200 + generation, model]
        start = time.monotonic()
        old = original(lap, degree, model, rep, generation)
        report["original_seconds"] = time.monotonic() - start
        start = time.monotonic()
        new = optimized(lap, degree, model, rep, generation)
        report["prefix_seconds"] = time.monotonic() - start
        # All stage arrays, uncertainties, orders, masks and plateau values.
        before, after = comparable(old), comparable(new)
        report["identical"] = before == after
        report["original_payload_sha256"] = hashlib.sha256(json.dumps(before, sort_keys=True).encode()).hexdigest()
        report["prefix_payload_sha256"] = hashlib.sha256(json.dumps(after, sort_keys=True).encode()).hexdigest()
        if not report["identical"]:
            s.run.atomic_json(s.HERE / "depth-prefix-mismatch.json", dict(original=before, prefix=after))
        report["original_plateau"] = old["plateau"]
        report["prefix_plateau"] = new["plateau"]
        report["stage_counts"] = [len(old["stages"]), len(new["stages"])]
        report["numeric_continuation"] = new.get("numeric_continuation")
        report["status"] = "PASS" if report["identical"] else "FAIL"
        return old

    if path.exists():
        # A previous original checkpoint is immutable. Recreate its verified
        # Laplacian and compare all stored fields as a third reference.
        with np.load(source.with_suffix(".npz")) as data:
            n, edges = int(data["n"]), data["edges"]
        assert basic["graph_sha256"] == s.run.hash_edges(edges)
        adjacency, degree = s.run.core.adjacency(edges, n)
        lap = (eye(n) - diags(1/np.sqrt(degree)) @ adjacency @ diags(1/np.sqrt(degree))).tocsr()
        assert np.linalg.norm(lap @ np.sqrt(degree/degree.sum())) < 1e-10
        pair, root, rep, _, g, _, _ = task
        old = compare(lap, degree, s.namespace(pair, root), rep, g)
        existing = s.load_row(path)
        report["archived_identical"] = comparable(old) == comparable(existing["spectrum"])
        if not report["archived_identical"] or existing.get("graph_sha256") != basic["graph_sha256"]:
            report["status"] = "FAIL"
    else:
        # Use the normal job entry point; it persists the original result.
        s.run.core.spectrum = compare
        try:
            depth.job(task)
        finally:
            s.run.core.spectrum = original
    report["original_result_sha256"] = s.run.hash_file(path)
    s.run.atomic_json(VALIDATION, report)
    print(json.dumps(s.run.core.gs.serial(report)), flush=True)
    return report


def require_validation(tasks, context):
    record = s.load_row(VALIDATION)
    task = validation_task(tasks)
    if (not record or record.get("status") != "PASS" or record.get("source_sha256") != sources()
            or record.get("evidence_context") != context
            or task is None or record.get("task") != json.loads(json.dumps(task))
            or record.get("original_result_sha256") != s.run.hash_file(depth.result_path(task))):
        raise RuntimeError("Exact-prefix validation missing, failed, or stale; use original depth.py.")


def job(task):
    original = s.run.core.spectrum
    if task[-1] == "spectrum":
        s.run.core.spectrum = load_prefix()
        seed_check()
    try:
        return depth.job(task)
    finally:
        s.run.core.spectrum = original


def joint_focus(tasks, summary):
    """Prioritize the first frozen pair meeting both existing cheap screens."""
    records = {tuple(item["parameters"]): item for item in summary["pairs"]}
    selection = []
    for pair in s.PAIRS:
        item = records[pair]
        eligible = all(item["branches"][branch]["eligible"] for branch in ("candidate", "shuffle"))
        root_equivalence = item["branches"]["candidate"]["roots"]["7"]["equivalence_screen"]
        benefits = {str(root): item["comparisons"][str(root)]["7"]["10"]["shuffle"]["F64"] for root in s.ROOTS}
        f64 = all(value is not None and value["n"] == 6 and value["mean"] >= .10 and value["ci95"][0] > 0
                  for value in benefits.values())
        selection.append(dict(pair=pair, eligible=eligible, root_equivalence=root_equivalence,
                              F64_benefit=benefits, joint=eligible and root_equivalence and f64))
    pair = next((record["pair"] for record in selection if record["joint"]), None)
    if pair is None:
        return [], None, selection
    local = [t for t in tasks if t[0] == pair and t[3] in ("candidate", "shuffle")]
    # Preserve the frozen plan's complete set of pure T and eligible pure D references.
    references = [t for t in tasks if t[0] is None]
    return references + local, pair, selection


def load_cheap_summary():
    path = s.HERE / "cheap-results.json"
    value = s.load_row(path)
    if (not value or value.get("protocol_sha256") != s.run.hash_file(s.HERE/"PROTOCOL.md")
            or value.get("code_sha256") != s.run.hash_file(s.HERE/"successor.py")
            or value.get("summary_code_sha256") != s.run.hash_file(s.HERE/"summarize.py")):
        raise RuntimeError("Complete and verify the current cheap summary before planning a focused scope.")
    return value, s.run.hash_file(path)


def audited_context():
    summary, summary_sha = load_cheap_summary()
    path = s.HERE / "audit-extension.json"
    audit = s.load_row(path)
    expected_tasks = len(list(s.tasks()))
    if (not audit or audit.get("stage") != "extension" or audit.get("generation") != 7
            or audit.get("errors") or audit.get("tasks") != expected_tasks
            or len(audit.get("checked", [])) != expected_tasks
            or not all(record.get("sequence_verified") for record in audit["checked"])
            or audit.get("code_sha256") != s.run.hash_file(s.HERE/"audit.py")
            or audit["counts"].get("PENDING", 0) or audit["counts"].get("AUDIT_PENDING", 0)
            or any(audit["counts"].get(state, 0) != summary["rows"].get(state, 0)
                   for state in ("COMPUTED", "BLOCKED", "PENDING"))):
        raise RuntimeError("Complete and pass the independent MG4 extension audit before running depth.")
    return dict(cheap_summary_sha256=summary_sha, extension_audit_sha256=s.run.hash_file(path))


def schedule(tasks, workers, budget):
    start = time.monotonic()
    pending = iter(t for t in tasks if not depth.result_path(t).exists())
    with ProcessPoolExecutor(max_workers=workers) as pool:
        active = {}
        for _ in range(workers):
            task = next(pending, None)
            if task:
                active[pool.submit(job, task)] = task
        while active:
            future = next(as_completed(active))
            task = active.pop(future)
            try:
                print(json.dumps(future.result()), flush=True)
            except Exception as exc:
                error = dict(task=task, error=repr(exc))
                print(json.dumps(error), flush=True)
                s.run.atomic_json(s.HERE / "failures" / f"depth-prefix-{time.time_ns()}.json", error)
            if time.monotonic() - start < budget:
                task = next(pending, None)
                if task:
                    active[pool.submit(job, task)] = task


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("static", "plan", "validate", "run"))
    parser.add_argument("--scope", choices=("full", "joint-focus"), default="full")
    parser.add_argument("--workers", type=int, choices=(1, 2, 3), default=3)
    parser.add_argument("--budget", type=float, default=540)
    args = parser.parse_args()
    if args.stage == "static":
        load_prefix()
        seed_check()
        print(json.dumps(dict(status="PASS", source_sha256=sources())))
        return
    tasks = full_plan()
    selected, pair, selection, cheap_sha = tasks, None, [], None
    if args.scope == "joint-focus":
        summary, cheap_sha = load_cheap_summary()
        selected, pair, selection = joint_focus(tasks, summary)
    if args.stage == "plan":
        print(json.dumps(dict(full_cells=len(tasks), selected_cells=len(selected),
                              pending=sum(not depth.result_path(t).exists() for t in selected),
                              pair=pair, selection=selection, cheap_summary_sha256=cheap_sha,
                              validation_task=validation_task(selected), selected=selected)))
        return
    context = audited_context()
    if args.stage == "validate":
        if validate(selected, context)["status"] != "PASS":
            raise SystemExit(1)
        return
    require_validation(selected, context)
    schedule(selected, args.workers, args.budget)
    # Full denominator remains the frozen plan even during subset execution.
    depth.summary(tasks)


if __name__ == "__main__":
    main()
