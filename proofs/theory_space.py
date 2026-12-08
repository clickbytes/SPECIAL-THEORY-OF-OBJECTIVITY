"""The space of theories: where objectivity sits among Newton, Einstein and quantum theory (2026-12-08).

Known: the cGh cube (Bronstein; Zelmanov 1967; Okun 1991). Its axes switch on 1/c, G and hbar, and its eight
corners are Newtonian mechanics, special relativity, Newtonian gravity, general relativity, quantum mechanics,
quantum field theory, Newtonian gravity with quantum mechanics, and quantum gravity. Okun (2002) discussed a
hypercube with Boltzmann's k as a fourth axis. Ours: a fourth axis eps for objectivity, the strength with which
the scale ratio v/Lambda_QCD varies (eps = 0: the ratios are constants, as in every corner of the cGh cube).

The question is how the new axis depends on the others. The answer depends on what sources the variation, so
three models are compared. Each is a formula for two observables of two kinds of matter A and B with Higgs
fractions f_A, f_B (S2): the ratio of their tick rates at one place, and the difference of their free-fall
accelerations. With kappa = 1/c, ln m = ln m0 + f eps phi(x), and a = -c^2 grad ln m (S3):

  Model A, an independent field of fixed gradient g:      Delta a = -(f_A - f_B) eps g / kappa^2
  Model A', the same with eps measured per unit c^-2:     eps = eta kappa^2, Delta a = -(f_A - f_B) eta g
  Model B, sourced by matter through gravity:              phi = d U, U = G M kappa^2 / r (Damour and
                                                           Donoghue's form; N2 is stated per unit U)

L1  Special relativity to Newton. d tau/dt = sqrt(1 - v^2 kappa^2) -> 1 as kappa -> 0: absolute time returns.
L2  General relativity to special relativity and to Newton. In a static weak field d tau/dt =
    sqrt(1 - 2 G M kappa^2 / r - v^2 kappa^2): G -> 0 gives L1, kappa -> 0 gives 1, and the two limits commute.
L3  Model A is not a consistent axis: on the face (kappa, eps) the limits do not commute (kappa -> 0 first gives
    an infinite force, eps -> 0 first gives none). Measured per unit c^-2 (Model A') they commute: the axis of
    objectivity must carry the factor c^-2, the same as the potential U in N2.
L4  Model B: every order of the three limits kappa -> 0, G -> 0, eps -> 0 gives the same result for both
    observables. The tick-rate ratio deviates by (f_A - f_B) eps d G M kappa^2 / r, which vanishes as kappa -> 0;
    the free-fall difference (f_A - f_B) eps d G M / r^2 does not. So the Newtonian corner of objectivity has
    absolute time and composition-dependent free fall: clocks agree, falling bodies do not. With G -> 0 both
    vanish: in Model B objectivity does not exist without gravity, and the corners (G = 0, eps != 0) fold onto
    eps = 0.
L5  Carrying time between corners. The tick count is N = m tau / (hbar kappa^2) (P1). As kappa -> 0 or
    hbar -> 0 it diverges while N times the Compton time hbar kappa^2 / m stays tau: time is carried between
    corners as count times Compton time, not as a count. For m = 0 this is 0 times infinity: light carries no time
    (P3). Between two kinds of matter the transfer is exact iff (f_A - f_B) eps d U does not vary (S2, L4).
"""
import itertools

import sympy as sp

kappa, G, eps, hbar, M, r, v, g, d, eta, m, tau = sp.symbols("kappa G epsilon hbar M r v g d eta m tau", positive=True)
fA, fB = sp.symbols("f_A f_B", positive=True)
df = sp.Symbol("Delta_f", positive=True)   # f_A - f_B, taken positive without loss of generality

AXES = {"1/c": kappa, "G": G, "eps": eps}


def _iterated(expr, order):
    for s in order:
        expr = sp.limit(expr, s, 0, "+")
    return sp.simplify(expr)


def _all_orders(expr, symbols):
    return {order: _iterated(expr, order) for order in itertools.permutations(symbols)}


