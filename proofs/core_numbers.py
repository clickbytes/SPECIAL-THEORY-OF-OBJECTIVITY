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
    moved by Delta_phi (in units of the reduced Planck mass M), then, DD's field being
    phi_DD = chi / (sqrt2 M) with chi the canonical field, d_q = sqrt2 Delta/Delta_phi
    and N2 requires |d_g*| < bound * Delta_phi / (sqrt2 Delta). For the few-percent electron of C-0011
    (mass-confusion), the universal coupling must be tuned to zero; that tuning is the price, stated as a number.
"""
import math

import sympy as sp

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
    d_q = math.sqrt(2) * delta / delta_phi          # delta_phi in reduced Planck masses; DD's unit is sqrt2 of them
    g_star_max = D / d_q
    cancellation = g_star_max / (0.093 * d_q)       # d_g must equal -0.093 d_q to this relative precision
    return g_star_max, cancellation


# --- N4 against free fall toward the Sun (added 2026-12-25) ------------------------------------------------------
# Measured values, |central| and one standard error, the Sun being the source:
# Be-Ti: Wagner et al. 2012, arXiv:1207.2442, table 3 (torsion balance). Be-Al: Ross et al. 2026, arXiv:2602.02815,
# eq. 2, 0.66 +- 0.61 fm/s^2 over the Sun's 5.9 mm/s^2 (it prints eta <= 2.1e-13 at 95 %; the 2012 value of the same
# group was (-5.2 +- 4.0)e-13 and is not used as well). The sign is taken as Be minus Al, which the paper does not
# state; the other sign gives a stronger joint limit. Viswanathan et al. 2018, arXiv:1710.09167, eq. 5 (lunar
# laser ranging, Earth against Moon). The Earth-source value is MICROSCOPE's, above.
ETA_SUN_BE_TI = (-3.1e-13, 4.7e-13)
ETA_SUN_BE_AL = (0.66e-15 / 5.9e-3, 0.61e-15 / 5.9e-3)
ETA_SUN_EARTH_MOON = (-3.8e-14, 7.1e-14)


def solar_charges():
    """Charges Q of alpha = d_g + (d_h - d_g) Q for the Sun, the Earth and the Moon (DD, arXiv:1007.2792).

    The compositions are ASSUMED round numbers (EUREKA R481, outside this repository, checked them against
    published compositions: with those, and all binding terms scaled by one common factor from 0.5 to
    1.7, each limit is still exceeded by more than 10^4): Sun 73.5 % hydrogen, 25 % helium, 1.5 %
    counted as oxygen (by mass); Earth 32 % iron, 68 % SiO2; Moon SiO2. Hydrogen is DD eq. 64 without binding
    (eq. 73 does not hold at A = 1); the other nuclei are eqs. 73 to 75, a semi-empirical formula that is
    doubtful for helium."""
    q_h = P_HIGGS_FRACTION - 0.0017 + 5.5e-4
    q_si, q_o = q_higgs(28.09, 14), q_higgs(16.0, 8)
    q_sio2 = (28.09 * q_si + 32.0 * q_o) / 60.09
    sun = 0.735 * q_h + 0.25 * q_higgs(4.0026, 2) + 0.015 * q_o
    earth = 0.32 * q_higgs(*MATERIALS["Fe"]) + 0.68 * q_sio2
    return {"Sun": sun, "Earth": earth, "Moon": q_sio2}


def n4_solar_source(delta=0.02, delta_phi=1.0, sun_factor=1.0):
    """N4's coupling with the Earth's charge tuned to zero, tested with the Sun as source.

    A linear, unscreened coupling with a range well above 1 au, alpha and the Yukawa couplings fixed. With
    d_q = d_h - d_g = sqrt2 delta/delta_phi (as in n4_tuning) the Sun keeps alpha_Sun = d_q (Q_Sun - Q_Earth).
    `ratio` is |predicted eta| over |central| + 2 sigma; `beta_max` is the largest shift per unit excursion
    (per reduced Planck mass) each limit allows alone. `beta_joint` frees the Earth's charge g as well and fits
    the four measurements, taken as uncorrelated, to Delta chi^2 = 4. `sun_factor` rescales Q_Sun - Q_Earth,
    to test how much the result depends on the assumed compositions."""
    q = solar_charges()
    dq_sun = sun_factor * (q["Sun"] - q["Earth"])
    beta = delta / delta_phi
    d_q = math.sqrt(2) * beta
    alpha_sun = d_q * dq_sun
    pairs = {"Be-Ti": (charge_difference("Be", "Ti"), ETA_SUN_BE_TI),
             "Be-Al": (charge_difference("Be", "Al"), ETA_SUN_BE_AL),
             "Earth-Moon": (q["Earth"] - q["Moon"], ETA_SUN_EARTH_MOON)}
    tests = {}
    for name, (dq_pair, (value, sigma)) in pairs.items():
        eta = alpha_sun * d_q * dq_pair
        ratio = abs(eta) / (abs(value) + 2 * sigma)
        tests[name] = {"eta": eta, "ratio": ratio, "beta_max": beta / math.sqrt(ratio)}
    beta_hard = min(t["beta_max"] for t in tests.values())

    # Joint fit. Every eta is linear in x = g d_q and y = alpha_Sun d_q, and u = d_q^2 = (y - x)/(Q_Sun - Q_Earth),
    # so u is Gaussian with the value and variance below. Delta chi^2 is counted from the best point with u >= 0.
    data = [(charge_difference("Ti", "Pt"), 0.0, ETA_TI_PT, math.hypot(SIGMA_STAT, SIGMA_SYST))]
    data += [(0.0, dq_pair, value, sigma) for dq_pair, (value, sigma) in pairs.values()]
    rows = sp.Matrix([[a / s, b / s] for a, b, _, s in data])
    obs = sp.Matrix([v / s for _, _, v, s in data])
    cov = (rows.T * rows).inv()
    best = cov * rows.T * obs
    c = sp.Matrix([-1 / dq_sun, 1 / dq_sun])
    u, var = float((c.T * best)[0]), float((c.T * cov * c)[0])
    d_q2 = u + math.sqrt(var * (4.0 + min(u, 0.0) ** 2 / var))

    return {"charges": q, "dq_sun_earth": dq_sun, "tests": tests, "beta_hard": beta_hard,
            "beta_joint": math.sqrt(d_q2 / 2),
            # N10's floor grows with the shift, d > n10_min_coupling(Delta); free fall caps d at beta_hard
            "decaying_shift_max": beta_hard / n10_min_coupling(delta=1.0)}


# --- N5: the epochs, from other measurements (abstracts read 2026-12-07) --------------------------------
# Higgs-made fraction of the proton mass from quark masses, DD eq. 64 per nucleon (0.048); the electron is
# all Higgs-made. So d ln(m_e/m_p) = (1 - 0.048) d ln(v/Lambda) in the two-origin model.
P_HIGGS_FRACTION = 0.048
# The drift row starts from the measured frequency ratio. The same paper's mass-ratio limit, -8(36)e-18 per
# year, has an alpha drift and a freely fitted quark-mass term of the caesium nucleus taken out; this model
# holds alpha and the Yukawa couplings fixed, so both are undone by using the ratio itself.
CLOCK_E3_CS_DRIFT = (-3.1e-17, 3.4e-17)  # d ln(f Yb+ E3 / f Cs)/dt per year, Lange et al. 2021, arXiv:2010.06620
KAPPA_Q_CS = 0.002                       # d ln f_Cs / d ln X_q beyond m_e/m_p (Dinh et al. 2009, arXiv:0903.2090)
CLOCK_MU_POTENTIAL = (7e-8, 45e-8)       # (c^2/mu) d mu / d Phi, same source
QUASAR_MU = 5e-6                         # |Delta mu/mu| < 5e-6 (3 sigma), z = 2.0-4.2, Ubachs et al. 2016, arXiv:1511.04476
CMB_ME = (0.0039, 0.0074)                # m_e/m_e0 - 1 with BAO, Planck 2015, Hart and Chluba 2018, arXiv:1705.03925


def to_delta(dln_mu):
    return dln_mu / (1 - P_HIGGS_FRACTION)


def drift_bound(n_sigma=2.0):
    """Bound on |d ln(v/Lambda)/dt| per year: the ratio moves as -(1 - 0.048 + KAPPA_Q_CS) d ln(v/Lambda)."""
    value, sigma = CLOCK_E3_CS_DRIFT
    return (abs(value) + n_sigma * sigma) / (1 - P_HIGGS_FRACTION + KAPPA_Q_CS)


def n5_epochs(n_sigma=2.0):
    """Bounds on |ln(v/Lambda)| shifts, each from one kind of measurement, in the two-origin model."""
    D, _ = n2_bound_on_Dq()
    rows = [
        ("free fall, Ti-Pt (MICROSCOPE)", "per unit potential U", D),
        ("clocks, Yb+ vs Cs: coupling to potential", "per unit potential U",
         to_delta(abs(CLOCK_MU_POTENTIAL[0]) + n_sigma * CLOCK_MU_POTENTIAL[1])),
        ("clocks, Yb+ vs Cs: drift today", "per year", drift_bound(n_sigma)),
        ("quasar H2 absorption, z = 2.0-4.2 (3 sigma)", "total shift", to_delta(QUASAR_MU)),
        ("CMB + BAO, recombination z ~ 1100 (m_e alone varied)", "total shift",
         abs(CMB_ME[0]) + n_sigma * CMB_ME[1]),
    ]
    return rows



# --- N5, the two points between today and the quasars (added 2026-12-25) ------------------------------------
# Methanol: Kanekar et al., arXiv:1412.7757 (abstract): |Delta mu/mu| <~ 4e-7 (2 sigma), z = 0.886, one sight
# line. Converted with the same proton share as the quasar row.
METHANOL_MU = 4e-7
# Oklo: Flambaum and Wiringa 2008, arXiv:0807.4943 (passages read in EUREKA R309 and R438, outside this
# repository). Their 149Sm resonance moves by dE_r = 10 MeV (dX_q/X_q - 0.1 d alpha/alpha), X_q = (m_u + m_d) /
# (2 Lambda_QCD), and their summary is |dX_q/X_q| < 4e-9, alpha term dropped. The summary is their printed number;
# it is not derived here from one shift limit. The single shift limits they quote give 2 to 7e-9.
OKLO_XQ = 4e-9
OKLO_AGE_YEARS = 1.8e9
OKLO_EV_PER_XQ = 10e6                                   # eV of resonance shift per unit dX_q/X_q
OKLO_SHIFT_LIMITS_EV = ((-0.020, 0.020), (-0.073, 0.062), (-0.0116, 0.026))  # compatible with no shift
OKLO_SHIFT_SECOND_EV = (-0.1019, -0.0796)                # the other solution, away from zero


def methanol_bound():
    """Bound on |ln(v/Lambda)| between z = 0.89 and today (2 sigma, one sight line).

    Kanekar et al.'s limit on the proton-electron mass ratio, with the proton's quark-mass share taken from the u
    and d quarks only, as in the quasar row; with the strange quark it is weaker."""
    return to_delta(METHANOL_MU)


def oklo_bound():
    """Bound on the net |ln(v/Lambda_QCD)| change since the Oklo reactor, 1.8 billion years ago.

    With the Yukawa couplings fixed, v moves m_u and m_d together, so dln X_q = dln(v/Lambda_QCD) and no
    conversion factor enters. Caveats: u and d quarks only (no strange-quark term, and no rigorous upper limit
    with it); the solution with no shift (see oklo_second_solution); a shift that does not oscillate, since only
    the difference between then and now is measured; alpha held fixed."""
    return OKLO_XQ


def oklo_single_analyses():
    """|dln X_q| from each quoted shift limit and the 10 MeV coefficient: a check on the size of OKLO_XQ."""
    return [max(abs(lo), abs(hi)) / OKLO_EV_PER_XQ for lo, hi in OKLO_SHIFT_LIMITS_EV]


def oklo_second_solution():
    """Size of dln X_q on the other solution of the resonance shift (about 1e-8), u and d quarks only."""
    lo, hi = OKLO_SHIFT_SECOND_EV
    return max(abs(lo), abs(hi)) / OKLO_EV_PER_XQ


def oklo_mean_rate():
    """The Oklo bound spread over 1.8 billion years, per year. An average, not a measurement of today's rate."""
    return oklo_bound() / OKLO_AGE_YEARS



