"""Every proposition of proofs/ as a test. Run: python -m pytest -q"""
import math
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "proofs"))
import absolute  # noqa: E402
import anomaly  # noqa: E402
import bridges  # noqa: E402
import closure  # noqa: E402
import desert  # noqa: E402
import discharge  # noqa: E402
import duration  # noqa: E402
import scale  # noqa: E402
import selfconsistency  # noqa: E402
import synthesis  # noqa: E402
import correspondence  # noqa: E402
import theory_space  # noqa: E402
import trace  # noqa: E402


@pytest.mark.parametrize("prop", scale.ALL + trace.ALL + bridges.ALL + anomaly.ALL + duration.ALL + absolute.ALL + closure.ALL + synthesis.ALL + selfconsistency.ALL + correspondence.ALL + theory_space.ALL + discharge.ALL, ids=lambda f: f.__name__)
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


import core_numbers as cn  # noqa: E402


def test_dd_table1_gate():
    assert cn.n1_gate_table1() < 0.02
    assert cn.n1_mapping()


def test_microscope_bound():
    D, dq = cn.n2_bound_on_Dq()
    assert 2.0e-12 < D < 3.0e-12 and 2.5e-3 < dq < 3.2e-3
    earth, sun = cn.n3_spatial()
    assert earth < 2e-21 and sun < 3e-20


def test_epochs_order():
    b = {name: val for name, _, val in cn.n5_epochs()}
    quasar = b["quasar H2 absorption, z = 2.0-4.2 (3 sigma)"]
    cmb = b["CMB + BAO, recombination z ~ 1100 (m_e alone varied)"]
    assert cmb / quasar > 3000          # a recombination-era shift must switch off by z ~ 4


def _theory_row(start):
    text = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs", "theory.md"), encoding="utf-8").read()
    rows = [line.strip() for line in text.split("\n") if line.strip().startswith(start)]
    assert len(rows) == 1, (start, rows)
    return rows[0]


def _printed(x):
    """A number as docs/theory.md prints it, with two significant digits at most: 4.2 × 10⁻⁷."""
    mantissa, exponent = ("%.1e" % x).split("e")
    powers = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
    return "%s × 10%s" % (mantissa.removesuffix(".0"), str(int(exponent)).translate(powers))


def test_methanol_row():
    u = cn.methanol_bound()
    assert abs(u - 4.2e-7) < 0.01e-7
    assert "| %s |" % _printed(u) in _theory_row("| methanol, z = 0.89")
    assert "methanol (z = 0.89) < %s" % _printed(u) in _theory_row("| N5 |")


def test_oklo_row():
    u, n5 = cn.oklo_bound(), _theory_row("| N5 |")
    assert "| %s |" % _printed(u) in _theory_row("| Oklo")
    assert "< %s, the second for the u and d quarks only" % _printed(u) in n5
    assert "about %s)" % _printed(cn.oklo_second_solution()) in n5
    assert "less than %s per year" % _printed(cn.oklo_mean_rate()) in n5
    assert "%.0f times below the clock bound" % (cn.drift_bound() / cn.oklo_mean_rate()) in n5
    single = cn.oklo_single_analyses()
    assert min(single) <= u <= max(single) and 1.9e-9 < min(single) and max(single) < 7.5e-9


def test_tuning_price():
    g, c = cn.n4_tuning(0.02, 1.0)
    assert g < 2e-10 and c < 1e-7


def _one_digit(x):
    """_printed with one significant digit, as the dated notes give their limits: 5 × 10⁻⁵."""
    return _printed(float("%.0e" % x))


def test_solar_source_notes():
    s = cn.n4_solar_source()
    n4, n10 = _theory_row("| N4 |"), _theory_row("| N10 |")
    assert abs(s["charges"]["Earth"] - 0.081) < 5e-4 and "Q_E ≈ %.3f" % s["charges"]["Earth"] in n4
    assert "about −%.2f (d_h − d_g)" % -s["dq_sun_earth"] in n4
    ratios = [t["ratio"] for t in s["tests"].values()]
    assert "by %.0f to %.0f × 10⁵ in η" % (min(ratios) / 1e5, max(ratios) / 1e5) in n4
    assert "below about %s per reduced Planck mass (%.1f × 10⁻⁵ from the strongest single limit, %.1f × 10⁻⁵ from" % (
        _one_digit(s["beta_hard"]), s["beta_hard"] * 1e5, s["beta_joint"] * 1e5) in n4
    floor = cn.n10_min_coupling()
    assert "d > %.3f per reduced Planck mass is about %.0f times the free-fall limit (about %s)" % (
        floor, round(floor / s["beta_hard"], -2), _one_digit(s["beta_hard"])) in n10
    assert "up to about %s;" % _one_digit(s["decaying_shift_max"]) in n10