def l1_sr_to_newton():
    rate = sp.sqrt(1 - v ** 2 * kappa ** 2)
    assert sp.limit(rate, kappa, 0) == 1
    assert sp.simplify(sp.series(rate, kappa, 0, 3).removeO() - (1 - v ** 2 * kappa ** 2 / 2)) == 0
    return True


def l2_gr_to_sr_to_newton():
    rate = sp.sqrt(1 - 2 * G * M * kappa ** 2 / r - v ** 2 * kappa ** 2)
    assert sp.simplify(sp.limit(rate, G, 0) - sp.sqrt(1 - v ** 2 * kappa ** 2)) == 0      # to L1
    results = set(_all_orders(rate, (kappa, G)).values())
    assert results == {1}
    first = sp.series(rate, kappa, 0, 3).removeO()
    assert sp.simplify(first - (1 - (G * M / r + v ** 2 / 2) * kappa ** 2)) == 0
    return True


def model_observables(model):
    """(tick-rate ratio of A to B at one place, difference of free-fall accelerations) in each model."""
    if model == "A":
        phi_grad, phi = g, g * r
        e = eps
    elif model == "A'":
        phi_grad, phi = g, g * r
        e = eta * kappa ** 2
    elif model == "B":
        U = G * M * kappa ** 2 / r
        phi, phi_grad = d * U, sp.diff(d * U, r)
        e = eps
    else:
        raise ValueError(model)
    ratio = sp.exp(df * e * phi)
    delta_a = -df * e * phi_grad / kappa ** 2
    return sp.simplify(ratio), sp.simplify(delta_a)


def limits_commute(model, pair):
    """Whether the two orders of the limits pair[0] -> 0, pair[1] -> 0 agree, for both observables."""
    syms = [AXES[p] if not (model == "A'" and p == "eps") else eta for p in pair]
    ok = True
    for obs in model_observables(model):
        a, b = _iterated(obs, syms), _iterated(obs, syms[::-1])
        ok = ok and sp.simplify(a - b) == 0 and a.is_finite is not False
    return ok


def l3_naive_axis_fails_and_c2_repairs_it():
    _, da = model_observables("A")
    assert _iterated(da, (kappa, eps)) in (-sp.oo, sp.oo)           # c -> infinity first: an infinite force
    assert _iterated(da, (eps, kappa)) == 0                         # eps -> 0 first: none
    assert not limits_commute("A", ("1/c", "eps"))
    assert limits_commute("A'", ("1/c", "eps"))
    return True


def l4_sourced_by_gravity():
    ratio, da = model_observables("B")
    for obs in (ratio, da):
        assert len(set(_all_orders(obs, (kappa, G, eps)).values())) == 1
    assert sp.limit(ratio, kappa, 0) == 1                            # Newtonian corner: clocks agree
    assert sp.simplify(da - df * eps * d * G * M / r ** 2) == 0      # ... falling bodies do not
    assert sp.limit(da, kappa, 0) != 0
    assert sp.limit(ratio, G, 0) == 1 and sp.limit(da, G, 0) == 0    # no gravity, no objectivity
    lead = sp.series(ratio, kappa, 0, 3).removeO() - 1
    assert sp.simplify(lead - df * eps * d * G * M * kappa ** 2 / r) == 0
    return True


def l5_time_is_carried_as_count_times_compton_time():
    N = m * tau / (hbar * kappa ** 2)
    compton = hbar * kappa ** 2 / m
    assert sp.limit(N, kappa, 0) == sp.oo and sp.limit(N, hbar, 0) == sp.oo
    assert sp.simplify(N * compton - tau) == 0                       # finite in every corner
    m0 = sp.Symbol("m0", nonnegative=True)
    assert (m0 * tau / (hbar * kappa ** 2)).subs(m0, 0) == 0          # light: no ticks (P3)
    return True


