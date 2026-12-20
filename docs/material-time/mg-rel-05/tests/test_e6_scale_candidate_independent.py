"""Independent synthetic checks for the E6 scale-candidate helper."""
from __future__ import annotations

import importlib.util
from pathlib import Path

import numpy as np


MODULE_PATH = Path(__file__).resolve().parents[1] / "e6_scale_candidate_review.py"
SPEC = importlib.util.spec_from_file_location("e6_scale_candidate_review", MODULE_PATH)
e6 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(e6)


def _rows(values, observable="scale", statuses=None):
    rows = []
    for i, value in enumerate(values, start=3):
        rows.append({"generation": i, "diameter": 2 ** (i - 1),
                     "observable": observable, "value": value,
                     "status": (statuses or {}).get(i, "COMPUTED")})
    return rows


def test_noisy_proportional_fit_uses_training_only_parameters():
    # Fixed small perturbations keep this deterministic and check that test
    # values do not enter the slope. The last two generations are held out.
    rows = _rows([2.1, 3.8, 8.3, 15.7, 40.0, 100.0])
    result = e6.compare_scale_models(rows)[0]
    model = next(m for m in result["models"] if m["model"] == "diameter_proportional")
    expected = sum((2 ** (g - 1)) * y for g, y in zip(range(3, 7), [2.1, 3.8, 8.3, 15.7])) / sum((2 ** (g - 1)) ** 2 for g in range(3, 7))
    assert np.isclose(model["training_parameters"]["slope_through_origin"], expected)
    assert result["heldout_generations"] == [7, 8]


def test_censored_rows_are_counted_but_not_imputed():
    rows = _rows([None, None, 2.0, 4.0, None, None], statuses={3: "CENSORED", 4: "CENSORED", 7: "CENSORED", 8: "CENSORED"})
    result = e6.compare_scale_models(rows)[0]
    assert result["n_censored"] == 4
    assert result["n_computed"] == 2
    assert result["status"] == "UNRESOLVED_INSUFFICIENT_TRAIN_OR_HOLDOUT"

    all_censored = e6.compare_scale_models(_rows([None] * 6, statuses={g: "CENSORED" for g in range(3, 9)}))[0]
    assert all_censored["status"] == "UNRESOLVED_NO_RESOLVED_SCALE"
    assert all_censored["n_censored"] == 6


def test_missing_numeric_value_and_zero_holdout_need_explicit_status_handling():
    rows = _rows([2.0, 3.0, 4.0, 5.0, 6.0, 7.0])
    rows[0]["value"] = None  # status remains COMPUTED, though no value exists
    result = e6.compare_scale_models(rows)[0]
    assert result["n_computed"] == 5
    # Current helper excludes the row from the fit but doesn't count it in
    # n_missing_or_failed because the status string still says COMPUTED.
    assert result["n_missing_or_failed"] == 0
    # Relative RMSE is undefined for an all-zero holdout; selecting a winner
    # currently compares None keys and raises TypeError.
    import pytest
    zero_rows = _rows([2.0, 3.0, 4.0, 5.0, 0.0, 0.0])
    with pytest.raises(TypeError):
        e6.compare_scale_models(zero_rows)


def test_heldout_winner_is_descriptive_and_changes_with_heldout_values():
    first = _rows([4.0, 4.1, 3.9, 4.0, 4.0, 4.0])
    second = [dict(r) for r in first]
    second[-2]["value"] = 20.0
    second[-1]["value"] = 40.0
    a = e6.compare_scale_models(first)[0]
    b = e6.compare_scale_models(second)[0]
    assert a["descriptive_winner"] == "constant"
    assert b["descriptive_winner"] != a["descriptive_winner"]
    # The helper reports point predictions only: no interval or uncertainty.
    assert all("heldout_predictions" in m and "prediction_interval" not in m for m in a["models"])


def test_cross_observable_collapses_duplicate_generation_rows():
    rows = []
    for g in range(3, 9):
        for root, factor in (("r0", 1.0), ("r1", 10.0)):
            rows.extend([
                {"generation": g, "root": root, "observable": "correlation_length", "value": factor * g, "status": "COMPUTED"},
                {"generation": g, "root": root, "observable": "transport_time", "value": factor * g * g, "status": "COMPUTED"},
            ])
    result = e6._cross_observable(rows)
    # by[g][observable] overwrites one root with the other; root pairing and
    # history-level uncertainty are absent from this scalar-generation API.
    assert result["status"] == "COMPUTED"
    assert result["training_generations"] == [3, 4, 5, 6]
    assert "root" not in result and "prediction_interval" not in result