@pytest.mark.parametrize("factor", (1 / 3, 3.0))
def test_solar_exclusion_with_the_sun_earth_difference_rescaled(factor):
    """Rescales one number, Q_Sun - Q_Earth; it does not vary compositions or binding (EUREKA R481 does)."""
    s = cn.n4_solar_source(sun_factor=factor)
    assert all(t["ratio"] > 1e4 for t in s["tests"].values())
    assert s["beta_hard"] < 0.02 / 100 and s["beta_joint"] < 0.02 / 100


def test_closure_order_of_magnitude():
    t0, I, r = closure.c4_order_of_magnitude()
    assert abs(t0 - 0.951) < 0.002          # the age of flat Lambda-CDM in units of 1/H0
    assert 0.3 < r < 0.5                     # |Lambda_res| / Lambda_obs, history so far


def test_selfconsistent_history_is_closed():
    assert selfconsistency.h2_cycloid() < 1e-6                     # closed, Lambda -> 0: x -> 0
    assert abs(selfconsistency.x_of_u(1e3) - 2) < 0.01              # curvature negligible: flat value 2
    u = selfconsistency.h3_selfconsistent_u()
    assert abs(u - 0.938) < 0.002


def test_gate_avelino_2014():
    r = [selfconsistency.avelino_ratio(w) for w in (-0.3, -0.1, 0.0, 0.2, 0.5, 0.9)]
    assert all(x > y for x, y in zip(r, r[1:]))                   # monotonic, as his Fig. 5
    assert 2.5 < r[0] < 3.0 and -0.667 < r[-1] < -0.6               # towards his limits 3 and -2/3
    assert abs(selfconsistency.avelino_ratio(0.0) - 0.938) < 0.002   # = H3
    assert selfconsistency.avelino_ratio(1 / 3) == 0.0


def test_radiation_barely_moves_closure():
    # r = a_eq / a_max <= 1/3400 for a turnaround not before today (a_eq from Planck 2018, z_eq ~ 3400)
    base = selfconsistency.u_star_with_radiation(0.0)
    real = selfconsistency.u_star_with_radiation(1 / 3400)
    assert abs(base - 0.938) < 0.002 and abs(real - base) / base < 1e-3
    assert selfconsistency.u_star_with_radiation(1.0) < 0.3      # radiation-dominated turnaround: much less closure


def test_flat_and_open_never_close():
    for w in (-0.5, -0.2, 0.0, 0.2):                                 # H5, numerically
        assert abs(selfconsistency.x_flat_numeric(w) - 2 * (1 - w) / (1 - 3 * w)) < 1e-3
    xs = [selfconsistency.x_open_dust(u) for u in (1.01, 2, 10, 1e3)] # H6: open dust, x > 2 > 1
    assert all(x > 2 for x in xs) and all(a > b for a, b in zip(xs, xs[1:]))


def test_positive_lambda_needs_stiff_matter():
    s = [selfconsistency.stiff_share_for_zero_lambda(w) for w in (0.4, 0.5, 0.7, 0.9)]
    assert all(x > y for x, y in zip(s, s[1:]))                    # stiffer: less of it needed
    assert abs(s[1] - 0.893) < 0.005                                # w = 1/2: 89 % of the dust at turnaround


def test_curvature_bounds_residual_lambda():
    r, ok = selfconsistency.h8_bound(2.0)
    assert abs(ok + 0.0031) < 1e-9 and abs(r - 0.0042) < 0.0002


def test_rolling_scalar_diverges_at_crunch():
    rows = selfconsistency.h9_numeric()
    assert rows[-1][1] > 0.9999                                    # kinetic domination, w -> 1
    steps = [b[2] - a[2] for a, b in zip(rows, rows[1:])]
    assert all(abs(s - steps[-1]) / steps[-1] < 0.02 for s in steps[1:])   # equal steps per decade of a: J ∝ ln(1/a)


