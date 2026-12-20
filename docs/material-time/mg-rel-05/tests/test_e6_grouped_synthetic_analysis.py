"""Synthetic tests for the outcome-blind grouped E6 analysis adapter."""
from __future__ import annotations

import importlib.util
from pathlib import Path

import numpy as np
import pytest


MODULE_PATH = Path(__file__).resolve().parents[1] / "e6_grouped_synthetic_analysis.py"
SPEC = importlib.util.spec_from_file_location("e6_grouped_synthetic_analysis", MODULE_PATH)
e6 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(e6)


def _fixture(noise=True):
    rows = []
    eps = {"h0": -0.07, "h1": -0.02, "h2": 0.02, "h3": 0.07}
    for g in range(3, 9):
        diameter = 2 ** (g - 1)
        for h, delta in eps.items():
            for root in ("r0", "r1"):
                # Diameter-proportional population with a paired history effect.
                value = (0.25 + delta if root == "r0" else 0.30 + delta) * diameter
                if not noise:
                    value = 2.0
                rows.append({"generation": g, "diameter": diameter,
                             "observable": "scale", "history": h, "root": root,
                             "value": value, "status": "COMPUTED"})
    return rows


def test_groups_keep_all_histories_and_roots_and_bootstrap_is_reproducible():
    rows = _fixture()
    a = e6.analyze_grouped(rows, bootstrap_draws=100, seed=7)["results"][0]
    b = e6.analyze_grouped(rows, bootstrap_draws=100, seed=7)["results"][0]
    assert a["counts"]["computed"] == 48
    assert a["selected_model"] == "diameter_proportional"
    assert a["uncertainty"] == b["uncertainty"]
    assert a["uncertainty"]["valid_draws"] == 100
    assert a["uncertainty"]["status"] == "COMPUTED"
    assert set(a["uncertainty"]["selection_probability"]) == {"constant", "diameter_proportional"}


def test_selection_does_not_change_when_only_holdout_values_change():
    rows = _fixture()
    first = e6.analyze_grouped(rows, bootstrap_draws=40, seed=4)["results"][0]
    changed = [dict(r) for r in rows]
    for row in changed:
        if row["generation"] in (7, 8):
            row["value"] += (1000 if row["generation"] == 7 else -700)
    second = e6.analyze_grouped(changed, bootstrap_draws=40, seed=4)["results"][0]
    assert first["selected_model"] == second["selected_model"]
    assert first["training_cv_rmse"] == second["training_cv_rmse"]


def test_missing_censored_and_zero_rows_have_explicit_handling():
    rows = _fixture()
    rows[0]["value"] = None  # COMPUTED but no numeric result
    rows[1]["status"] = "CENSORED"
    for row in rows:
        if row["generation"] in (7, 8):
            row["value"] = 0.0
    result = e6.analyze_grouped(rows, bootstrap_draws=30)["results"][0]
    assert result["counts"]["computed"] == 46
    assert result["counts"]["censored"] == 1
    assert result["counts"]["missing_or_failed"] == 1
    assert all(m["heldout_rmse"] is not None for m in result["models"])


def test_all_censored_and_duplicate_keys_are_not_silently_aggregated():
    rows = _fixture()
    for row in rows:
        row["status"], row["value"] = "CENSORED", None
    result = e6.analyze_grouped(rows)["results"][0]
    assert result["status"] == "UNRESOLVED_NO_RESOLVED_SCALE"
    assert result["counts"]["censored"] == 48

    with pytest.raises(ValueError, match="duplicate grouped observation key"):
        e6.analyze_grouped(_fixture() + [_fixture()[0]])


def test_constant_fit_and_too_few_history_uncertainty_status():
    result = e6.analyze_grouped(_fixture(noise=False), bootstrap_draws=20)["results"][0]
    assert result["selected_model"] == "constant"
    one_history = [r for r in _fixture() if r["history"] == "h0"]
    result = e6.analyze_grouped(one_history, bootstrap_draws=20)["results"][0]
    assert result["uncertainty"]["status"] == "UNRESOLVED_TOO_FEW_HISTORIES"