# --- N6: the nuclear clock as O6's next test (2026-12-07) ---------------------------------------------------
# Expected outcome, written before computing (PLAN step 2): the 229Th clock's enhanced sensitivity lets it pass
# N5's drift bound. Inputs, all read or quoted from abstracts:
TH_KQ = -1.19e4                 # d ln f / d ln X_q, X_q = m_q / Lambda_QCD; Fadeev, Berengut, Flambaum 2021, Table 1
# Superseded input: both values below rest on K_alpha = -0.82e4, since revised (arXiv:2407.17300, 2611.21807).
# Sign and size are not established. The arithmetic of N6 is kept as a record.
TH_KALPHA = -0.82e4             # d ln f / d ln alpha, same table
TH_SR_RATIO = (4.707072615078, 5e-12)   # f(229mTh)/f(87Sr), Zhang et al. 2024, Nature 633, arXiv:2406.18719
# Read in the paper (2026-12-07): "4.707 072 615 078(5) nu_Sr for 229Th nuclei embedded in a CaF2 host crystal at
# 150(1) K. Systematic uncertainty of this frequency ratio will be explored in future studies." So 1.06e-12 is not
# a full uncertainty; N6's "about 2.4 years" assumes the systematics of a repeat stay at or below it.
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



# --- N7: a free oscillating field cannot carry a shift since recombination (2026-12-07) -----------------------
# PLAN step 4, first case. Expected outcome, written before computing: a free massive field that oscillates
# after recombination dilutes like a^(-3/2), so a shift at recombination leaves an amplitude today whose drift
# the clocks see; the window should close. Model: ln(v/Lambda_QCD) = d * phi, phi free with mass m, oscillating
# since before recombination (m > H_rec), amplitude proportional to a^(-3/2) (WKB). The type of model is known
# (ultralight scalar searches); this is only the calculation for our ratio, and no search was made for it.
# Three regimes, with the drift bound of N5 (1.04e-16 per year):
#   (a) m > H_rec, oscillating since before recombination: Delta < drift/m * ((1+z)^1.5 + 1), at most 2.3e-6
#       (at m = H_rec); computed exactly below. Valid while the period exceeds the span of the clock data
#       (m below about 0.1 per year); faster fields need oscillation searches, not drift bounds.
#   (b) H0 < m < H_rec, frozen at recombination, oscillating later from z_osc with H(z_osc) = m: in the matter
#       era drift today ~ m Delta (1+z_osc)^-1.5 = H0 sqrt(Omega_m) Delta, so Delta < 2.7e-6 (an estimate).
#   (c) m < H0, still rolling: drift ~ Delta / age, so Delta < ~1.4e-6 (an estimate).
# So a free field cannot carry a shift since recombination above about 3e-6. A shift of order 1e-2, the
# level CMB data test, needs a field whose motion stops, faster than Hubble friction stops it; N4 prices
# such a field. The expectation holds.
H0_PER_YEAR = 67.4 / 977.8e9          # 67.4 km/s/Mpc in 1/yr (1 km/s/Mpc = 1/(977.8 Gyr)); Planck 2018
OMEGA_M, OMEGA_R, Z_REC = 0.315, 9.1e-5, 1100.0


