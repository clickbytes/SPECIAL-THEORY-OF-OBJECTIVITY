"""Every proposition of proofs/ as a test. Run: python -m pytest -q"""
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "proofs"))
import bridges  # noqa: E402
import desert  # noqa: E402
import scale  # noqa: E402
import trace  # noqa: E402


@pytest.mark.parametrize("prop", scale.ALL + trace.ALL + bridges.ALL, ids=lambda f: f.__name__)
def test_symbolic(prop):
    assert prop()


def test_radiation_clock():
    assert abs(desert.d1_radiation_clock() - 2.34e-7) < 0.01e-7
    t = {name: sec for name, _, sec in desert.epochs()}
    assert 1.0e-28 < t["Standard Model lambda = 0, 4.5e10 GeV"] < 1.3e-28      # the conversation said 1e-27
    assert 8e-12 < t["electroweak transition, about 160 GeV"] < 1e-11


def test_no_mass_no_trace():
    assert desert.d2_no_mass_no_trace()


def test_foundation_standard_model():
    m_t, beta, lam = desert.d3_foundation_standard_model()
    assert round(m_t, 2) == 170.97 and beta > 1e-4 and lam < 0


def test_two_conditions_predict_nothing():
    kappa, y_N, det, cond = desert.d4_two_conditions_two_couplings()
    assert abs(kappa - 0.3046) < 5e-4 and abs(y_N - 0.5713) < 5e-4 and det != 0