def l6_the_desert_is_an_edge_not_a_corner():
    """L6. The gap in every model above: the corners are points, but a quantum corner is a flow in the
    renormalisation scale mu (change 5). The edge from quantum field theory to quantum gravity is that flow from
    the electroweak scale v to M_Pl = sqrt(hbar c / G): the desert of SEED and DESSERT, whose far end carries the
    foundation O4 (lambda = beta_lambda = 0 at M_Pl). Its length in e-folds, ln(M_Pl / v), diverges as G -> 0 (no
    gravity: the flow has no far end, so O4 has nowhere to stand) and goes to minus infinity as hbar -> 0
    (M_Pl -> 0: no quantum range at all). So O4 exists only where hbar, G and 1/c are all non-zero: on the edge
    into the quantum-gravity corner. With v = 246 GeV and M_Pl = 1.22e19 GeV the desert is 38.4 e-folds long,
    16.7 decades."""
    hb, cc, vv = sp.symbols("hbar_ c v_", positive=True)
    length = sp.log(sp.sqrt(hb * cc / G) / vv)
    assert sp.limit(length, G, 0, "+") == sp.oo
    assert sp.limit(length, hb, 0, "+") == -sp.oo
    import math
    efolds = math.log(1.22e19 / 246.22)
    assert abs(efolds - 38.44) < 0.3 and abs(efolds / math.log(10) - 16.7) < 0.1
    return efolds


def _desert_run(m_t, m_rho, jump):
    import os
    import sys
    here = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, os.path.join(here, "..", "archive", "handover", "seed_lambda"))
    import seed_lambda as SL
    o = SL.decode(SL.Inputs(m_t=m_t, M_S=m_rho, kappa=0.0, vev_jump=jump))
    return float(o["state"][4]), float(o["beta_lambda"])


def _f1_jump(m_t, m_rho):
    """The tree-level jump delta in lambda at m_rho that makes lambda(M_Pl) = 0 (secant; lambda(M_Pl) is nearly
    linear in delta)."""
    a, b = 0.010, 0.013
    fa, fb = _desert_run(m_t, m_rho, a)[0], _desert_run(m_t, m_rho, b)[0]
    for _ in range(4):
        a, fa, b = b, fb, b - fb * (b - a) / (fb - fa)
        fb = _desert_run(m_t, m_rho, b)[0]
    return b, _desert_run(m_t, m_rho, b)[1]


def l7_what_fills_the_edge():
    """L7. What can fill the desert edge, DESSERT's P10 reproduced with SEED's flow (2026-12-08; expected before the
    run: delta 0.011 to 0.012, rising with m_rho; beta_lambda at the F1 point near +7e-5 and independent of m_rho).
    A boson with a vacuum value at m_rho (a SMASH-like threshold, a jump delta in lambda) meets F1 for
    delta = 0.0112 at m_rho = 1e8 GeV to 0.0116 at the instability scale 4e10 GeV (m_t = 172.60 GeV, P7 row A).
    At every such point beta_lambda(M_Pl) = +6.95e-5, against +16.7e-5 in the Standard Model: F2 is missed by the
    same amount whatever the mass, so F2 fixes no mass. Result: on the edge QFT -> quantum gravity, the first half
    of O4 (F1) can be met by a boson anywhere from 1e8 GeV to Lambda_I; the second half (F2) by none of the single
    residents studied (DESSERT P9, P10)."""
    _, beta_sm = _desert_run(172.60, 1e40, 0.0)
    assert abs(beta_sm - 16.7e-5) < 0.1e-5
    low, b_low = _f1_jump(172.60, 1e8)
    high, b_high = _f1_jump(172.60, 4e10)
    assert 0.0112 <= low < high <= 0.0117, (low, high)
    assert abs(b_low - 6.95e-5) < 0.1e-5 and abs(b_high - b_low) < 1e-7
    return low, high, b_low