def test_scalar_selfconsistent_with_cutoff():
    low = selfconsistency.h10_root(1e10, -2.5, -1.0)               # small cutoff: residual still negative
    high = selfconsistency.h10_root(1e120, 0.85, 0.92)             # cutoff like ours: positive residual
    assert -1.8 < low < -1.6 and 0.87 < high < 0.90
    assert abs(selfconsistency.h10_root(1e120, 0.85, 0.92, phidot0=0.0) - high) < 0.01   # weak dependence on phidot0


def test_every_readme_proposition_has_a_proof():
    """Review check (docs/review.md, round 2): every Id in the theory's table of propositions occurs in proofs/."""
    import glob
    import re
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    readme = open(os.path.join(root, "docs", "theory.md"), encoding="utf-8").read()
    ids = [i for i in re.findall(r"^\| ([A-Z][0-9]+[a-z]?) \|", readme, flags=re.M) if not i.startswith("O")]
    src = "".join(open(f, encoding="utf-8").read() for f in glob.glob(os.path.join(root, "proofs", "*.py")))
    missing = [i for i in ids if not re.search(r"\b(%s\b|%s_)" % (i, i.lower()), src)]  # in the text, or e1c_...
    assert not missing, missing


def test_cutoff_dependence_is_bounded():
    edge = selfconsistency.h11_collapse_edge()
    r120 = selfconsistency.h11_root_ln(120, 0.95)
    r240 = selfconsistency.h11_root_ln(240, 0.95)
    assert 0.98 < edge < 0.99 and r120 < r240 < edge             # rises with the cutoff, stays below the edge


def test_quartic_potential_same_pattern():
    low = selfconsistency.h10_quartic_root(10, -2.0, -1.5)
    high = selfconsistency.h10_quartic_root(120, 0.96, 0.98)
    assert -1.95 < low < -1.6 and 0.96 < high < 0.98


def test_h10_kination_tail_holds_beyond_the_numerical_end():
    import math
    def mean_quarter(rho_num, rho_cut=1e16, L=0.5):
        old = selfconsistency._H10_RHO_NUM
        selfconsistency._H10_RHO_NUM = rho_num
        try:
            f = selfconsistency._h10_half(L, 1, 0.3, 0.05)
            b = selfconsistency._h10_half(L, -1, 0.3, 0.05)
        finally:
            selfconsistency._H10_RHO_NUM = old
        dN = (math.log(rho_cut) - math.log(rho_num)) / 6
        return (f[1] + b[1] + (f[2] + b[2]) * dN) / (f[0] + b[0]) / 4
    predicted, direct = mean_quarter(1e10), mean_quarter(1e16)
    assert abs(predicted - direct) < 1e-4 * abs(direct)       # the analytic tail from 1e10 matches integration to 1e16


def test_cutoff_bound_holds_for_the_quartic_potential():
    phi0 = (4 * 0.045) ** 0.25
    def recollapses(L):
        return all(selfconsistency._h10_half(L, d, phi0, 0.05, quartic=1.0) is not None for d in (1, -1))
    assert recollapses(0.985) and not recollapses(0.99)               # edge between 0.985 and 0.99 (0.9863)
    assert selfconsistency.h10_quartic_root(120, 0.96, 0.98) < 0.985  # H11: the root stays below the edge


def test_release_document_assembles_with_resolved_links():
    import re
    import sys
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
    import build_document
    doc = build_document.build(sha="0" * 40, tests="1", date="2026-01-01")
    for _, anchor in build_document.CHAPTERS:
        assert "{#%s}" % anchor in doc                                   # every chapter is in, once
        assert doc.count("{#%s}" % anchor) == 1
    for target in re.findall(r"\]\(([^)\s]+)\)", doc):
        assert target.startswith(("#", "https://", "http://", "mailto:")), target   # no relative links left
    internal = set(re.findall(r"\]\(#([^)]+)\)", doc))
    assert internal <= {a for _, a in build_document.CHAPTERS} | set(re.findall(r"\{#([^}]+)\}", doc)), internal


def test_nuclear_clock_passes_n5():
    eps = cn.n6_ratio_precision()
    n5 = [r for r in cn.n5_epochs() if "drift" in r[0]][0][2]
    assert 1.0e-12 < eps < 1.1e-12                                       # Zhang et al. 2024
    assert 2.3 < cn.n6_drift_bound(eps, 1.0) / n5 < 2.5        # a repeat ~2.4 years later reaches N5
    floor = cn.n6_alpha_floor()
    assert 45 < n5 / floor < 49                                          # alpha-limited: ~47 times below N5
    assert cn.n6_drift_bound(1e-15, 1.0) < floor / 9           # at 1e-15 the clock is no longer the limit


