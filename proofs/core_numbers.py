"""Bridge 2: numbers for the core (S2, S3) from the dilaton framework of Damour and Donoghue 2010.

Source, read in full from the arXiv PDF on 2026-12-07 (text extracted with pdftotext):
T. Damour and J. F. Donoghue, "Equivalence Principle Violations and Couplings of a Light Dilaton",
arXiv:1007.2792, Phys. Rev. D 82, 084033 (2010). Cited below as DD with their equation numbers.

DD write the coupling of a body A to a light scalar phi as alpha_A = d ln m_A / d phi (their eq. 13) and
decompose it (eqs. 71 to 76) as

    alpha_A = d_g + [(d_mhat - d_g) Q_mhat + (d_dm - d_g) Q_dm + (d_me - d_g) Q_me + d_e Q_e]_A,

    Q_mhat = F_A (0.093 - 0.036 A^(-1/3) - 0.020 (A - 2Z)^2 / A^2 - 1.4e-4 Z(Z-1)/A^(4/3))   (73)
    Q_dm   = F_A 0.0017 (A - 2Z)/A                                                        (74)
    Q_me   = F_A 5.5e-4 Z/A                                                               (75)
    Q_e    = F_A (-1.4 + 8.2 Z/A + 7.7 Z(Z-1)/A^(4/3)) 1e-4                               (76)

with d_g the coupling to the QCD scale, d_mi to the quark and electron masses, d_e to alpha, F_A ~ 1.
The Eotvos parameter of B against C in the field of a body E is (eqs. 89, 90)

    eta_BC = alpha_E (alpha_B - alpha_C),   alpha_E ~ d_g* = d_g + 0.093 (d_mhat - d_g) + ...    (86)

and the local potential U shifts every constant as k_a(loc) = (1 - D_a U) k_a, D_a = d_a d_g*    (112)

N1  The two-origin model of proofs/scale.py is DD with alpha fixed (d_e = 0) and every fermion mass
    proportional to the Higgs value v (d_me = d_mhat = d_dm = d_h). Then
        alpha_A = d_g + (d_h - d_g) (Q_mhat + Q_dm + Q_me)_A,
    i.e. the Higgs-made fraction of S2 is f_A = universal + (Q_mhat + Q_dm + Q_me)_A, and only
    differences of it are seen: S2's "one number" is ln(v/Lambda) with coupling d_q = d_h - d_g.
    Gate: the charges reproduce DD's Table 1 for Be, Ti and Pt (simplified form, eq. 87).
N2  MICROSCOPE (Touboul et al. 2022, arXiv:2209.15487, abstract): eta(Ti, Pt) = [-1.5 +- 2.3 (stat)
    +- 1.5 (syst)] x 1e-15. Taking |eta| < |central| + 2 sigma (stat and syst in quadrature) gives a
    bound on D_q = d_g* d_q, which by eq. 112 is the rate d ln(v/Lambda) / dU at which the ratio of
    the two scales follows the Newtonian potential (U = GM/(r c^2)).
N3  At the Earth's surface (U = 7.0e-10) and in the Sun's field at 1 au (U = 9.9e-9) the ratio v/Lambda
    therefore differs from its value far away by less than D_q U.
N4  A cosmological shift. If ln(v/Lambda) changed by Delta between recombination and today because phi
    moved by Delta_phi (in units of the reduced Planck mass, DD's normalisation), then d_q = Delta/Delta_phi
    and N2 requires |d_g*| < bound * Delta_phi / Delta. For the few-percent electron of C-0011
    (mass-confusion), the universal coupling must be tuned to zero; that tuning is the price, stated as a number.
"""
import math

# --- DD eqs. 73 to 76 -----------------------------------------------------------------------------------

def q_mhat(A, Z, full=True):
    q = -0.036 * A ** (-1 / 3) - 1.4e-4 * Z * (Z - 1) / A ** (4 / 3)
    if full:
        q += 0.093 - 0.020 * (A - 2 * Z) ** 2 / A ** 2
    return q


def q_dm(A, Z):
    return 0.0017 * (A - 2 * Z) / A


def q_me(A, Z):
    return 5.5e-4 * Z / A


def q_e(A, Z):
    return (-1.4 + 8.2 * Z / A + 7.7 * Z * (Z - 1) / A ** (4 / 3)) * 1e-4


def q_higgs(A, Z):
    """Composition-dependent part of the Higgs-made fraction f_A (N1): all fermion masses move with v."""
    return q_mhat(A, Z) + q_dm(A, Z) + q_me(A, Z)


MATERIALS = {"Be": (9.0, 4), "Ti": (47.9, 22), "Pt": (195.1, 78), "Li": (7.0, 3), "Al": (27.0, 13),
             "Fe": (56.0, 26), "Cu": (63.6, 29)}