def l8_model_b_follows_from_the_trace_coupling():
    """L8. Model B derived, and the condition under which it holds (2026-12-08; A1 of the graph plan).
    Expected before computing: forced. Result: half forced. A light scalar phi coupled to the trace of matter,
    L = -(1/2)(d phi)^2 + (phi / M_*) T, with T = -rho for static matter, gives in natural units
        laplacian(phi) = rho / M_*,  phi = -M / (4 pi M_* r)           (Gauss: 4 pi r^2 phi' = M / M_*),
    so the shift of ln m of matter with charge f (the Higgs fraction, S2) is f phi / M_*. With the reduced Planck mass,
    8 pi G = 1 / M_Pl^2, the Newtonian potential is U = G M / r = M / (8 pi M_Pl^2 r), and
        delta ln m = -d f U,   d = 2 M_Pl^2 / M_*^2.
    The shape (phi proportional to 1/r, hence to U; the factor c^-2 that U carries) is forced: this is Model B. The
    amplitude d is not: it is set by the ratio of the coupling scale M_* to the Planck mass. Consequently
    'no gravity, no objectivity' (L4) holds only if M_* is tied to M_Pl (M_* = alpha M_Pl: d = 2 / alpha^2 is fixed
    and delta ln m -> 0 as G -> 0). If M_* is an independent scale, delta ln m does not depend on G: the corners
    without gravity do not fold and the field is a fifth force, with its own strength (the family of Model A')."""
    Mst, MPl, M, r, f, al, Gn = sp.symbols("M_star M_Pl M r f alpha G_N", positive=True)
    phi = -M / (4 * sp.pi * Mst * r)
    assert sp.simplify(sp.diff(r ** 2 * sp.diff(phi, r), r)) == 0                  # harmonic outside the source
    assert sp.simplify(4 * sp.pi * r ** 2 * sp.diff(phi, r) - M / Mst) == 0        # Gauss: the flux is the source
    dlnm = f * phi / Mst
    U = M / (8 * sp.pi * MPl ** 2 * r)
    assert sp.simplify(dlnm / U + 2 * f * MPl ** 2 / Mst ** 2) == 0               # delta ln m = -d f U
    MPl_of_G = 1 / sp.sqrt(8 * sp.pi * Gn)
    tied = sp.simplify(dlnm.subs(Mst, al * MPl_of_G))                             # M_* = alpha M_Pl
    assert sp.limit(tied, Gn, 0, "+") == 0                                        # no gravity, no variation
    assert sp.simplify(sp.simplify(dlnm / U).subs(Mst, al * MPl) + 2 * f / al ** 2) == 0
    free = sp.simplify(dlnm)                                                      # M_* independent of G
    assert not free.has(Gn) and sp.limit(free, Gn, 0, "+") == free                # survives G -> 0
    return True


def l9_free_fall_beats_clocks():
    """L9. Time across the ladder, against measurement (A4 of the graph plan, 2026-12-08). Expected before computing:
    in Model B free fall beats clocks by about three orders. Result: by 4e5, five and a half orders, so the
    expectation was too small. From N5: the bound on d ln(v/Lambda)/dU is 2.5e-12 from MICROSCOPE (Ti-Pt) and 1.0e-6
    from the Yb+/Cs clock comparison. At the Earth's surface (U = 7e-10) the potential-sourced shift of ln(v/Lambda) is
    below 1.7e-21, and a clock pair sees it times (f_A - f_B) < 1: three orders under today's best clocks (1e-18).
    The larger signals of the ladder, for scale: special relativity at the equator v^2/2c^2 = 1.2e-12 and general
    relativity U = 7e-10. Valid for a field sourced by gravity (Model B, L4, L8); a free field (Model A') is not
    bounded this way."""
    import core_numbers as C
    rows = {name: bound for name, _, bound in C.n5_epochs()}
    free_fall = rows["free fall, Ti-Pt (MICROSCOPE)"]
    clocks = rows["clocks, Yb+ vs Cs: coupling to potential"]
    ratio = clocks / free_fall
    assert 3e5 < ratio < 5e5, ratio
    at_earth, _ = C.n3_spatial()
    assert at_earth < 1.8e-21 and at_earth < 1e-18 / 100
    assert abs(C.U_EARTH_SURFACE - 7e-10) < 0.1e-10
    v_equator = 465.1
    c = 299792458.0
    sr = v_equator ** 2 / (2 * c ** 2)
    assert abs(sr - 1.2e-12) < 0.05e-12
    return ratio, at_earth, sr


