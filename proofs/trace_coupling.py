"""Proposition TC: how far v/Lambda_QCD follows the Newtonian potential for a trace coupling and for a
Higgs-only coupling of a light scalar (SIRA node S166; the question of L15 raised by SIRA S128).

Ground: Damour and Donoghue 2010 (DD), arXiv:1007.2792 v2, PDF read on 2026-12-16 (SHA256 4159cd5c...a46e28,
the same file as SIRA S128): sections 1, 2 (eqs. 2 to 8, 11, 12), 3 (eqs. 15 to 32), 7.1 to 7.3 (eqs. 71 to
77, 85, 86) and 8.4 (eqs. 111, 112). Equations used as printed: 2, 3, 5, 6, 7, 8, 12, 26, 27, 30, 72, 77,
86, 111, 112.

Normalisation (DD's, stated once and used throughout). c = hbar = 1. kappa = sqrt(4 pi G) (DD eq. 3; NOT the
reduced Planck mass: with M_Pl^2 = 1/(8 pi G), kappa M_Pl = 1/sqrt(2)). The dimensionless field is
varphi = kappa phi with phi canonical (eqs. 4, 5); its action is -(1/16 pi G)(R - 2 (d varphi)^2) (eq. 6).
A body's charge is alpha_A = d ln m_A / d varphi (eq. 7). The couplings d_a are defined by
k_a(varphi) = (1 + d_a varphi) k_a, in particular Lambda_3 -> (1 + d_g varphi), m_i -> (1 + d_mi varphi)
(eq. 26), so d ln(m_i / Lambda_3) / d varphi = d_mi - d_g (eq. 27). With the theory's mapping N1
(d_e = 0, d_me = d_mhat = d_dm = d_h, Yukawas fixed so every fermion mass follows v):
    d ln(v / Lambda) / d varphi = d_h - d_g =: d_q,          alpha_A = d_g + d_q Q_A,
Q_A the Higgs-made fraction (Q_mhat + Q_dm + Q_me of DD eqs. 73 to 75; core_numbers.q_higgs). U = G M/(r c^2) > 0.

TC1 The field of a static body, from the action (eq. 6) and point masses m_A(varphi):
        laplacian(varphi) = 4 pi G alpha_E M delta^3,   varphi = -alpha_E G M / r = -alpha_E U      (DD eq. 111)
    and a probe B then has the potential energy -G M m_B (1 + alpha_E alpha_B) / r (DD eq. 2) and the Eotvos
    parameter (alpha_A - alpha_B) alpha_E (eq. 8). The scalar exchange adds alpha_A alpha_B, coefficient ONE:
    the "2 alpha_A alpha_B" of the S166 brief is not DD's normalisation. If the kinetic term were k times DD's,
    the exchange would add alpha_A alpha_B / k; only k = 1 reproduces eqs. 2 and 8.
TC2 General case. d ln(v/Lambda) / dU = -d_q alpha_E = -(d_h - d_g)(d_g + (d_h - d_g) Q_E). This is DD eq. 112
    (k_a^loc = (1 - D_a U) k_a, D_a = d_a d_g*) in the N1 mapping, with alpha_E ~ d_g* (eq. 86).
TC3 Case (a), pure trace coupling d_h = d_g = d: d ln(v/Lambda)/dU = 0 identically (linear order, DD's linear
    parametrisation); every alpha_A = d, so eta = 0 when d_e = 0; every mass shifts by the same -d^2 U.
TC4 Case (b), Higgs-only coupling d_g = 0, d_h = d: d ln(v/Lambda)/dU = -d^2 Q_E, Q_E the source's Higgs-made
    fraction (0.079 for O to 0.084 for Fe with the N1 charges; DD's leading coefficient 0.093 of eq. 86).
TC5 L8 in DD's units. L8's probe coupling d ln m / d phi = f / M_* means d_h = 1 / (kappa M_*), so
        d_h^2 = 2 M_Pl^2 / M_*^2 = L8's d.
    The factor 2 of L8 is (kappa M_Pl)^-2 = (8 pi G)/(4 pi G), a unit convention; source and probe contribute
    one factor of the coupling each, which makes the square, not the 2. In couplings per unit phi/M_Pl
    (d~ = d / sqrt 2) the same result reads -2 d~_q (d~_g + d~_q Q_E): case (b) is -2 d~_h^2 Q_E. L8 (and L15's
    "unit charges") reproduces case (b) exactly when the SOURCE charge Q_E is set to one; L8's source,
    phi = -M/(4 pi M_* r), is sourced by the whole trace (charge 1) while its probe responds with charge f,
    which is a trace-coupled source and a Higgs-coupled probe, not one coupling.
TC6 L15 in each case (MICROSCOPE: |d_q alpha_E| = D_q < 2.47e-12, N2, which holds in every case).
    (b) d = d_h^2 < D_q,max / Q_E ~ 3.0e-11, so M_* > sqrt(2 Q_E / D_q,max) M_Pl ~ 2.5e5 M_Pl, weaker than L15's
        9e5 by sqrt(Q_E) ~ 0.29.
    (a) D_q = 0 and eta = 0 (d_e = 0): MICROSCOPE bounds nothing. The universal coupling is bounded by light:
        DD eq. 77, gamma - 1 = -2 d_g^2 / (1 + d_g^2), with E8b's Cassini number f <= 1.25e-5 gives
        d = d_g^2 <= 1.25e-5 and M_* >= 400 M_Pl. If d_e != 0 the Eotvos parameter is d_e (Q_e,A - Q_e,B) alpha_E
        (eq. 72 with eq. 8) and MICROSCOPE bounds the product D_e = d_e d_g*, not d. DD do not fix d_e for a trace
        coupling (their section 3.3: with d_mi = d_g only Lambda_3 and alpha vary, "the only violations of the EP
        would come from electromagnetic effects"; footnote 5: terms from the QED trace anomaly would have to be
        added to eq. 12). No number for d_e is derived here.
TC7 Failure check: with the kinetic term halved (k = 1/2, the "2 alpha_A alpha_B" reading) case (b) becomes
    -2 d_h^2 Q_E in DD's own couplings, eq. 2 is no longer reproduced, and the L8 identity d_h^2 = d fails by 2.

Prediction of S166 (registered before the work, kept as written): "(a) is zero at linear order; (b) is 2 d_h^2
up to the convention factor; the factor 2 in L8 comes from source and probe each contributing d. Kill: the
factor differs from 2 by more than the unit conventions explain." Outcome: (a) held. (b): the 2 is the unit
convention (held), but its stated origin is wrong (TC5), and the factor is 2 Q_E (reduced Planck) = Q_E (DD), with
Q_E ~ 0.08 the source's Higgs-made fraction, which no unit convention explains: the kill condition is met for a
consistent Higgs-only coupling and avoided only under L8's unit source charge.

Prior art (read levels: [PDF] read in the PDF this session, [memory] not read for this work).
- Damour and Donoghue 2010 [PDF]: everything structural here is theirs. Eq. 2 and 8 fix the normalisation;
  eq. 27 and section 3.3 state case (a) (d_mi = d_g: phi couples to the trace, ratios fixed, EP violated only
  through electromagnetism); eq. 30 splits alpha_A into the universal d_g and the rest; eq. 77 bounds the
  universal part by gamma; eqs. 111 and 112 give the general result TC2 (D_a = d_a d_g*), of which (a) and (b)
  are special cases. What is not in DD is only the translation into this repository's L8 notation (d = d_h^2,
  the 2 as (kappa M_Pl)^-2) and the observation that L8/L15 put the source charge to one.
- Damour and Polyakov 1994 [memory]: the string dilaton's least-coupling principle; composition dependence from
  the Lambda_QCD and mass couplings, universal part bounded by gamma. Same mechanism, earlier.
- Damour, Piazza and Veneziano 2002 [memory]: runaway dilaton; relates eta, gamma - 1 and the drift of alpha in
  one model. Not used for numbers here.
- Uzan 2011, Living Rev. Relativ. 14, 2 [memory]: review of the link between EP tests and varying constants,
  including the universal (metric) case.
- Textbook [memory] (Will's Theory and Experiment in Gravitational Physics; Damour and Esposito-Farese 1992, DD's
  ref. 14 for eq. 77): a scalar coupled universally to the trace is a conformal (metric) coupling to
  A^2(phi) g; all dimensionless constants are fixed, every mass scales alike, the weak EP holds exactly (to all
  orders, not only linear), and the only signal is in gamma and beta. Case (a) is this statement.
Verdict: known physics; this module is a re-derivation and a unit translation, with one consequence for L15
(the source charge) that follows from DD in two lines.
"""
import sympy as sp

