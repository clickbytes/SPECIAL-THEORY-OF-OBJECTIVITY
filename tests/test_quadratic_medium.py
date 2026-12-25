"""Proposition QM (proofs/quadratic_medium.py): the numbers of the two 2026-12-25 notes of row N12.
Run: python -m pytest -q tests/test_quadratic_medium.py"""
import os
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, os.path.join(ROOT, "proofs"))
import quadratic_medium as qm  # noqa: E402


@pytest.fixture(scope="module")
def r():
    return qm.report()


@pytest.fixture(scope="module")
def row():
    return next(l for l in (ROOT / "docs" / "theory.md").read_text(encoding="utf-8").split("\n")
                if l.startswith("| N12 |"))


def per_cent(values):
    """(smallest, largest) lowering in per cent, rounded as printed."""
    return round(100 * min(values)), round(100 * max(values))


def test_first_note_baryon_weight_and_coupling(r, row):
    assert "about 0.048 from the u and d quarks and about 0.09 to 0.11 with the strange quark" in row
    assert round(r["f"], 3) == 0.048
    assert tuple(round(f, 2) for f in r["f_strange"]) == (0.09, 0.11)
    assert "for c = 2/7" in row and r["c_portal"] == pytest.approx(2 / 7, abs=1e-15)


def test_first_note_lowering_without_the_strange_quark(r, row):
    assert "by 2 % or less" in row and "by 7 to 12 %" in row and "27 to 42 %" in row
    assert 0 < min(r["c0_025"]) and 100 * max(r["c0_025"]) <= 2
    assert per_cent(r["portal_025"]) == (7, 12)
    assert per_cent(r["portal_1"]) == (27, 42)


def test_first_note_lowering_with_the_strange_quark(r, row):
    """The lower ends are those of f = 0.093."""
    assert "about 4 % or less with the strange quark" in row and "(8 to 14 %)" in row and "(30 to 47 %)" in row
    low, high = r["strange_c0_025"]
    assert round(100 * max(low + high)) == 4
    assert per_cent(r["strange_portal_025"][0])[0] == 8
    assert per_cent(r["strange_portal_1"][0])[0] == 30


def test_corrected_upper_ends_with_the_strange_quark(r, row):
    """The first note printed 14 % and 47 %; the dated reference after it corrects them."""
    assert "read 15 % for 14 % and 48 % for 47 %" in row
    assert round(100 * max(max(v) for v in r["strange_portal_025"])) == 15
    assert round(100 * max(max(v) for v in r["strange_portal_1"])) == 48


def test_first_note_edge_and_dark_matter(r, row):
    assert "the lower mass edge moves down" in row and "several times larger" in row
    assert r["edge_portal_1"] < r["edge_portal_025"] < r["edge_free"]
    assert r["edge_c0_025"] < r["edge_free"]
    assert r["edge_free"] == pytest.approx(qm.M_LOW, rel=0.03)          # two methods, one free-field edge
    assert all(d > 3 * p for d, p in zip(r["dark_025"], r["portal_025"]))


def test_second_note(r, row):
    for printed in ("1.1 to 1.3 times", "1.2σ becomes about 1.4 to 1.7σ", "about 0.73 of the frozen value",
                    "about 2.0 to 2.4σ"):
        assert printed in row
    assert tuple(round(x, 1) for x in r["bbn_ratio"]) == (1.1, 1.3)
    assert round(r["sigma_frozen"], 1) == 1.2
    assert tuple(round(x, 1) for x in r["sigma_low"]) == (1.4, 1.7)
    assert round(r["u_rec"][1], 2) == 0.73
    assert tuple(round(x, 1) for x in r["sigma_high"]) == (2.0, 2.4)


def test_electrons_carry_one_plus_c():
    c = qm.portal_charge()
    assert qm.annihilation_ratio(c, 0.25, (1.0, 0.07)) == pytest.approx(
        qm.annihilation_ratio(0.0, 0.25 * (1 + c), (1.0, 0.07)), rel=1e-12)


def test_negative_control_no_coupling_or_the_wrong_sign():
    """Without the coupling nothing moves; with C < 0 both effects reverse, so the signs are not built in."""
    assert all(qm.envelope_lowering(m, 0.0) == 0.0 for m in qm.MASSES)
    assert qm.annihilation_ratio(0.0, 0.0, (1.0, 0.07)) == pytest.approx([1.0, 1.0], abs=1e-12)
    wrong = qm.matter_coupling(qm.portal_charge(), -0.25)
    assert all(qm.envelope_lowering(m, wrong) < 0 for m in qm.MASSES)
    assert min(qm.annihilation_ratio(0.0, -0.25, (1.0, 0.07))) < 1


def test_third_note_local_tests(row):
    local = qm.local_tests()
    zero, portal = local[0.0], local[qm.portal_charge()]
    ends = lambda v, k=1, d=0: tuple(round(k * x, d) for x in (min(v), max(v)))
    assert "C of about 0.9 to 1.2 for c = 0 and 0.7 to 0.9 for c = 2/7" in row
    assert ends(zero["C"], d=1) == (0.9, 1.2) and ends(portal["C"], d=1) == (0.7, 0.9)
    assert "for 11 to 77 % of the unknown phases (c = 0) or 7 to 38 % (c = 2/7)" in row
    assert ends([p for p, _ in zero["passing"]], 100) == (11, 77)
    assert ends([p for p, _ in portal["passing"]], 100) == (7, 38)
    assert all(worst < 1 for v in (zero, portal) for _, worst in v["passing"])      # the clocks remove nothing more
    assert "below 0.16 to 0.93 % (c = 0) or 0.08 to 0.49 % (c = 2/7)" in row
    assert ends(zero["safe"], 100, 2) == (0.16, 0.93) and ends(portal["safe"], 100, 2) == (0.08, 0.49)
    assert qm.least_coupling(qm.M_LOW, 0.0, share_max=0.0171) > 0.25                # 2 % of cold dark matter
    assert qm.least_coupling(qm.M_LOW, qm.portal_charge(), share_max=0.0171) > 0.25


def test_third_note_nucleosynthesis(row):
    shifts = [100 * qm.least_bbn_shift(qm.least_coupling(m, 0.0)) for m in qm.MASSES]
    assert "is then at least 1.6 to 1.9 % at that least C" in row
    assert (round(min(shifts), 1), round(max(shifts), 1)) == (1.6, 1.9)


def test_local_tests_controls():
    """A tiny shift passes for every phase; a much larger coupling passes for fewer (c = 0)."""
    assert qm.passing_phases(qm.M_LOW, 1.0, 0.0, 1e-5)[0] == 1.0
    assert qm.passing_phases(qm.M_LOW, 3.0, 0.0)[0] < qm.passing_phases(qm.M_LOW, 1.0, 0.0)[0]