def l10_no_self_coupling_helps_f2():
    """L10. B3 of the graph plan (2026-12-08): does another self-coupling lambda_s of the singlet with a vacuum value
    let one resident meet F2 as well as F1? Expected before computing: no; the portal moves beta_lambda the wrong way.
    Result (SEED's flow, m_t = 172.60 GeV, M_S = 1e9 GeV, jump kappa^2 / (4 lambda_s)): the portal coupling kappa
    that meets F1 is 0.021, 0.037 and 0.067 for lambda_s = 0.01, 0.03 and 0.1, and beta_lambda(M_Pl) there is
    +7.1e-5, +7.4e-5 and +8.7e-5: always positive, rising with lambda_s (at 0.3 it is +1.9e-4; at 1.0 no F1 point
    below kappa = 1.5). F2 is not met for any lambda_s tried. (DESSERT P9 has +6.96e-5 at lambda_s = 0.1 with the
    jump alone; the difference is the portal's own term in beta_lambda.)"""
    import warnings
    import numpy as np
    SL = _seed_lambda()
    out = {}
    with np.errstate(all="ignore"), warnings.catch_warnings():
        warnings.simplefilter("ignore")
        for lam_s in (0.01, 0.03, 0.1):
            def run(k):
                o = SL.decode(SL.Inputs(m_t=172.60, M_S=1e9, lambda_S=lam_s, kappa=k, vev_jump=k * k / (4 * lam_s)))
                return float(o["state"][4]), float(o["beta_lambda"])
            lo, hi = 0.0, {0.01: 0.04, 0.03: 0.06, 0.1: 0.1}[lam_s]
            assert run(lo)[0] < 0 < run(hi)[0]
            for _ in range(24):
                mid = (lo + hi) / 2
                lo, hi = (mid, hi) if run(mid)[0] < 0 else (lo, mid)
            out[lam_s] = (lo, run(lo)[1])
    betas = [out[x][1] for x in (0.01, 0.03, 0.1)]
    assert all(6.9e-5 < b < 9.0e-5 for b in betas) and betas == sorted(betas)
    assert abs(out[0.1][0] - 0.0666) < 0.002
    return out


def _seed_lambda():
    import os
    import sys
    here = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, os.path.join(here, "..", "archive", "handover", "seed_lambda"))
    import seed_lambda as SL
    return SL


def l11_vev_singlet_plus_seesaw():
    """L11. B2 of the graph plan (2026-12-08): the two residents together, a singlet with a vacuum value (raises
    lambda) and one seesaw neutrino (lowers it, DESSERT P3). Expected before computing: F1 and F2 both met, with two
    free couplings and two conditions (D4), so no prediction, unless the seesaw ties the neutrino's mass to m_nu.
    Result (SEED's flow, m_t = 172.60 GeV, heaviest light neutrino 0.05 eV): F1 and F2 are met together at
    kappa = 0.069, y_N = 0.273 for lambda_s = 0.1, M_S = 1e9 GeV, giving M_N = 4.5e13 GeV; y_N = 0.273 at M_S = 1e4
    GeV (0.274), 0.260 at lambda_s = 0.03. So the pair of conditions fixes y_N = 0.27 +- 0.01, nearly independent of
    M_S, and M_N follows from the seesaw as y_N^2 v^2 / (2 m_nu): 4.5e13 GeV for 0.05 eV, 2.3e14 GeV for 0.01 eV.
    Correction to the expectation: this is a number, but a conditional one (one N, the Standard Model plus a
    singlet, lambda_s of order 0.1, three-loop flow with one-loop thresholds), and its scale M_N depends on the
    unknown neutrino mass. It sits just under DESSERT's budget limit for a single N (7.5e13 GeV, P3), which the
    singlet's positive jump compensates by construction."""
    import warnings
    import numpy as np
    SL = _seed_lambda()

    def solve(M_S, lam_s, start, m_nu=0.05e-9):
        def run(k, y):
            o = SL.decode(SL.Inputs(m_t=172.60, M_S=M_S, lambda_S=lam_s, kappa=k, y_N=y, m_nu=m_nu,
                                    vev_jump=k * k / (4 * lam_s)))
            return o
        F = lambda k, y: np.array([run(k, y)["state"][4], run(k, y)["beta_lambda"]])
        k, y = start
        for _ in range(25):
            f0, e = F(k, y), 1e-5
            J = np.column_stack([(F(k + e, y) - f0) / e, (F(k, y + e) - f0) / e])
            d = np.linalg.solve(J, -f0)
            k, y = k + d[0], y + d[1]
            if max(abs(d)) < 1e-10:
                break
        o = run(k, y)
        assert abs(o["state"][4]) < 1e-8 and abs(o["beta_lambda"]) < 1e-8
        return k, y, o["M_N"]

    with np.errstate(all="ignore"), warnings.catch_warnings():
        warnings.simplefilter("ignore")
        k1, y1, mn1 = solve(1e9, 0.1, (0.0695, 0.27))
        k2, y2, mn2 = solve(1e4, 0.1, (0.061, 0.27))
        k3, y3, mn3 = solve(1e9, 0.03, (0.037, 0.27))
    assert abs(y1 - 0.273) < 0.003 and abs(y2 - y1) < 0.003 and abs(y3 - 0.260) < 0.003
    assert 4.3e13 < mn1 < 4.7e13 and mn1 < 7.5e13
    return y1, mn1