def n7_h_rec():
    zp = 1 + Z_REC
    return H0_PER_YEAR * math.sqrt(OMEGA_M * zp ** 3 + OMEGA_R * zp ** 4)


def n7_max_shift(drift_bound, m_per_year):
    """Largest shift Delta of ln(v/Lambda) between recombination and today for a field of mass m (1/yr),
    given a bound on today's drift amplitude: Delta <= A_rec + A_0 = A_0 ((1+z)^1.5 + 1), drift = m A_0."""
    return drift_bound / m_per_year * ((1 + Z_REC) ** 1.5 + 1)



# --- N8: what a field whose motion stops must do (2026-12-07) ------------------------------------------------
# PLAN step 4, second case. If after recombination the field's amplitude falls as a^(-p) and it moves today at
# angular frequency omega_0, a shift Delta since recombination leaves a drift today of about
# omega_0 * Delta * (1+z_rec)^(-p). So
#     Delta < drift_bound * (1+z_rec)^p / omega_0.
# (A bound on the amplitude of the drift: an oscillating field measured near a turning point shows less, so
# the bound holds up to the phase today, as N7's does.)
# A shift of 1e-2 with motion today on the Hubble time (omega_0 = H0) needs p >= 1.26: the amplitude must fall
# faster than a^(-1.26) while the motion slows to the Hubble rate.
# - The free field (N7) has p = 3/2 but omega_0 = m >= H_rec: fails.
# - The attractor of Damour and Nordtvedt 1993 (imported: in the matter era, (2/3) phi'' + phi' = -beta phi in
#   e-folds, the phi'^2 term neglected) has roots r = -3/4 +- i (3/4) sqrt(8 beta/3 - 1) for beta > 3/8:
#   p = 3/4 and omega_0 = (3/4) sqrt(8 beta/3 - 1) H0. With beta = 1, Delta < 3.0e-4: fails for 1e-2 too.
# This bound is general for linear damped motion. A shift of order 1e-2 needs damping faster than Hubble
# friction and faster than the attractor, which means energy leaving the field (decay into radiation or
# particles). No such model is in the repository. Expected outcome, written before computing (in the PLAN entry
# of step 4): a field whose motion stops would be priced by N4. Found instead: the attractor does not stop it
# fast enough, so the price is a new dissipation channel, not only a tuned coupling.

