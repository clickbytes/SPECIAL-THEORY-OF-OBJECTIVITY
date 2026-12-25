"""Proposition QF (proofs/quadratic_field.py, SIRA M179) as tests. Run: python -m pytest -q tests/test_quadratic_field.py"""
import math
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "proofs"))
import quadratic_field as qf  # noqa: E402


@pytest.mark.parametrize("prop", qf.ALL, ids=lambda f: f.__name__)
def test_symbolic(prop):
    assert prop()


def test_bounds_are_the_n5_numbers():
    assert qf.drift_bound() == pytest.approx(1.04e-16, rel=0.01)
    assert qf.quasar_bound() == pytest.approx(5.3e-6, rel=0.01)


@pytest.mark.parametrize("xi,lo,hi", [(1.0, 3.22e-30, 3.38e-29), (2.0, 1.34e-29, 6.77e-29), (3.0, 3.12e-29, 1.02e-28)])
def test_window_edges(xi, lo, hi):
    w = qf.window(xi)
    assert w[0] == pytest.approx(lo, rel=0.03)
    assert w[1] == pytest.approx(hi, rel=0.01)


def test_window_width_by_xi_and_for_their_union():
    # the registered prediction said "narrower than one decade". It was registered with 8.4e-17; rescored with 1.04e-16 it holds for the free
    # field (xi = 1.5) and for xi = 2 and 3, but not for the sudden switch at xi = 1 (1.02 decades), nor the union
    widths = [math.log10(qf.window(x)[1] / qf.window(x)[0]) for x in (qf.XI_FREE, 2.0, 3.0)]
    assert all(w < 1.0 for w in widths)
    assert 1.0 < math.log10(qf.window(1.0)[1] / qf.window(1.0)[0]) < 1.05
    union = math.log10(qf.window(3.0)[1] / qf.window(1.0)[0])
    assert 1.4 < union < 1.6


def test_drift_at_the_upper_edge_is_between_a_ninth_and_half_of_the_bound():
    # drift today = m dv / (1 + z_osc)^3 saturates the bound at m_lo and falls towards m_hi; exact values
    # (radiation at z = 1100 makes the matter-era estimate lo/hi 15 to 20 percent too low)
    for xi, expected in ((1.0, 0.117), (2.0, 0.234), (3.0, 0.351)):
        lo, hi = qf.window(xi)
        z = qf.onset_redshift(hi * (1 - 1e-9), xi)
        d_hi = qf.m_per_year(hi) * 1e-2 / (1 + z) ** 3 / qf.drift_bound()
        assert d_hi == pytest.approx(expected, rel=0.01)
        assert 1 / 9 < d_hi < 0.5


def test_failure_a_linear_coupling_closes_the_window():
    # the same field with a linear coupling (N7) cannot carry 1 percent anywhere: at most about 3e-6
    best = 0.0
    for e in range(-31, -26):
        for f in (1, 3):
            d = qf.max_shift_quadratic(f * 10.0 ** e, 1.0, exponent=1.5)
            best = max(best, d or 0.0)
    assert best < 1e-5


def test_energy_condition_is_independent_of_mass():
    assert qf.energy_fraction(1e-2, 1.0, 0.37) == pytest.approx(0.009, rel=0.02)   # Fung et al.: dv 1 percent, x about 1 percent
    assert qf.phi_ini_over_mpl(1e-2, 1.0) == pytest.approx(0.141, rel=0.01)


def test_free_field_has_onset_factor_three_halves():
    assert qf.qf6_free_field_has_xi_three_halves()


def test_window_of_the_free_field_xi_one_and_a_half():
    # V185 F1: an independent root-finder gave 9.265e-30 eV at the old clock bound; at 1.04e-16 the lower edge is
    # 7.40e-30 (not re-checked by V185); upper edge 5.077e-29 eV; top shift 0.057; C_min 0.25
    lo, hi = qf.window(qf.XI_FREE)
    assert lo == pytest.approx(7.40e-30, rel=0.02)
    assert hi == pytest.approx(5.08e-29, rel=0.02)
    assert qf.max_shift_at_upper_edge(qf.XI_FREE) == pytest.approx(0.0569, rel=0.02)
    assert qf.min_coupling(1e-2, qf.XI_FREE) == pytest.approx(0.25, rel=0.01)


def test_failure_xi_is_not_free_a_sudden_switch_with_xi_one_overstates_the_window():
    # at xi = 1 the low edge 3.2e-30 eV is below the free field's 7.4e-30: it would need 2.25 times the drift
    lo1 = qf.window(1.0)[0]
    lo15 = qf.window(qf.XI_FREE)[0]
    assert lo15 / lo1 > 2.0