def l12_newtonian_limit_of_objectivity():
    """L12. A2 of the graph plan (2026-12-08): the c -> infinity limit of a point particle whose mass follows the
    potential, m = m0 (1 + s U / c^2) with s = f eps d the species' charge in the sense of L4, U = G M / r, moving in
    the weak field d tau^2 = (1 - 2U/c^2) dt^2 - dx^2 / c^2. Expected before computing: clocks agree and free fall
    differs, as in L4. Result: L = (1/2) m0 v^2 + (1 - s) m0 U + O(1/c^2), so the acceleration is
    a = -(1 - s) G M / r^2: each species falls with its own gravitational coupling (1 - s), and the difference of two
    species is (s_A - s_B) G M / r^2 = Delta_f eps d G M / r^2, the L4 result. The frequencies of the two species differ
    by (s_A - s_B) U / c^2, which vanishes with c. Standard Newton-Cartan theory (one universal connection, the
    equivalence principle) is the case s_A = s_B = 0: the correspondence limit E7. For s != 0 the limit is
    Newton-Cartan with a connection per species, so the equivalence principle is broken at order c^0, not c^-2."""
    c, Um, Mm, ss, x, xd, t = sp.symbols("c U m0 s x xdot t", positive=True)
    Ur = sp.Function("U")(x)
    mass = Mm * (1 + ss * Ur / c ** 2)
    L = -mass * c ** 2 * sp.sqrt(1 - 2 * Ur / c ** 2 - xd ** 2 / c ** 2)
    eps_ = sp.Symbol("e", positive=True)                     # e = 1/c^2 as the expansion parameter
    Le = L.subs(c, 1 / sp.sqrt(eps_))
    series = sp.series(sp.simplify(Le), eps_, 0, 1).removeO()
    expected = -Mm / eps_ + Mm * xd ** 2 / 2 + Mm * (1 - ss) * Ur
    assert sp.simplify(series - expected) == 0, sp.simplify(series - expected)
    # Euler-Lagrange for the Newtonian Lagrangian, with U = GM/x
    Gm, Mc = sp.symbols("G M_c", positive=True)
    q = sp.Function("q")(t)
    LN = Mm * sp.diff(q, t) ** 2 / 2 + Mm * (1 - ss) * Gm * Mc / q
    eom = sp.diff(sp.diff(LN, sp.diff(q, t)), t) - sp.diff(LN, q)
    acc = sp.solve(eom, sp.diff(q, t, 2))[0]
    assert sp.simplify(acc + (1 - ss) * Gm * Mc / q ** 2) == 0
    sA, sB = sp.symbols("s_A s_B", positive=True)
    d_acc = sp.simplify(acc.subs(ss, sA) - acc.subs(ss, sB))
    assert sp.simplify(d_acc - (sA - sB) * Gm * Mc / q ** 2) == 0
    # frequencies: ratio of m c^2 for the two species -> 1 as c -> infinity
    ratio = (1 + sA * Um / c ** 2) / (1 + sB * Um / c ** 2)
    assert sp.limit(ratio, c, sp.oo) == 1
    return True