def n8_required_decay_index(delta, drift_bound, omega0=None):
    omega0 = H0_PER_YEAR if omega0 is None else omega0
    return math.log(delta * omega0 / drift_bound) / math.log(1 + Z_REC)


def n8_max_shift(drift_bound, p, omega0):
    return drift_bound * (1 + Z_REC) ** p / omega0


def n8_attractor_roots():
    r, beta = sp.symbols("r beta", positive=True)
    roots = sp.solve(sp.Rational(2, 3) * r ** 2 + r + beta, r)
    b = sp.Rational(1)                                            # beta = 1 > 3/8: damped oscillation
    re = {sp.simplify(sp.re(x.subs(beta, b))) for x in roots}
    im = {sp.simplify(abs(sp.im(x.subs(beta, b)))) for x in roots}
    assert re == {sp.Rational(-3, 4)}
    assert im == {sp.sqrt(15) / 4}                                # (3/4) sqrt(8/3 - 1)
    return True



# --- N9: a field that decays (2026-12-07) --------------------------------------------------------------------
# PLAN step 4, third case, after N8. A free oscillating field (m >= H_rec) that also decays at rate Gamma has
# amplitude A_rec (a_rec/a)^(3/2) exp(-Gamma (t - t_rec)/2). A shift Delta ~ A_rec since recombination is then
# compatible with today's drift bound if
#     Gamma > 2/(t0 - t_rec) * ln(m Delta / (drift (1+z_rec)^1.5)),
# and the field must still be there at recombination, Gamma < ~1/t_rec. For Delta = 1e-2 at m = H_rec the
# lifetime must lie between about 3.7e5 years and 8.2e8 years; the quasar epoch (z = 2 to 4.2) then sees at most
# 1.4e-6, below its bound of 5.3e-6. An estimate: flat Lambda-CDM ages, no back-reaction of the field on the
# expansion, and the decay products not checked (their energy depends on the coupling d of the field to
# ln(v/Lambda_QCD), which N2 bounds only in combination with the universal coupling, N4). No expected outcome
# was written beforehand; PLAN.md only named the question. The window exists; the products are the open part.