def test_free_field_cannot_carry_a_recombination_shift():
    n5 = [r for r in cn.n5_epochs() if "drift" in r[0]][0][2]
    h_rec = cn.n7_h_rec()
    assert 1.5e-6 < h_rec < 1.7e-6                                       # per year
    assert 2.2e-6 < cn.n7_max_shift(n5, h_rec) < 2.4e-6                  # the worst case of regime (a)
    assert cn.n7_max_shift(n5, 0.1) < 1e-10


def test_a_stopping_field_needs_more_than_hubble_friction():
    import math
    n5 = [r for r in cn.n5_epochs() if "drift" in r[0]][0][2]
    assert cn.n8_attractor_roots()
    assert 1.25 < cn.n8_required_decay_index(1e-2, n5) < 1.32           # p needed for a 1e-2 shift
    attractor = cn.n8_max_shift(n5, 0.75, math.sqrt(15) / 4 * cn.H0_PER_YEAR)
    assert 2.9e-4 < attractor < 3.1e-4                                   # Damour-Nordtvedt, beta = 1


def test_a_decaying_field_has_a_lifetime_window():
    shortest, longest = cn.n9_lifetime_window()
    assert 3.5e5 < shortest < 3.9e5 and 7.5e8 < longest < 8.5e8           # years, for Delta = 1e-2 at m = H_rec
    quasar = cn.QUASAR_MU / (1 - cn.P_HIGGS_FRACTION)
    assert max(cn.n9_amplitude_at(2.0), cn.n9_amplitude_at(4.2)) < quasar   # the quasar epoch is passed


def test_decay_products_set_a_minimum_coupling():
    d = cn.n10_min_coupling()
    assert 0.025 < d < 0.027
    _, cancellation = cn.n4_tuning(1e-2, 1e-2 / d)
    assert 1.7e-8 < cancellation < 2.2e-8                              # the universal coupling must cancel to ~2e-8


def test_gravitational_decay_is_far_too_slow():
    assert cn.n11_shortfall_decades(cn.n7_h_rec()) > 100
    assert cn.n11_shortfall_decades(0.1) > 90


def test_exponential_potential_same_pattern():
    low = selfconsistency.h10_exponential_root(10, -2.6, -2.0)
    high = selfconsistency.h10_exponential_root(120, 0.0, 0.5)
    edge = selfconsistency.h10_exponential_edge()
    assert -2.55 < low < -2.4 and 0.1 < high < 0.16 and high < edge < 0.96   # H10's sign change and H11's bound


def test_h10_pattern_holds_for_a_second_initial_state():
    low = selfconsistency.h10_root(1e10, -1.0, 0.0, phi0=0.6)               # V at the turnaround four times larger
    high = selfconsistency.h10_root(1e120, 0.8, 0.9, phi0=0.6)
    assert -0.55 < low < -0.45 and 0.88 < high < 0.9


def _sci(x, digits=1):
    """Format x as the prose does: '1.0 × 10⁻¹⁶' (digits after the point), or '2 × 10⁻⁶' with digits=0."""
    sup = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")
    e = int(math.floor(math.log10(abs(x))))
    m = x / 10 ** e
    if round(m, digits) >= 10:
        m, e = m / 10, e + 1
    mant = ("%." + str(digits) + "f") % m if digits else "%d" % round(m)
    return "%s × 10%s" % (mant, str(e).translate(sup))