def l13_atom_interferometer_corner():
    """L13. A3 of the graph plan (2026-12-08): what an atom interferometer says about the quantum Newtonian corner.
    Input read on 2026-12-08 (arXiv:2005.11624 abstract page, via search): Asenbaum et al. 2020, 85Rb against 87Rb,
    eta = (1.6 +- 1.8 stat +- 3.4 syst) e-12. Expected before computing: a bound about 1e3 weaker than MICROSCOPE.
    Result: 8e5 weaker, and about as weak as the clock bound (1.0e-6 per unit U). Reason: two isotopes of one element
    differ in Higgs-made fraction by only 4.6e-6 (MICROSCOPE's titanium against platinum: 2.8e-3), so the same
    eta bounds d ln(v/Lambda)/dU only to 2.0e-6. The corner is worked out (L4, L12) but not competitive; a test there
    would need two elements, not two isotopes. Not read: the full text; the 2-sigma combination here is ours."""
    import core_numbers as C
    dq = abs(C.q_higgs(85, 37) - C.q_higgs(87, 37))
    eta = 1.6e-12 + 2 * (1.8e-12 ** 2 + 3.4e-12 ** 2) ** 0.5
    bound = eta / dq
    micro, _ = C.n2_bound_on_Dq()
    assert abs(dq - 4.6e-6) < 0.1e-6 and abs(bound - 2.0e-6) < 0.1e-6
    assert 7e5 < bound / micro < 9e5
    return bound, bound / micro


def l14_what_f2_says():
    """L14. B1 of the graph plan (2026-12-08): what F2 means in this theory. For V = lambda phi^4 / 4 the classical
    trace of the potential part, 4V - phi V', is zero for every lambda (the quartic is scale invariant). With
    lambda running, the quantum trace is the anomaly term (beta_lambda / 4) phi^4, as in A1 to A3. So F1 (lambda = 0)
    removes the quartic, and F2 (beta_lambda = 0) removes the quartic's contribution to the trace anomaly: at M_Pl
    the Higgs quartic neither exists nor breaks scale. Expected before computing: F2 is motivated by the principle
    but not implied by it. Held: nothing in the trace forces beta_lambda to vanish when lambda does not (
    D3: the Standard Model has beta_lambda = 1.3e-4 at the top mass where lambda = 0), so F2 is an extra postulate."""
    phi, lam, beta = sp.symbols("phi lambda beta_lambda")
    V = lam * phi ** 4 / 4
    assert sp.simplify(4 * V - phi * sp.diff(V, phi)) == 0                       # classically scale invariant
    anomaly = sp.simplify(beta * sp.diff(V, lam))                                # (beta/4) phi^4
    assert sp.simplify(anomaly - beta * phi ** 4 / 4) == 0
    assert anomaly.subs(beta, 0) == 0 and sp.simplify(V.subs(lam, 0)) == 0
    return True


def l15_the_coupling_scale():
    """L15. III3 of the thesis tree (2026-12-08): what the free-fall bound says about the scale M_* of L8. In L8 the
    variation of ln(v/Lambda) per unit potential is d = 2 M_Pl^2 / M_*^2 (source and probe both with unit charge,
    a simplification). MICROSCOPE bounds it at 2.5e-12 (N2). Expected before computing: M_* tied to M_Pl is allowed
    with a coupling of order one. Result: no. d < 2.5e-12 needs M_* > 9e5 M_Pl, so a coupling 'tied to the Planck mass'
    has to be about a million times weaker than gravity's own scale: M_* = alpha M_Pl with alpha > 9e5. Either the
    scale is far above the Planck mass, or the charges f of source and probe are small, which L8 left at one. The
    fold of the corners without gravity (L4) therefore needs that tie, and the tie needs an unexplained alpha."""
    import core_numbers as C
    d_max, _ = C.n2_bound_on_Dq()
    alpha_min = (2.0 / d_max) ** 0.5
    assert 8.5e5 < alpha_min < 9.5e5, alpha_min
    return alpha_min


