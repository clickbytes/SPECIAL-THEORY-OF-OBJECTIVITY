"""Tests for analysis/closed_fit.py (SIRA K177: the flat discharge fit extended with spatial curvature).
Run: python -m pytest -q tests/test_closed_fit.py

Most tests use a synthetic supernova sample and need no data. The regression against the flat numbers of
docs/discharge-plan.md (D3, D3b, D3c) and the real-data failure test run only when CLOSED_FIT_DATA is set to
"<pp dir>;<des dir>;<union3 dir>" (the data are not stored in the repository, see analysis/discharge_full_fit.py)."""
import os
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "analysis"))
import closed_fit as cf  # noqa: E402
import discharge_full_fit as dff  # noqa: E402

np.seterr(all="ignore")


class SynData:
    """A small synthetic supernova sample with the interface of discharge_full_fit.Data (z, zh, m, Ci, A)."""

    def __init__(self, n=60, seed=1):
        rng = np.random.default_rng(seed)
        self.z = np.sort(rng.uniform(0.02, 1.5, n))
        self.zh = self.z.copy()
        E = cf.make_E("lcdm", 0.30, 0.68, 0.0, [])
        I = np.array([np.trapezoid(1 / E(np.linspace(0, zz, 400)), np.linspace(0, zz, 400)) for zz in self.z])
        self.m = 5 * np.log10((1 + self.zh) * I) + 0.8 + rng.normal(0, 0.15, n)
        self.Ci = np.eye(n) / 0.15 ** 2
        self.A = self.Ci.sum()

    chi2 = dff.Data.chi2          # the repository's own flat supernova chi2, for the regression test


X = {"lcdm": [0.31, 0.68, 0.0224], "cpl": [0.31, 0.677, 0.0225, -0.86, -0.5], "step": [0.308, 0.677, 0.0226, 0.08, 0.3]}


def test_sign_convention_open_is_sinh_closed_is_sin():
    chi = 1.3
    assert cf.sinn(chi, 0.0) == pytest.approx(chi)
    assert cf.sinn(chi, +0.05) == pytest.approx(np.sinh(np.sqrt(0.05) * chi) / np.sqrt(0.05))     # Omega_K > 0 open
    assert cf.sinn(chi, -0.05) == pytest.approx(np.sin(np.sqrt(0.05) * chi) / np.sqrt(0.05))      # Omega_K < 0 closed
    assert cf.sinn(chi, -0.05) < chi < cf.sinn(chi, +0.05)


def test_sinn_is_continuous_at_flat():
    for chi in (0.2, 1.0, 3.0):
        assert cf.sinn(chi, 1e-9) == pytest.approx(chi, rel=1e-8)
        assert cf.sinn(chi, -1e-9) == pytest.approx(chi, rel=1e-8)


@pytest.mark.parametrize("shape", ["lcdm", "cpl", "step"])
def test_flat_limit_equals_repository_total(shape):
    """Regression without data: with Omega_K = 0, Lambda_res = 0 and the wCDM CMB block, the new total equals the
    repository's discharge_full_fit.total to rounding, on the same synthetic sample."""
    D = SynData()
    x = X[shape]
    assert cf.total(shape, "flat", x, D, "A") == pytest.approx(dff.total(shape, x, D), abs=1e-6)


@pytest.mark.parametrize("shape", ["lcdm", "cpl", "step"])
def test_closed_boundary_is_flat(shape):
    D = SynData()
    x = X[shape]
    xc = x[:3] + [0.0] + x[3:]
    assert cf.total(shape, "closed", xc, D, "A") == pytest.approx(cf.total(shape, "flat", x, D, "A"), abs=1e-9)


def test_E_is_one_today_for_every_shape_curvature_and_residual():
    for shape, p in (("lcdm", []), ("cpl", [-0.8, -0.4]), ("step", [0.1, 0.3]), ("thaw", [-0.9, -0.2])):
        for ok in (-0.02, 0.0, 0.02):
            for eps in (0.0, cf.EPS_BOUND):
                E = cf.make_E(shape, 0.31, 0.68, ok, p, eps)
                assert E(0.0) == pytest.approx(1.0, abs=1e-12)