import core_numbers as C

G, M, r, mB = sp.symbols("G M r m_B", positive=True)
aE, aA, aB, dh, dg, QE, k = sp.symbols("alpha_E alpha_A alpha_B d_h d_g Q_E k", real=True)


def _field(alpha_source, kin=1):
    """Static field of a point mass for the action -(kin/8 pi G) int (grad varphi)^2 - sum m_A(varphi):
    stationarity gives (2 kin / 8 pi G) laplacian varphi = alpha m delta^3, i.e. varphi = -alpha G M / (kin r)."""
    phi = -alpha_source * G * M / (kin * r)
    flux = 4 * sp.pi * r ** 2 * sp.diff(phi, r)                       # Gauss: int laplacian = flux
    assert sp.simplify(2 * kin / (8 * sp.pi * G) * flux - alpha_source * M) == 0
    assert sp.simplify(sp.diff(r ** 2 * sp.diff(phi, r), r)) == 0     # harmonic outside the source
    return phi


def tc1_dd_normalisation(kin=1):
    """Returns the coefficient c of the exchange term, V = -G M m_B (1 + c alpha_E alpha_B) / r."""
    phi = _field(aE, kin)
    U = G * M / r
    assert sp.simplify(phi + aE * U / kin) == 0                       # DD eq. 111 when kin = 1
    V = -G * M * mB / r + mB * aB * phi                               # m_B(varphi) = m_B (1 + alpha_B varphi)
    c = sp.simplify((V / (-G * M * mB / r) - 1) / (aE * aB))
    # Eotvos parameter: accelerations a_X = (G M / r^2)(1 + c alpha_X alpha_E)
    eta = sp.simplify(2 * (c * aA * aE - c * aB * aE) / (2 + c * (aA + aB) * aE))
    if kin == 1:
        assert c == 1                                                 # DD eq. 2
        assert sp.simplify(eta - (aA - aB) * aE / (1 + (aA + aB) * aE / 2)) == 0   # DD eq. 8
    return c