def test_prose_numbers_match_the_proofs():
    """Numbers quoted in docs/summary.md and the theory's falsifier table are recomputed here, so prose and
    proofs cannot drift apart silently."""
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    summary = open(os.path.join(root, "docs", "summary.md"), encoding="utf-8").read()
    readme = open(os.path.join(root, "docs", "theory.md"), encoding="utf-8").read()
    drift = [r for r in cn.n5_epochs() if "drift" in r[0]][0][2]
    shortest, longest = cn.n9_lifetime_window()
    floor = cn.n6_alpha_floor()
    expected = {
        _sci(drift, 2) + " per year": (summary, readme),                                 # N5
        "about 2 to %s since recombination" % _sci(drift / (cn.H0_PER_YEAR * math.sqrt(cn.OMEGA_M)), 0): (summary,),   # N7
        "between about %.2f Myr and %.1f Gyr" % (shortest / 1e6, longest / 1e9): (summary,),          # N9
        "d > %.3f" % cn.n10_min_coupling(): (summary,),                                 # N10
        "about %s (N9, N10)" % _sci(cn.n4_tuning(1e-2, 1e-2 / cn.n10_min_coupling())[1], 0): (summary,),
        "%s per year" % _sci(floor): (readme,),                                         # N6, the alpha floor
        "%.2f %%" % (100 * selfconsistency.h8_bound(2.0)[0]): (summary,),               # H8
    }
    corresp = open(os.path.join(root, "docs", "correspondence.md"), encoding="utf-8").read()
    m_sun, m_pl = 1.989e30, math.sqrt(1.054571817e-34 * 2.99792458e8 / 6.6743e-11)   # kg
    expected["about %s for a solar mass" % _sci(3840 * math.pi * (m_sun / m_pl) ** 4, 0)] = (corresp,)  # E5
    expected["above about 2 to %s (N7)" % _sci(drift / (cn.H0_PER_YEAR * math.sqrt(cn.OMEGA_M)), 0)] = (corresp,)
    for text, docs in expected.items():
        for doc in docs:
            assert text in doc, text


def test_bang_end_is_kinetic_whatever_the_potential_share():
    for phi0 in (0.3, 1.5, 2.3):                                       # up to 88 % potential at the turnaround
        assert selfconsistency.h13_kinetic_fraction_at_bang(phi0) > 0.9995


def test_every_relative_link_resolves():
    """Every relative link in README.md and docs/ points to a file or folder that exists, as GitHub resolves it;
    an anchor into another chapter must name one of its headings or explicit anchors."""
    import glob
    import re
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
    import build_document
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    files = ["README.md"] + sorted(os.path.relpath(f, root).replace(os.sep, "/") for f in glob.glob(os.path.join(root, "docs", "*.md")))
    broken = []
    for name in files:
        text = open(os.path.join(root, name), encoding="utf-8").read()
        for target in re.findall(r"\]\(([^)\s]+)\)", text):
            if re.match(r"^[a-z]+:", target) or target.startswith("#"):
                continue
            path = build_document.resolve(name, target.partition("#")[0])
            if not os.path.exists(os.path.join(root, path)):
                broken.append((name, target))
    assert not broken, broken


def test_every_figure_exists_in_both_formats():
    """Each figure a chapter shows exists as SVG (web) and PDF (LaTeX); run tools/figures.py to redraw them."""
    import re
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
    import build_document
    doc = build_document.build(sha="0" * 40, tests="1", date="2026-01-01", images="pdf")
    figures = re.findall(r"!\[[^\]]*\]\(([^)]+)\)", doc)
    assert len(figures) >= 4, figures
    for path in figures:
        assert os.path.exists(path), path
        assert os.path.exists(path[:-4] + ".svg"), path


def test_progress_file_is_well_formed():
    import json
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    data = json.load(open(os.path.join(root, "docs", "progress.json"), encoding="utf-8"))
    allowed = {"done", "partial", "now", "text", "owner", "ext"}
    names = [leaf for leaves in data["branches"].values() for leaf in leaves]
    assert len(names) == len(set(names)) and len(names) >= 20
    proven = {f.__name__ for m in (absolute, anomaly, bridges, closure, correspondence, duration, scale, selfconsistency,
                                   synthesis, theory_space, trace) for f in m.ALL}
    for leaves in data["branches"].values():
        for leaf in leaves.values():
            if isinstance(leaf, dict):
                assert leaf["status"] == "auto" and leaf["proof"] in proven, leaf
            else:
                assert leaf in allowed, leaf
    readme = open(os.path.join(root, "README.md"), encoding="utf-8").read()
    assert "thesis-progress.svg" in readme


sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "analysis"))
import discharge_bao_fit as bao  # noqa: E402


def test_bao_fit_reproduces_the_published_lcdm_point():
    """Stage 3 validation (D2): the transcribed DR2 table gives the published flat LCDM fit, Omega_m = 0.2975 +- 0.0086,
    h r_d = 101.54 +- 0.73 Mpc (arXiv:2503.14738 eq. 17), and its D_V column agrees with (z D_M^2 D_H)^(1/3)."""
    assert bao.consistency() < 1e-3
    r = bao.best("lcdm", [[0.3, 101.5]])
    assert abs(r.x[0] - 0.2975) < 0.005 and abs(r.x[1] - 101.54) < 0.2
