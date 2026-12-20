"""Synthetic controls for the separate analysis-only E4 phase diagnostics."""
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import e4_phase_diagnostics as diag


def test_peak_shift_bootstrap_recovers_known_synthetic_peak_motion():
    q = np.linspace(0.1, 0.9, 17)
    centers = np.asarray([0.38, 0.46, 0.54])
    values = np.empty((len(centers), 12, len(q)))
    offsets = np.linspace(-0.006, 0.006, 12)
    for i, center in enumerate(centers):
        for h, offset in enumerate(offsets):
            values[i, h] = -((q - (center + offset)) ** 2)
    result = diag.peak_shifts(q, values, bootstrap=200, seed=3)
    locations = np.asarray([row["location"] for row in result["sizes"]])
    assert result["status"] == "COMPUTED"
    assert locations == pytest.approx(centers, abs=0.01)
    assert result["sizes"][-1]["shift_from_first_size_ci95"][0] > 0.1
    assert all(row["bootstrap_peak_valid"] == 200 for row in result["sizes"])


def test_peak_flat_tied_and_boundary_states_are_explicit():
    q = np.linspace(0, 1, 5)
    assert diag.peak_location(q, np.ones(5))["status"] == "NO_VARIATION"
    assert diag.peak_location(q, np.asarray([0, 1, 0, 1, 0]))["status"] == "NONUNIQUE_PEAK"
    assert diag.peak_location(q, np.asarray([3, 2, 1, 0, -1]))["status"] == "CENSORED_BOUNDARY_PEAK"
    values = np.broadcast_to(np.ones((2, 6, 1)), (2, 6, 5)).copy()
    out = diag.peak_shifts(q, values, bootstrap=20)
    assert [row["status"] for row in out["sizes"]] == ["NO_VARIATION", "NO_VARIATION"]
    assert all(row["peak_location_ci95"] is None for row in out["sizes"])


def test_crossing_detector_reports_unique_multiple_censored_and_coincident():
    q = np.linspace(0, 1, 9)
    assert diag._curve_crossings(q, q, 0.5 * np.ones_like(q))["status"] == "ONE_CROSSING"
    multi = diag._curve_crossings(q, (q - 0.25) * (q - 0.5) * (q - 0.75), np.zeros_like(q))
    assert multi["status"] == "MULTIPLE_CROSSINGS"
    assert multi["locations"] == pytest.approx([0.25, 0.5, 0.75])
    assert diag._curve_crossings(q, q + 1, q)["status"] == "CENSORED_NO_CROSSING_IN_WINDOW"
    assert diag._curve_crossings(q, q, q)["status"] == "COINCIDENT_CURVES"
    assert diag._curve_crossings(q, np.ones_like(q), np.ones_like(q))["status"] == "NO_VARIATION"


def _order_curve_for_binder(u):
    # For symmetric values ±a and ±b, the Binder value varies with a/b.
    k = (1.0 - u) * 1.5
    disc = np.sqrt(np.maximum(2 * k - 1, 1e-8))
    s = (1.0 - disc) / 2
    a = np.sqrt(np.maximum(s, 1e-8))
    b = np.sqrt(np.maximum(1 - s, 1e-8))
    return np.asarray([a, -a, a, -a, b, -b, b, -b])


def test_binder_crossing_uses_paired_whole_history_bootstrap_and_zero_status():
    q = np.linspace(0.1, 0.9, 9)
    m = np.empty((2, 8, len(q)))
    for j, qv in enumerate(q):
        u0, u1 = 0.39 + 0.08 * qv, 0.43
        for h in range(8):
            perturb = (h - 3.5) * 0.0005
            m[0, h, j] = _order_curve_for_binder(u0 + perturb)[h]
            m[1, h, j] = _order_curve_for_binder(u1 - perturb)[h]
    result = diag.binder_crossings(q, m, bootstrap=200, seed=11)
    pair = result["pairs"][0]
    assert pair["status"] == "ONE_CROSSING"
    assert pair["locations"][0] == pytest.approx(0.52, abs=0.03)
    assert pair["crossing_location_bootstrap"][0]["bootstrap_valid"] > 150
    assert result["bootstrap_unit"].startswith("whole history")
    zeros = np.zeros_like(m)
    zero_result = diag.binder_crossings(q, zeros, bootstrap=20)
    assert zero_result["pairs"][0]["status"] == "UNRESOLVED_ZERO_SECOND_MOMENT"


def test_heldout_size_prediction_is_paired_by_history_and_marks_flat_sizes():
    sizes = np.asarray([100., 200., 400., 800., 1600.])
    h = np.linspace(-0.03, 0.03, 16)
    values = np.asarray([2 + 3 / n + h * (1 + 1 / n) for n in sizes])
    out = diag.heldout_size_prediction(sizes, values, holdout_index=-1, bootstrap=300, seed=2)
    assert out["status"] == "COMPUTED"
    assert out["selected_beta"] == 1.0
    assert out["prediction"] == pytest.approx(2 + 3 / 1600, abs=1e-10)
    assert out["residual_ci95"] == pytest.approx([0.0, 0.0], abs=1e-12)
    assert sum(out["selected_beta_frequency"].values()) == 300
    flat = diag.heldout_size_prediction(sizes, np.ones((5, 16)) * 0.25, bootstrap=30)
    assert flat["status"] == "NO_SIZE_VARIATION"


def test_exact_identity_null_comparison_uses_root0_minus_root1_orientation():
    from identity_root_memory import identity_share, memory_product
    q, a, b, events = 0.5, 0.25, 0.25, 43
    expected_gap = identity_share(0, q, a, b, events) - identity_share(1, q, a, b, events)
    rows = np.tile([identity_share(0, q, a, b, events),
                    identity_share(1, q, a, b, events)], (12, 1))
    result = diag.identity_root_memory_comparison(rows, q=q, a=a, b=b, events=events,
                                                  bootstrap=100, seed=5)
    assert result["status"] == "COMPUTED"
    assert result["expected_gap"] == pytest.approx(expected_gap)
    assert result["expected_gap"] == pytest.approx(-memory_product(q, a, b, events))
    assert result["observed_minus_null"] == pytest.approx(0.0, abs=1e-14)
    assert result["paired_history_bootstrap_ci95"] == pytest.approx([expected_gap, expected_gap])