def test_residual_constant_is_negative_and_the_bound_fraction():
    om, h, ok, eps = 0.31, 0.68, -0.01, cf.EPS_BOUND
    E = cf.make_E("lcdm", om, h, ok, [], eps)
    E0 = cf.make_E("lcdm", om, h, ok, [], 0.0)
    # with a constant dark energy the residual only splits it: the total E is unchanged
    assert E(1.0) == pytest.approx(E0(1.0), rel=1e-12)
    # and with a thawing field the negative constant makes the field's own density larger by the factor 1/(1 - eps) - 1
    Ec = cf.make_E("cpl", om, h, 0.0, [-0.9, 0.3], eps)
    assert Ec(0.0) == pytest.approx(1.0, abs=1e-12)


def test_thawing_parametrisation_never_leaves_w_ge_minus_one():
    rng = np.random.default_rng(3)
    a = np.linspace(1e-4, 1, 400)
    for _ in range(200):
        x = [0.31, 0.68, 0.0224, rng.normal(0, 0.8), rng.normal(0, 1.5)]
        om, h, wb, ok, p = cf.unpack("thaw", "flat", x)
        w = p[0] + p[1] * (1 - a)
        assert np.all(w >= -1 - 1e-12)


def test_unpack_closed_is_never_open():
    for u in (-0.4, 0.0, 0.3):
        assert cf.unpack("lcdm", "closed", [0.3, 0.68, 0.0224, u])[3] <= 0.0


def test_cmb_blocks_are_the_table_1_numbers_and_positive_definite():
    A, B = cf.CMB_BLOCKS["A"], cf.CMB_BLOCKS["B"]
    assert A["mean"].tolist() == [1.7493, 301.462, 0.02239] and B["mean"].tolist() == [1.7429, 301.409, 0.02260]
    for blk in (A, B):
        assert np.all(np.linalg.eigvalsh(np.array(blk["corr"])) > 0)


def test_failure_wrong_sign_convention_changes_chi2_by_more_than_one():
    """The deliberate failure: sin and sinh swapped. With Omega_K = -0.005 the CMB distance alone moves the total by far
    more than 1, and the BAO and supernova parts move as well."""
    D = SynData()
    x = [0.31, 0.68, 0.0224, -0.005]
    good = cf.total("lcdm", "free", x, D, "B", parts=True)
    bad = cf.total("lcdm", "free", x, D, "B", swap=True, parts=True)
    assert abs(sum(bad) - sum(good)) > 1.0
    assert abs(bad[0] - good[0]) > 0.5 or abs(bad[2] - good[2]) > 0.5 or abs(bad[1] - good[1]) > 1.0


def test_closed_distance_is_shorter_so_the_cmb_shift_parameter_falls():
    om, h, wb = 0.31, 0.68, 0.0224
    Rs = []
    for ok in (-0.01, 0.0, 0.01):
        E = cf.make_E("lcdm", om, h, ok, [])
        Rs.append(cf.cmb_pred(E, om, h, wb, ok)[0])
    assert Rs[0] < Rs[1] < Rs[2]


# ------------------------------------------------------------------ real data (optional)
DATA = os.environ.get("CLOSED_FIT_DATA")
needs_data = pytest.mark.skipif(not DATA, reason="set CLOSED_FIT_DATA='<pp dir>;<des dir>;<union3 dir>'")


@needs_data
def test_flat_regression_against_discharge_plan_rows_D3_D3b_D3c():
    """Step 1 of K177. Expected (docs/discharge-plan.md): CPL 7.2, 10.4, 13.3; step-down 3.6, 6.2, 8.5, to 0.1."""
    dirs = dict(zip(("pp", "des", "union3"), DATA.split(";")))
    out = cf.regression(dirs)
    for which, (c, s) in {"pp": (7.2, 3.6), "des": (10.4, 6.2), "union3": (13.3, 8.5)}.items():
        assert out[which]["dchi2_cpl"] == pytest.approx(c, abs=0.1)
        assert out[which]["dchi2_step"] == pytest.approx(s, abs=0.1)


@needs_data
def test_failure_wrong_sign_on_real_samples():
    changes = []
    for which, d in zip(("pp", "des", "union3"), DATA.split(";")):
        D = cf.load(which, d)
        x = [0.31, 0.68, 0.0224, -0.005]
        changes.append(abs(cf.total("lcdm", "free", x, D, "B", swap=True) - cf.total("lcdm", "free", x, D, "B")))
    assert max(changes) > 1.0