def _age(z):
    from scipy.integrate import quad
    ol = 1 - OMEGA_M - OMEGA_R
    h = lambda x: H0_PER_YEAR * math.sqrt(OMEGA_M * (1 + x) ** 3 + OMEGA_R * (1 + x) ** 4 + ol)
    return quad(lambda x: 1 / ((1 + x) * h(x)), z, math.inf, limit=200)[0]


def n9_lifetime_window(delta=1e-2, m=None, drift_bound=None):
    m = n7_h_rec() if m is None else m
    if drift_bound is None:
        drift_bound = [r for r in n5_epochs() if "drift" in r[0]][0][2]
    t0, trec = _age(0.0), _age(Z_REC)
    gamma_min = 2 / (t0 - trec) * math.log(m * delta / (drift_bound * (1 + Z_REC) ** 1.5))
    return trec, 1 / gamma_min                                   # (shortest, longest) lifetime in years


def n9_amplitude_at(z, delta=1e-2):
    t0, trec = _age(0.0), _age(Z_REC)
    _, tau_max = n9_lifetime_window(delta)
    return delta * ((1 + z) / (1 + Z_REC)) ** 1.5 * math.exp(-(_age(z) - trec) / tau_max / 2)



# --- N10: the decay products of N9's field (2026-12-07) ------------------------------------------------------
# The oscillating field of N9 behaves as matter until it decays after recombination, into something
# invisible. Poulin, Serpico and Lesgourgues 2016 (arXiv:1606.02073, abstract and sec. 4.1 read): "no more than
# 3.8 % of the DM could have decayed in the time between recombination and today" (Planck TT,TE,EE, 95 % CL,
# decay rates 0.3 to 1e3 per Gyr, which covers N9's window except its shortest end). With
# ln(v/Lambda_QCD) = d phi / M_Pl (reduced Planck mass), a shift Delta needs phi_rec = Delta M_Pl / d, and the
# field's energy at recombination is rho_phi = m^2 phi_rec^2 / 2 against rho_tot = 3 H_rec^2 M_Pl^2. As a
# fraction of the dark matter (64 % of the total at z = 1100; Omega_b = 0.0493, Planck 2018):
#     f = (m/H_rec)^2 Delta^2 / (6 d^2 * 0.64) < 0.038   =>   d > 0.026 (m/H_rec) for Delta = 1e-2.
# Then N4 (with DD's d_q = sqrt2 Delta/Delta_phi = sqrt2 d) requires the universal coupling to cancel to 2.0e-8 or better.
# So the full price of a percent-level shift since recombination is: a field with lifetime 0.37 Myr to
# 0.8 Gyr (N9), coupled with d > 0.026 (N10), whose universal coupling cancels to about 2e-8 (N4).
# Noted 2026-12-25: necessary, not sufficient; free fall toward the Sun excludes it (n4_solar_source).
# No expected outcome was written beforehand.
OMEGA_B = 0.0493
DCDM_FRACTION_MAX = 0.038           # Poulin, Serpico, Lesgourgues 2016, 95 % CL, CMB only