DD_TABLE1 = {"Be": (17.40e-3, 0.494e-3), "Ti": (10.28e-3, 2.04e-3), "Pt": (6.95e-3, 4.09e-3),
             "Li": (18.88e-3, 0.345e-3), "Al": (12.27e-3, 1.48e-3), "Fe": (9.83e-3, 2.34e-3),
             "Cu": (9.47e-3, 2.46e-3)}            # (-Q_mhat, Q_e) as printed


def n1_gate_table1(tol=0.02):
    """The charges reproduce DD's Table 1 (simplified eq. 87 for Q_mhat; eq. 88 = the Z^2 part of eq. 76)."""
    worst = 0.0
    for name, (A, Z) in MATERIALS.items():
        qm, qe = DD_TABLE1[name]
        mine_m = -q_mhat(A, Z, full=False)
        mine_e = 7.7e-4 * Z * (Z - 1) / A ** (4 / 3)
        worst = max(worst, abs(mine_m / qm - 1), abs(mine_e / qe - 1))
    assert worst < tol, worst
    return worst


def n1_mapping():
    """Symbolic: with d_e = 0 and d_me = d_mhat = d_dm = d_h, DD's alpha_A is d_g + (d_h - d_g) q_higgs."""
    import sympy as sp
    dg, dh, Qm, Qd, Qe_, Qel = sp.symbols("d_g d_h Q_mhat Q_dm Q_me Q_e")
    alpha = dg + (dh - dg) * Qm + (dh - dg) * Qd + (dh - dg) * Qe_ + 0 * Qel
    assert sp.simplify(alpha - (dg + (dh - dg) * (Qm + Qd + Qe_))) == 0
    return True


def charge_difference(b, c):
    (Ab, Zb), (Ac, Zc) = MATERIALS[b], MATERIALS[c]
    return q_higgs(Ab, Zb) - q_higgs(Ac, Zc)


# --- N2: MICROSCOPE ------------------------------------------------------------------------------------
ETA_TI_PT = -1.5e-15
SIGMA_STAT, SIGMA_SYST = 2.3e-15, 1.5e-15


def eta_bound(n_sigma=2.0):
    return abs(ETA_TI_PT) + n_sigma * math.hypot(SIGMA_STAT, SIGMA_SYST)


def n2_bound_on_Dq():
    dq = abs(charge_difference("Ti", "Pt"))
    return eta_bound() / dq, dq


# --- N3: how far v/Lambda may follow the potential ------------------------------------------------------
U_EARTH_SURFACE = 6.96e-10      # G M_E / (R_E c^2)
U_SUN_AT_1AU = 9.87e-9          # G M_sun / (1 au c^2)


def n3_spatial():
    D, _ = n2_bound_on_Dq()
    return D * U_EARTH_SURFACE, D * U_SUN_AT_1AU


# --- N4: the price of a cosmological shift --------------------------------------------------------------

def n4_tuning(delta=0.02, delta_phi=1.0):
    """Largest |d_g*| allowed if ln(v/Lambda) moved by `delta` while phi moved by `delta_phi`.
    Also the relative cancellation it implies inside d_g* = d_g + 0.093 d_q (eq. 86, d_q = d_h - d_g)."""
    D, _ = n2_bound_on_Dq()
    d_q = delta / delta_phi
    g_star_max = D / d_q
    cancellation = g_star_max / (0.093 * d_q)       # d_g must equal -0.093 d_q to this relative precision
    return g_star_max, cancellation


# --- N5: the epochs, from other measurements (abstracts read 2026-12-07) --------------------------------
# Higgs-made fraction of the proton mass from quark masses, DD eq. 64 per nucleon (0.048); the electron is
# all Higgs-made. So d ln(m_e/m_p) = (1 - 0.048) d ln(v/Lambda) in the two-origin model.
P_HIGGS_FRACTION = 0.048
CLOCK_MU_DRIFT = (-8e-18, 36e-18)        # d ln(m_p/m_e)/dt per year, Lange et al. 2021, arXiv:2010.06620
CLOCK_MU_POTENTIAL = (7e-8, 45e-8)       # (c^2/mu) d mu / d Phi, same source
QUASAR_MU = 5e-6                         # |Delta mu/mu| < 5e-6 (3 sigma), z = 2.0-4.2, Ubachs et al. 2016, arXiv:1511.04476
CMB_ME = (0.0039, 0.0074)                # m_e/m_e0 - 1 with BAO, Planck 2015, Hart and Chluba 2018, arXiv:1705.03925


def to_delta(dln_mu):
    return dln_mu / (1 - P_HIGGS_FRACTION)