def tc2_general(kin=1):
    """d ln(v/Lambda)/dU = -(d_h - d_g)(d_g + (d_h - d_g) Q_E), N1 mapping; returns the expression."""
    dq = dh - dg                                                      # DD eq. 27, d_mi = d_h
    alpha_source = dg + dq * QE                                       # N1 (DD eq. 72 with d_e = 0)
    U = G * M / r
    rate = sp.simplify(dq * _field(alpha_source, kin) / U)
    if kin == 1:
        assert sp.simplify(rate + dq * alpha_source) == 0             # DD eq. 112, D_q = d_q alpha_E
    return sp.expand(rate)


def tc3_trace_case():
    rate = sp.simplify(tc2_general().subs(dh, dg))
    assert rate == 0
    alpha = lambda Q: dg + (dh - dg) * Q                              # every body: alpha_A = d_g
    QA, QB = sp.symbols("Q_A Q_B", real=True)
    assert sp.simplify((alpha(QA) - alpha(QB)).subs(dh, dg)) == 0     # eta = 0 with d_e = 0
    shift = sp.simplify((alpha(QA) * _field(alpha(QE)) / (G * M / r)).subs(dh, dg))
    assert sp.simplify(shift + dg ** 2) == 0                          # universal -d^2 U
    return True


def tc4_higgs_only_case(kin=1):
    rate = sp.simplify(tc2_general(kin).subs(dg, 0))
    if kin == 1:
        assert sp.simplify(rate + dh ** 2 * QE) == 0
    return rate


