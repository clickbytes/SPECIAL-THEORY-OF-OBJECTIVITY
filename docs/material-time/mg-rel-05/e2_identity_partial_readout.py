"""Result-blind, nonconfirmatory E2 identity-root recurrence readout.

Consumes an explicit `mgrel05.e2-e3-readout` JSON bundle. It does not discover
campaign paths, inspect state files, or read scientific artifacts. Its fixed
E2 condition grid and expected history/root/generation denominators come from
the frozen MG5 design; absent rows are retained as missing.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any

import numpy as np

import identity_root_memory as identity


SCHEMA = "mgrel05.e2-identity-partial-readout"
INPUT_SCHEMA = "mgrel05.e2-e3-readout"
HISTORIES = tuple(range(201, 209))
ROOTS = (0, 1)
GENERATIONS = tuple(range(3, 8))
Q_PCT = 50
AB_PCT = ((5, 45), (12.5, 37.5), (25, 25), (37.5, 12.5),
          (45, 5), (0, 0), (0, 50), (50, 0))
INITIALS = {"single_edge": (2, 1), "path_2": (3, 2), "triangle": (3, 3)}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def _pct(value: Any) -> float:
    return float(value) / 100.0


def _task_condition(task: dict[str, Any]) -> tuple | None:
    if task.get("kernel") != "identity":
        return None
    schedule = task.get("schedule", "uniform_edge")
    if schedule != "uniform_edge":
        return None
    initial = task.get("initial_graph", "single_edge")
    return (float(task.get("q", -1)), float(task.get("a", -1)),
            float(task.get("b", -1)), initial, schedule)


def _condition(q_pct: float, a_pct: float, b_pct: float,
               initial_graph: str = "single_edge") -> dict[str, Any]:
    return {"q_pct": q_pct, "a_pct": a_pct, "b_pct": b_pct,
            "initial_graph": initial_graph, "kernel": "identity",
            "schedule": "uniform_edge"}


def _expected(root: int, q_pct: float, a_pct: float, b_pct: float,
              generation: int, initial_graph: str) -> tuple[float, int, int]:
    initial_n, initial_m = INITIALS[initial_graph]
    events = initial_m * identity.event_count(generation)
    share = identity.identity_share(root, _pct(q_pct), _pct(a_pct), _pct(b_pct),
                                    events, initial_edges=initial_m)
    return float(share), int(events), int(initial_m + 5 * events)


def analyze_bundle(bundle: dict[str, Any], *, bootstrap_replicates: int = 10_000,
                   bootstrap_seed: int = 920) -> dict[str, Any]:
    """Analyze an explicit state-gated bundle while retaining full denominators."""
    if bundle.get("schema") != INPUT_SCHEMA:
        raise ValueError(f"expected input schema {INPUT_SCHEMA}")
    release_checks = bundle.get("release_ledger_checks")
    if release_checks is not None and any(x.get("status") != "OK" for x in release_checks):
        raise ValueError("input bundle contains failed release-ledger hash checks")
    tasks = bundle.get("tasks")
    rows = bundle.get("rows")
    if not isinstance(tasks, list) or not isinstance(rows, list):
        raise ValueError("input bundle must contain task and row arrays")
    if int(bootstrap_replicates) < 1:
        raise ValueError("bootstrap_replicates must be positive")

    task_index = {}
    for record in tasks:
        if not isinstance(record, dict):
            continue
        task = record.get("task", {})
        if (record.get("kind") != "growth" or "E2" not in record.get("experiments", [])
                or int(task.get("family", -1)) != 50):
            continue
        condition = _task_condition(task)
        if condition is None:
            continue
        key = (condition, int(task.get("history", -1)), int(task.get("root", -1)))
        task_index.setdefault(key, []).append(record)

    row_index: dict[tuple[str, int], list[dict[str, Any]]] = {}
    for row in rows:
        if not isinstance(row, dict) or row.get("task_id") is None:
            continue
        try:
            key = (str(row["task_id"]), int(row["generation"]))
        except (KeyError, TypeError, ValueError):
            continue
        row_index.setdefault(key, []).append(row)

    groups = []
    for a_pct, b_pct in AB_PCT:
        condition_key = (float(Q_PCT), float(a_pct), float(b_pct),
                         "single_edge", "uniform_edge")
        condition = _condition(Q_PCT, a_pct, b_pct)
        for root in ROOTS:
            for generation in GENERATIONS:
                history_rows = []
                observed = []
                expected_values = []
                for history in HISTORIES:
                    key = (condition_key, history, root)
                    candidates = task_index.get(key, [])
                    if len(candidates) == 0:
                        history_rows.append({"history": history, "task_id": None,
                            "status": "MISSING_TASK", "expected": None,
                            "observed": None, "residual": None})
                        continue
                    if len(candidates) > 1:
                        history_rows.append({"history": history,
                            "task_id": [x.get("id") for x in candidates],
                            "status": "DUPLICATE_TASK", "expected": None,
                            "observed": None, "residual": None})
                        continue
                    task_record = candidates[0]
                    task_id = str(task_record.get("id"))
                    expected, events, edge_count = _expected(root, Q_PCT, a_pct, b_pct,
                                                              generation, "single_edge")
                    scheduler_status = task_record.get("scheduler_status", "MISSING_STATUS")
                    if scheduler_status != "COMPUTED":
                        history_rows.append({"history": history, "task_id": task_id,
                            "status": scheduler_status, "expected": expected,
                            "observed": None, "residual": None,
                            "scheduler_status": scheduler_status,
                            "reason": "rows from a task without COMPUTED state are excluded",
                            "expected_events": events, "expected_edges": edge_count})
                        continue
                    matches = row_index.get((task_id, generation), [])
                    if len(matches) == 0:
                        status = task_record.get("scheduler_status", "MISSING_ROW")
                        history_rows.append({"history": history, "task_id": task_id,
                            "status": "MISSING_ROW" if status == "COMPUTED" else status,
                            "expected": expected, "observed": None, "residual": None,
                            "expected_events": events, "expected_edges": edge_count})
                        continue
                    if len(matches) > 1:
                        history_rows.append({"history": history, "task_id": task_id,
                            "status": "DUPLICATE_ROW", "expected": expected,
                            "observed": None, "residual": None})
                        continue
                    row = matches[0]
                    row_status = row.get("status", "MISSING_STATUS")
                    if row_status != "COMPUTED":
                        history_rows.append({"history": history, "task_id": task_id,
                            "status": row_status, "expected": expected,
                            "observed": None, "residual": None,
                            "scheduler_status": task_record.get("scheduler_status"),
                            "expected_events": events, "expected_edges": edge_count})
                        continue
                    actual = row.get("active_D_share")
                    initial_n, initial_m = INITIALS["single_edge"]
                    expected_n = initial_n + 4 * events
                    expected_m = initial_m + 5 * events
                    if row.get("n") is None or row.get("M") is None:
                        history_rows.append({"history": history, "task_id": task_id,
                            "status": "MISSING_SIZE_METADATA", "expected": expected,
                            "observed": None, "residual": None,
                            "expected_events": events, "expected_n": expected_n,
                            "expected_edges": expected_m})
                        continue
                    if int(row["n"]) != expected_n or int(row["M"]) != expected_m:
                        history_rows.append({"history": history, "task_id": task_id,
                            "status": "GENERATION_SIZE_MISMATCH", "expected": expected,
                            "observed": None, "residual": None,
                            "observed_n": int(row["n"]), "expected_n": expected_n,
                            "observed_edges": int(row["M"]), "expected_edges": expected_m})
                        continue
                    if actual is None or not np.isfinite(float(actual)):
                        history_rows.append({"history": history, "task_id": task_id,
                            "status": "BLOCKED_ACTIVE_SHARE_MISSING", "expected": expected,
                            "observed": None, "residual": None})
                        continue
                    actual = float(actual)
                    if not (0 <= actual <= 1):
                        history_rows.append({"history": history, "task_id": task_id,
                            "status": "INVALID_ACTIVE_SHARE", "expected": expected,
                            "observed": actual, "residual": None})
                        continue
                    recorded = row.get("identity_expected")
                    recorded_status = ("NOT_RECORDED" if recorded is None else
                        "MATCH" if np.isclose(float(recorded), expected, atol=1e-12, rtol=0)
                        else "MISMATCH")
                    recorded_local = row.get("identity_recorded")
                    local_status = ("NOT_RECORDED" if recorded_local is None else
                        "MATCH" if np.isclose(float(recorded_local), expected, atol=1e-12, rtol=0)
                        else "MISMATCH")
                    residual = actual - expected
                    observed.append(actual); expected_values.append(expected)
                    history_rows.append({"history": history, "task_id": task_id,
                        "status": "COMPUTED", "expected": expected,
                        "observed": actual, "residual": residual,
                        "recorded_expected": recorded,
                        "recorded_expected_check": recorded_status,
                        "recorded_runner_identity_check": local_status,
                        "expected_events": events, "expected_edges": edge_count,
                        "expected_n": expected_n,
                        "scheduler_status": task_record.get("scheduler_status")})
                missing_statuses = {}
                for record in history_rows:
                    if record["status"] != "COMPUTED":
                        missing_statuses[record["status"]] = missing_statuses.get(record["status"], 0) + 1
                complete_rows = [x for x in history_rows if x["status"] == "COMPUTED"]
                residuals = [x["residual"] for x in complete_rows]
                if len(residuals) >= 2:
                    rng = np.random.default_rng(int(bootstrap_seed) + len(groups) * 1009)
                    samples = np.asarray(residuals, dtype=float)[rng.integers(
                        0, len(residuals), size=(int(bootstrap_replicates), len(residuals)))].mean(axis=1)
                    residual_ci = np.quantile(samples, [0.025, 0.975]).tolist()
                    residual_bootstrap_status = "COMPUTED_COMPLETE_CASE_DESCRIPTIVE"
                else:
                    residual_ci = None
                    residual_bootstrap_status = "UNAVAILABLE_INSUFFICIENT_COMPLETE_HISTORIES"
                groups.append({"condition": condition, "root": root, "generation": generation,
                    "expected_histories": len(HISTORIES), "computed_histories": len(residuals),
                    "missing_histories": len(HISTORIES) - len(residuals),
                    "missing_status_counts": missing_statuses,
                    "expected_mean": float(np.mean(expected_values)) if expected_values else None,
                    "observed_mean": float(np.mean(observed)) if observed else None,
                    "mean_observed_minus_expected": float(np.mean(residuals)) if residuals else None,
                    "residual_bootstrap_ci95": residual_ci,
                    "residual_bootstrap_status": residual_bootstrap_status,
                    "residual_bootstrap_replicates": int(bootstrap_replicates),
                    "residual_bootstrap_unit": "whole history; complete computed histories only, groupwise marginal descriptive interval",
                    "complete_history_ids": [x["history"] for x in complete_rows],
                    "history_rows": history_rows,
                    "status": "PARTIAL_DESCRIPTIVE" if len(residuals) < len(HISTORIES) else "COMPLETE_DESCRIPTIVE"})

    return {"schema": SCHEMA, "schema_version": 1,
        "input_schema": bundle.get("schema"),
        "input_bundle_sha256": bundle.get("source_sha256"),
        "expected_history_ids": list(HISTORIES), "expected_roots": list(ROOTS),
        "expected_generations": list(GENERATIONS),
        "expected_condition_count": len(AB_PCT), "expected_group_count": len(groups),
        "residual_bootstrap_replicates": int(bootstrap_replicates),
        "residual_bootstrap_seed": int(bootstrap_seed),
        "release_ledger_validation": ("CHECKED_OK" if release_checks is not None else "SYNTHETIC_OR_UNSPECIFIED"),
        "identity_null": "exact finite-event identity-kernel expectation; topology-free",
        "residual_orientation": "observed active_D_share minus expected identity share",
        "missing_rows_are_not_measurements": True,
        "decision_status": "NOT_A_CONFIRMATORY_VERDICT",
        "groups": groups}


def analyze_file(path: Path) -> dict[str, Any]:
    body = path.read_bytes()
    bundle = json.loads(body)
    bundle["source_sha256"] = hashlib.sha256(body).hexdigest()
    return analyze_bundle(bundle)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bundle", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args(argv)
    result = analyze_file(args.bundle)
    args.output.write_text(json.dumps(result, sort_keys=True, indent=2, allow_nan=False) + "\n")
    print(json.dumps({"output": str(args.output), "sha256": sha256(args.output),
                      "groups": result["expected_group_count"],
                      "decision_status": result["decision_status"]}))


if __name__ == "__main__":
    main()