def n10_min_coupling(delta=1e-2, m_over_hrec=1.0):
    zp = 1 + Z_REC
    om_rec = OMEGA_M * zp ** 3 / (OMEGA_M * zp ** 3 + OMEGA_R * zp ** 4)
    dm_share = om_rec * (OMEGA_M - OMEGA_B) / OMEGA_M
    return delta * m_over_hrec / math.sqrt(6 * dm_share * DCDM_FRACTION_MAX)



# --- N11: can a known kind of field decay that fast? (2026-12-07) --------------------------------------------
# PLAN after N10. A field coupled with gravitational strength decays at about Gamma = m^3 / (64 pi M_Pl^2)
# (order of magnitude, d = 1, reduced Planck mass; the standard estimate for a modulus, imported). N9 needs
# Gamma/m from 7.7e-4 (m = H_rec, 3.4e-29 eV) down to 2.8e-8 (m = 0.1 per year, 2.1e-24 eV). The
# gravitational rate falls short by 97 to 111 orders of magnitude. So the field of N9 and N10 cannot be a
# dilaton or a modulus that decays through gravity. It needs a decay into a hidden sector, with a coupling
# that is not suppressed by M_Pl, and that decay must be invisible (the 3.8 % bound of N10 assumes it). No
# expected outcome was written beforehand.
HBAR_EV_YEAR = 6.582e-16 / 3.156e7        # hbar in eV * year
M_PL_REDUCED_EV = 2.435e27


def n11_shortfall_decades(m_per_year, delta=1e-2):
    drift = [r for r in n5_epochs() if "drift" in r[0]][0][2]
    t0, trec = _age(0.0), _age(Z_REC)
    gamma_needed = 2 / (t0 - trec) * math.log(m_per_year * delta / (drift * (1 + Z_REC) ** 1.5))
    m_ev = m_per_year * HBAR_EV_YEAR
    planck_ratio = (m_ev / M_PL_REDUCED_EV) ** 2 / (64 * math.pi)
    return math.log10(gamma_needed / m_per_year / planck_ratio)


ALL = [n1_mapping, n8_attractor_roots]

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
    print("   %-55s %-22s < %.1e" % ("methanol, z = 0.89 (one sight line)", "total shift", methanol_bound()))
    print("   %-55s %-22s < %.1e" % ("Oklo 149Sm, 1.8 Gyr (u, d only, no-shift solution)", "net change", oklo_bound()))
    print("N6 Th/Sr precision %.2e; one-year repeat: < %.1e /yr (alpha fixed); alpha floor %.1e /yr" % (
        n6_ratio_precision(), n6_drift_bound(n6_ratio_precision(), 1.0), n6_alpha_floor()))
    for dphi in (1.0, 0.1):
        g, c = n4_tuning(0.02, dphi)
        print("N4 Delta = 0.02, Delta_phi = %.1f: |d_g*| < %.1e, cancellation to %.1e" % (dphi, g, c))
    s = n4_solar_source()
    print("N4 toward the Sun: Q_Sun = %.4f, Q_Earth = %.4f, difference %+.4f (compositions assumed)" % (
        s["charges"]["Sun"], s["charges"]["Earth"], s["dq_sun_earth"]))
    for name, t in s["tests"].items():
        print("   %-10s eta = %+.2e, %.1e times the limit, shift per unit excursion < %.1e" % (
            name, t["eta"], t["ratio"], t["beta_max"]))
    print("   shift per unit excursion < %.1e (single limits), < %.1e (joint fit); decaying field with N10: < %.1e" % (
        s["beta_hard"], s["beta_joint"], s["decaying_shift_max"]))