def tc5_l8_in_dd_units():
    """d_h = 1/(kappa M_*) equals L8's d after squaring; the 2 is (kappa M_Pl)^-2."""
    Mst, MPl = sp.symbols("M_star M_Pl", positive=True)
    Gs = 1 / (8 * sp.pi * MPl ** 2)
    kappa = sp.sqrt(4 * sp.pi * Gs)
    assert sp.simplify(1 / (kappa * MPl) ** 2 - 2) == 0
    d_h = 1 / (kappa * Mst)
    d_L8 = 2 * MPl ** 2 / Mst ** 2
    assert sp.simplify(d_h ** 2 - d_L8) == 0
    rate_b = tc4_higgs_only_case().subs(dh, d_h)
    assert sp.simplify(rate_b.subs(QE, 1) + d_L8) == 0                # L8/L15 = case (b) with Q_E = 1
    assert sp.simplify(rate_b + QE * d_L8) == 0
    # reduced-Planck couplings d~ = d / sqrt 2: the factor reads 2
    th, tg = sp.symbols("dt_h dt_g", real=True)
    reduced = sp.expand(tc2_general().subs({dh: sp.sqrt(2) * th, dg: sp.sqrt(2) * tg}, simultaneous=True))
    assert sp.expand(reduced + 2 * (th - tg) * (tg + (th - tg) * QE)) == 0
    return True


SOURCE_ELEMENTS = {"O": (16.0, 8), "Si": (28.1, 14), "Mg": (24.3, 12), "Fe": (56.0, 26)}   # bracket, not a mean


def source_charges():
    return {k: C.q_higgs(A, Z) for k, (A, Z) in SOURCE_ELEMENTS.items()}


def tc6_l15_per_case():
    """Returns (d_max, alpha_min) for case (b) at the smallest and largest Q_E, and (d_max, alpha_min) for case (a)
    from gamma (DD eq. 77 with E8b's Cassini numbers)."""
    D_max, _ = C.n2_bound_on_Dq()
    l15_alpha = C.math.sqrt(2.0 / D_max)                              # L15 as stated (Q_E = 1)
    qs = sorted(source_charges().values())
    case_b = [(D_max / q, C.math.sqrt(2.0 * q / D_max)) for q in (qs[0], qs[-1])]
    for q, (_, a_min) in zip((qs[0], qs[-1]), case_b):
        assert abs(a_min / l15_alpha - C.math.sqrt(q)) < 1e-12        # L15 weakened by sqrt(Q_E)
    for d_max, a_min in case_b:
        assert 2.9e-11 < d_max < 3.2e-11 and 2.4e5 < a_min < 2.7e5
    assert 8.5e5 < l15_alpha < 9.5e5
    # case (a): gamma - 1 = -2 d^2/(1 + d^2) <= 2 f_max with f_max of E8b, (2.1 - 2 * 2.3) e-5 = -2.5e-5
    f_max = (1 - (1 + 2.1e-5 - 2 * 2.3e-5)) / 2
    d_a = f_max / (1 - f_max)                                         # d^2/(1 + d^2) = f_max
    a_a = C.math.sqrt(2.0 / d_a)
    assert abs(f_max - 1.25e-5) < 1e-12 and 395 < a_a < 405
    return case_b, (d_a, a_a)


def tc7_wrong_convention_differs():
    c_wrong = tc1_dd_normalisation(kin=sp.Rational(1, 2))
    assert c_wrong == 2
    rate = tc4_higgs_only_case(kin=sp.Rational(1, 2))
    assert sp.simplify(rate + 2 * dh ** 2 * QE) == 0
    assert sp.simplify(rate - tc4_higgs_only_case()) != 0
    return True


ALL = [tc1_dd_normalisation, tc2_general, tc3_trace_case, tc4_higgs_only_case, tc5_l8_in_dd_units,
       tc6_l15_per_case, tc7_wrong_convention_differs]

if __name__ == "__main__":
    print("TC1 exchange coefficient (DD):", tc1_dd_normalisation())
    print("TC2 d ln(v/Lambda)/dU =", tc2_general())
    print("TC3 trace case:", tc3_trace_case())
    print("TC4 Higgs-only case:", tc4_higgs_only_case())
    print("TC5", "proved" if tc5_l8_in_dd_units() else "FAILED")
    print("TC6 source charges:", source_charges())
    print("TC6 (b) (d_max, M*/M_Pl):", tc6_l15_per_case()[0], " (a):", tc6_l15_per_case()[1])
    print("TC7", "proved" if tc7_wrong_convention_differs() else "FAILED")