def n5_epochs(n_sigma=2.0):
    """Bounds on |ln(v/Lambda)| shifts, each from one kind of measurement, in the two-origin model."""
    D, _ = n2_bound_on_Dq()
    rows = [
        ("free fall, Ti-Pt (MICROSCOPE)", "per unit potential U", D),
        ("clocks, Yb+ vs Cs: coupling to potential", "per unit potential U",
         to_delta(abs(CLOCK_MU_POTENTIAL[0]) + n_sigma * CLOCK_MU_POTENTIAL[1])),
        ("clocks, Yb+ vs Cs: drift today", "per year",
         to_delta(abs(CLOCK_MU_DRIFT[0]) + n_sigma * CLOCK_MU_DRIFT[1])),
        ("quasar H2 absorption, z = 2.0-4.2 (3 sigma)", "total shift", to_delta(QUASAR_MU)),
        ("CMB + BAO, recombination z ~ 1100 (m_e alone varied)", "total shift",
         abs(CMB_ME[0]) + n_sigma * CMB_ME[1]),
    ]
    return rows



# --- N6: the nuclear clock as O6's next test (2026-12-07) ---------------------------------------------------
# Expected outcome, written before computing (PLAN step 2): the 229Th clock's enhanced sensitivity lets it pass
# N5's drift bound. Inputs, all read or quoted from abstracts:
TH_KQ = -1.19e4                 # d ln f / d ln X_q, X_q = m_q / Lambda_QCD; Fadeev, Berengut, Flambaum 2021, Table 1
TH_KALPHA = -0.82e4             # d ln f / d ln alpha, same table
TH_SR_RATIO = (4.707072615078, 5e-12)   # f(229mTh)/f(87Sr), Zhang et al. 2024, Nature 633, arXiv:2406.18719
CLOCK_ALPHA_DRIFT = (1.0e-18, 1.1e-18)  # d ln alpha / dt per year, Lange et al. 2021, arXiv:2010.06620
# With fixed Yukawa couplings, d ln X_q = d ln(v/Lambda_QCD). The Sr optical clock's own sensitivity to X_q is
# neglected (an electronic transition; of order 1e-2 or less against 1e4).


def n6_ratio_precision():
    r, s = TH_SR_RATIO
    return s / r


def n6_drift_bound(eps, years, n_sigma=2.0, alpha_drift=0.0):
    """Bound on |d ln(v/Lambda_QCD)/dt| per year from two Th/Sr ratio measurements `years` apart, each with
    relative precision eps, after subtracting a possible alpha drift of size alpha_drift (per year)."""
    drift = n_sigma * math.sqrt(2) * eps / years                 # bound on d ln(f_Th/f_Sr)/dt
    return (drift + abs(TH_KALPHA) * alpha_drift) / abs(TH_KQ)


def n6_alpha_floor(n_sigma=2.0):
    """The floor set by alpha alone: today's bound on d ln alpha/dt, times K_alpha / K_q."""
    a = abs(CLOCK_ALPHA_DRIFT[0]) + n_sigma * CLOCK_ALPHA_DRIFT[1]
    return abs(TH_KALPHA) * a / abs(TH_KQ)


ALL = [n1_mapping]

if __name__ == "__main__":
    print("N1 gate, worst relative deviation from DD Table 1: %.3f" % n1_gate_table1())
    for b, c in (("Be", "Ti"), ("Ti", "Pt"), ("Be", "Pt")):
        print("   Delta q_higgs(%s - %s) = %+.3e" % (b, c, charge_difference(b, c)))
    D, dq = n2_bound_on_Dq()
    print("N2 |eta(Ti,Pt)| < %.2e  ->  |D_q| = |d ln(v/Lambda)/dU| < %.1e" % (eta_bound(), D))
    e, s = n3_spatial()
    print("N3 |Delta ln(v/Lambda)| < %.1e (Earth surface vs infinity), < %.1e (Sun at 1 au)" % (e, s))
    print("N5 bounds on the shift of ln(v/Lambda), 2 sigma unless stated:")
    for name, unit, b in n5_epochs():
        print("   %-55s %-22s < %.1e" % (name, unit, b))
    print("N6 Th/Sr precision %.2e; one-year repeat: < %.1e /yr (alpha fixed); alpha floor %.1e /yr" % (
        n6_ratio_precision(), n6_drift_bound(n6_ratio_precision(), 1.0), n6_alpha_floor()))
    for dphi in (1.0, 0.1):
        g, c = n4_tuning(0.02, dphi)
        print("N4 Delta = 0.02, Delta_phi = %.1f: |d_g*| < %.1e, cancellation to %.1e" % (dphi, g, c))
