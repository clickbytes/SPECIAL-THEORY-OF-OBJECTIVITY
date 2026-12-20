"""Synthetic-only tests for the partial E2 identity readout."""
import json
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import e2_identity_partial_readout as readout
from identity_root_memory import identity_share


def _synthetic_bundle():
    tasks, rows = [], []
    for a_pct, b_pct in readout.AB_PCT:
        for history in readout.HISTORIES:
            for root in readout.ROOTS:
                task_id = f"grow:E2:q50:a{a_pct}:b{b_pct}:h{history}:r{root}"
                task = dict(family=50, history=history, root=root, q=50,
                            a=a_pct, b=b_pct, kernel="identity",
                            schedule="uniform_edge", initial_graph="single_edge")
                tasks.append(dict(id=task_id, task=task, kind="growth", experiments=["E2"],
                                  gmax=7, scheduler_status="COMPUTED"))
                for generation in readout.GENERATIONS:
                    events = readout.identity.event_count(generation)
                    expected = identity_share(root, .5, a_pct / 100, b_pct / 100, events, 1)
                    offset = (history - 204.5) * 0.0001
                    observed = min(1.0, max(0.0, expected + offset))
                    rows.append(dict(task_id=task_id, generation=generation, status="COMPUTED",
                        active_D_share=observed, identity_expected=expected,
                        identity_recorded=expected, n=2 + 4 * events,
                        M=1 + 5 * events))
    return dict(schema=readout.INPUT_SCHEMA, schema_version=1, tasks=tasks, rows=rows)


def _group(result, a_pct, b_pct, root, generation):
    return next(g for g in result["groups"]
        if g["condition"]["a_pct"] == a_pct and g["condition"]["b_pct"] == b_pct
        and g["root"] == root and g["generation"] == generation)


def test_full_synthetic_identity_grid_has_80_explicit_groups_and_exact_expected_means():
    result = readout.analyze_bundle(_synthetic_bundle())
    assert result["expected_group_count"] == 8 * 2 * 5
    assert result["decision_status"] == "NOT_A_CONFIRMATORY_VERDICT"
    cell = _group(result, 5, 45, 0, 3)
    assert cell["status"] == "COMPLETE_DESCRIPTIVE"
    assert cell["expected_histories"] == 8 and cell["computed_histories"] == 8
    expected = identity_share(0, .5, .05, .45, 43, 1)
    assert cell["expected_mean"] == pytest.approx(expected)
    assert cell["mean_observed_minus_expected"] == pytest.approx(0.0, abs=1e-14)
    assert np.ptp([r["residual"] for r in cell["history_rows"]]) > 0
    assert all(r["recorded_expected_check"] == "MATCH" for r in cell["history_rows"])
    assert all(r["recorded_runner_identity_check"] == "MATCH" for r in cell["history_rows"])


def test_missing_history_and_missing_generation_row_remain_in_eight_history_denominator():
    bundle = _synthetic_bundle()
    row_to_remove = next(r for r in bundle["rows"] if r["task_id"].endswith("h208:r0")
                         and r["generation"] == 5)
    bundle["rows"].remove(row_to_remove)
    result = readout.analyze_bundle(bundle)
    cell = _group(result, 5, 45, 0, 5)
    assert cell["expected_histories"] == 8
    assert cell["computed_histories"] == 7
    assert cell["missing_histories"] == 1
    assert cell["missing_status_counts"] == {"MISSING_ROW": 1}
    assert cell["history_rows"][-1]["status"] == "MISSING_ROW"


def test_noncomputed_rows_are_not_treated_as_observed_values_and_schema_is_checked():
    bundle = _synthetic_bundle()
    row = next(r for r in bundle["rows"] if r["task_id"].endswith("h201:r1")
               and r["generation"] == 3 and ":a0:b0:" in r["task_id"])
    row["status"] = "PENDING"
    row.pop("active_D_share")
    result = readout.analyze_bundle(bundle)
    cell = _group(result, 0, 0, 1, 3)
    assert cell["computed_histories"] == 7
    assert cell["missing_status_counts"] == {"PENDING": 1}
    pending_task = next(t for t in bundle["tasks"] if t["id"].endswith("h202:r0")
                        and ":a0:b0:" in t["id"])
    pending_task["scheduler_status"] = "PENDING"
    result = readout.analyze_bundle(bundle)
    gated = _group(result, 0, 0, 0, 3)
    assert gated["computed_histories"] == 7
    assert gated["missing_status_counts"] == {"PENDING": 1}
    bundle["schema"] = "wrong"
    with pytest.raises(ValueError, match="expected input schema"):
        readout.analyze_bundle(bundle)


def test_file_input_hash_is_preserved_in_output(tmp_path):
    source = tmp_path / "bundle.json"
    source.write_text(json.dumps(_synthetic_bundle()))
    result = readout.analyze_file(source)
    import hashlib
    assert result["input_bundle_sha256"] == hashlib.sha256(source.read_bytes()).hexdigest()


def test_generation_size_mismatch_and_failed_release_check_are_explicit():
    bundle = _synthetic_bundle()
    row = next(r for r in bundle["rows"] if r["task_id"].endswith("h201:r0")
               and ":a5:b45:" in r["task_id"] and r["generation"] == 3)
    row["M"] += 5
    result = readout.analyze_bundle(bundle)
    cell = _group(result, 5, 45, 0, 3)
    assert cell["computed_histories"] == 7
    assert cell["missing_status_counts"] == {"GENERATION_SIZE_MISMATCH": 1}
    bundle["release_ledger_checks"] = [dict(status="MISMATCH")]
    with pytest.raises(ValueError, match="failed release-ledger hash checks"):
        readout.analyze_bundle(bundle)
