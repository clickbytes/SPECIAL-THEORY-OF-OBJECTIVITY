"""Synthetic known-case checks for E1 G1 exact-binomial status logic."""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import numpy as np
from scipy.stats import beta

MODULE_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(MODULE_DIR))
import pilot_review as review


def _rows(status_by_arm):
    rows = []
    for history in review.HISTORIES:
        for root in review.ROOTS:
            for kernel in review.BRANCHES:
                status = status_by_arm.get((kernel, root, history), "PENDING")
                row = {"history": history, "root": root, "kernel": kernel,
                       "task_id": f"synthetic-{history}-{root}-{kernel}",
                       "g1_status": status, "g1": {}, "composition": {}, "f64": {}}
                for generation in review.GENERATIONS:
                    i = history - 201
                    row["composition"][str(generation)] = {
                        "status": "COMPUTED",
                        "active_D_share": .4 + .001*i + .002*root,
                        "cumulative_D_fraction": .5 + .0005*i + .003*root}
                    row["f64"][str(generation)] = {
                        tag: {"status": "COMPUTED", "F64": .5 + .001*i - .01*root}
                        for tag in review.TAGS}
                rows.append(row)
    rows.extend([
        {"history": h, "root": r, "kernel": k, "task_id": f"synthetic-{h}-{r}-{k}",
         "g1_status": "REFERENCE", "g1": {}, "composition": {}, "f64": {}}
        for h in review.HISTORIES for r, k in ((0, "pure_t"), (1, "pure_d"))])
    return rows


def test_missing_and_failed_slots_stay_in_fixed_eight_trial_cp_denominator():
    statuses = {}
    for h in review.HISTORIES:
        statuses["candidate", 0, h] = "PASS"
        statuses["candidate", 1, h] = "PASS"
    statuses["candidate", 0, 208] = "PENDING"
    statuses["candidate", 1, 208] = "FAIL"
    result = review.summarize(_rows(statuses), bootstrap_replicates=10_000)
    root0 = result["g1"]["exact_binomial"]["candidate:r0"]
    root1 = result["g1"]["exact_binomial"]["candidate:r1"]
    assert (root0["successes"], root0["trials"], root0["missing"]) == (7, 8, 1)
    assert (root1["successes"], root1["trials"], root1["missing"]) == (7, 8, 0)
    assert root0["missing_as_failure"] is True
    assert root0["cp_lower"] == beta.ppf(.05, 7, 2)
    assert root1["cp_lower"] == root0["cp_lower"]
    assert root0["statuses"][-1] == "PENDING"
    assert root1["statuses"][-1] == "FAIL"


def test_h202_partial_does_not_inflate_branch_root_trials_or_pool_64_as_independent():
    statuses = {("candidate", 0, 201): "PASS",
                ("candidate", 0, 202): "PASS",
                ("candidate", 1, 201): "PASS",
                ("candidate", 1, 202): "PENDING"}
    result = review.summarize(_rows(statuses), bootstrap_replicates=10_000)
    r0 = result["g1"]["exact_binomial"]["candidate:r0"]
    r1 = result["g1"]["exact_binomial"]["candidate:r1"]
    assert (r0["successes"], r0["trials"], r0["missing"]) == (2, 8, 6)
    assert (r1["successes"], r1["trials"], r1["missing"]) == (1, 8, 7)
    assert set(result["g1"]["exact_binomial"]) == set(review.PRIMARY_G1)
    # There is deliberately no pooled 64-cell binomial: branch/root outcomes
    # within each history are clustered, and the gate is expressed per arm.
    assert "pooled" not in result["g1"]


def test_g1_exact_binomial_and_continuous_equivalence_columns_are_separate():
    statuses = {(kernel, root, h): "PASS" for h in review.HISTORIES
                for root in review.ROOTS for kernel in review.BRANCHES}
    rows = _rows(statuses)
    first = review.summarize(rows, bootstrap_replicates=10_000)
    # Change only a G1 status: continuous composition contrast stays identical.
    changed_status = [dict(r) for r in rows]
    candidate_root1_h201 = next(r for r in changed_status
                                if (r["history"], r["root"], r["kernel"]) == (201, 1, "candidate"))
    candidate_root1_h201["g1_status"] = "PENDING"
    second = review.summarize(changed_status, bootstrap_replicates=10_000)
    name = "active_root_gap_g7:candidate"
    assert first["continuous"]["contrasts"][name]["estimate"] == second["continuous"]["contrasts"][name]["estimate"]
    assert first["g1"]["exact_binomial"]["candidate:r1"]["successes"] == 8
    assert second["g1"]["exact_binomial"]["candidate:r1"]["successes"] == 7

    # Change only the continuous arm values: the binomial success count stays fixed.
    changed_continuous = [dict(r) for r in rows]
    for r in changed_continuous:
        if r["kernel"] == "candidate" and r["root"] == 1:
            r["composition"]["7"]["active_D_share"] += .25
    third = review.summarize(changed_continuous, bootstrap_replicates=10_000)
    assert third["g1"]["exact_binomial"]["candidate:r1"]["successes"] == 8
    assert third["continuous"]["contrasts"][name]["estimate"] != first["continuous"]["contrasts"][name]["estimate"]
    assert set(review.PRIMARY_EQUIVALENCE).issubset(third["continuous"]["contrast_names"])