def l16_flrw_with_varying_ratio():
    """L16. II3 of the thesis tree (2026-12-08), the cosmological case. Dust of mass m(phi) = m0 (1 + f phi) with a light
    field phi(t): rho_m = m n, n a^3 = const; field rho_phi = phi'^2/2 + V. Expected before computing: the system is
    consistent (total energy conserved) and reduces to Friedmann's dust model when phi' = 0 (E7). Result: the
    continuity equations are consistent exactly when the field's equation carries the matter source
    (phi'' + 3 H phi' + V' = -f n m0), and then total rho obeys rho' = -3H(rho + p) with p = phi'^2/2 - V:
    the Bianchi identity holds. With phi' = 0 (and V' = -f n m0 balanced, or f = 0) the equations are Friedmann's.
    So an exact FLRW solution with a varying ratio exists wherever the field equation is solved, and the
    ratio's drift enters only through phi'."""
    t, a, m0, f, n0 = sp.symbols("t a m0 f n0", positive=True)
    phi = sp.Function("phi")(t)
    V = sp.Function("V")
    a_t = sp.Function("a")(t)
    H = sp.diff(a_t, t) / a_t
    n = n0 / a_t ** 3
    m = m0 * (1 + f * phi)
    rho_m = m * n
    rho_phi = sp.diff(phi, t) ** 2 / 2 + V(phi)
    p_phi = sp.diff(phi, t) ** 2 / 2 - V(phi)
    kg = sp.diff(phi, t, 2) + 3 * H * sp.diff(phi, t) + sp.diff(V(phi), phi) + f * n * m0       # field equation with the source
    total = rho_m + rho_phi
    cont = sp.diff(total, t) + 3 * H * (total + p_phi)                                           # dust has p = 0
    # cont equals phi' * kg: it vanishes exactly when the field equation holds
    assert sp.simplify(sp.expand(cont - sp.diff(phi, t) * kg)) == 0
    # phi' = 0: constant ratio, dust conserves its own energy, Friedmann's model
    assert sp.simplify((sp.diff(rho_m, t) + 3 * H * rho_m).subs(f, 0)) == 0
    return True


# The corners of the hypercube (1/c, G, hbar, eps), each with its standing. Used by tools/figures.py and the tests.
# "folds" marks corners that coincide with their eps = 0 neighbour in Model B (no gravity, no variation).
CORNERS = {
    (0, 0, 0, 0): ("Newtonian mechanics", "known"),
    (1, 0, 0, 0): ("special relativity", "known"),
    (0, 1, 0, 0): ("Newtonian gravity", "known"),
    (1, 1, 0, 0): ("general relativity", "known"),
    (0, 0, 1, 0): ("quantum mechanics", "known"),
    (1, 0, 1, 0): ("quantum field theory", "known"),
    (0, 1, 1, 0): ("Newtonian gravity + QM", "known"),
    (1, 1, 1, 0): ("quantum gravity", "unknown"),
    (0, 0, 0, 1): ("Newton, varying ratios", "folds"),
    (1, 0, 0, 1): ("SR, varying ratios", "folds"),
    (0, 1, 0, 1): ("Newtonian objectivity (L4)", "here"),
    (1, 1, 0, 1): ("objectivity", "here"),
    (0, 0, 1, 1): ("QM, varying ratios", "folds"),
    (1, 0, 1, 1): ("QFT, varying ratios", "folds"),
    (0, 1, 1, 1): ("quantum Newtonian objectivity", "open"),
    (1, 1, 1, 1): ("quantum objectivity", "unknown"),
}


def corners_are_consistent():
    """Model B folds exactly the corners without gravity; the known corners are the eps = 0 cube."""
    for (k, gr, h, e), (_, status) in CORNERS.items():
        assert (status == "folds") == (e == 1 and gr == 0)
        assert (status == "known") == (e == 0 and (k, gr, h) != (1, 1, 1))
    return True


ALL = [l1_sr_to_newton, l2_gr_to_sr_to_newton, l3_naive_axis_fails_and_c2_repairs_it, l4_sourced_by_gravity,
       l5_time_is_carried_as_count_times_compton_time, l6_the_desert_is_an_edge_not_a_corner, l7_what_fills_the_edge, l8_model_b_follows_from_the_trace_coupling,
       l9_free_fall_beats_clocks, l10_no_self_coupling_helps_f2,
       l11_vev_singlet_plus_seesaw, l12_newtonian_limit_of_objectivity,
       l13_atom_interferometer_corner,
       l14_what_f2_says,
       l15_the_coupling_scale,
       l16_flrw_with_varying_ratio,
       corners_are_consistent]
