"""Proposition TC (proofs/trace_coupling.py, SIRA S166) as tests. Run: python -m pytest -q tests/test_trace_coupling.py"""
import os
import sys

import pytest
import sympy as sp

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "proofs"))
import trace_coupling as tc  # noqa: E402


@pytest.mark.parametrize("prop", tc.ALL, ids=lambda f: f.__name__)
def test_symbolic(prop):
    assert prop()


def test_dd_exchange_coefficient_is_one():
    assert tc.tc1_dd_normalisation() == 1                              # DD eq. 2: 1 + alpha_A alpha_B


def test_trace_coupling_leaves_v_over_lambda_fixed():
    rate = tc.tc2_general().subs(tc.dh, tc.dg)
    assert sp.simplify(rate) == 0
    for q in (0, sp.Rational(1, 10), 1):                               # whatever the source's charge
        assert sp.simplify(rate.subs(tc.QE, q)) == 0


def test_higgs_only_factor():
    rate = tc.tc4_higgs_only_case()
    assert sp.simplify(rate + tc.dh ** 2 * tc.QE) == 0                 # factor 1 x Q_E in DD units
    assert sp.simplify(rate.subs(tc.QE, 1) + tc.dh ** 2) == 0          # L8's unit source charge


def test_l8_factor_two_is_the_planck_convention():
    assert tc.tc5_l8_in_dd_units()


def test_l15_per_case():
    case_b, (d_a, a_a) = tc.tc6_l15_per_case()
    for d_max, a_min in case_b:
        assert 2.4e5 < a_min < 2.7e5                                    # not 9e5: weaker by sqrt(Q_E)
    assert 395 < a_a < 405                                              # case (a): only gamma bounds d


def test_wrong_convention_gives_another_factor():
    """Failure check: halving the kinetic term (the '2 alpha_A alpha_B' reading) doubles the factor."""
    wrong = tc.tc4_higgs_only_case(kin=sp.Rational(1, 2))
    right = tc.tc4_higgs_only_case()
    assert sp.simplify(wrong / right) == 2
    assert tc.tc1_dd_normalisation(kin=sp.Rational(1, 2)) != 1
    with pytest.raises(AssertionError):                                 # it does not reproduce DD eq. 2
        assert tc.tc1_dd_normalisation(kin=sp.Rational(1, 2)) == 1
