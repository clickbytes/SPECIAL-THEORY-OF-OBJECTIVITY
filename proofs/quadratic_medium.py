"""Proposition QM (row N12 of docs/theory.md, the two notes of 2026-12-25): what cosmic matter and the
electron-positron plasma do to the quadratically coupled field of proofs/quadratic_field.py.

Model. F = 1 + C phi^2 / M^2, u = ln(v / Lambda_QCD) = C phi^2 / (2 M^2), V = m^2 phi^2 / 2, M the reduced
Planck mass, hbar = c = 1, homogeneous field, flat LCDM. Matter of kind X with mass m_X(u) and
d ln(m_X / M) / du = q_X = c + f_X, c = d ln(Lambda_QCD / M) / du, f_X = d ln(m_X / Lambda_QCD) / du, gives
        phi'' + 3 H phi' + [m^2 + C sum q_X (rho_X - 3 p_X) / M^2] phi = 0 .
For dust, C sum q_X rho_X / M^2 = 3 C H0^2 sum q_X Omega_X / a^3.

Assumptions and domain: C > 0; the field is frozen before the matter term acts; alpha fixed; the electrons'
share of the matter mass and neutrino masses are neglected; three massless neutrinos with instantaneous
decoupling; entropy conserved; the vacuum-energy mass of a field coupled to v is assumed cancelled; c = 2/7
is the one-loop Higgs-portal value below the charm mass. Not included: the field's own effect on H,
perturbations, thresholds other than e+- annihilation, a nucleosynthesis network, the CMB visibility average.
This weakens agreement at nucleosynthesis and excludes nothing.

Numerics: RK4 in ln a until m_eff / H > 30, then the adiabatic invariant a^3 omega envelope^2. The
annihilation run ignores the bare mass and the baryon term; values at recombination come from the separate
run after it.

Sources. H0, Omega_m, Omega_r, z_rec, the drift bound (N5) from core_numbers; hbar, the year, Omega_Lambda
and the free field's mass window from quadratic_field; Omega_b = 0.0493 (Planck 2018) from core_numbers.

Values NOT opened at source (typed in):
  SIGMA_UD_MEV = 45 (Gasser, Leutwyler, Sainio 1991; from memory) and M_NUCLEON_MEV = 938.9;
  SIGMA_STRANGE, the two FLAG 2024 pairs (arXiv:2411.04268, Eqs. 444 to 447), read in part in EUREKA R464;
  BBN_LOW, BBN_HIGH: Feng et al., arXiv:2609.18168, as quoted in docs/discharge-literature.md (L17);
  the interval's confidence level is not stated there and it is read as 1 sigma (assumption);
  M_E_MEV (CODATA 2018), T_NU_DEC_MEV = 2, freeze-out at 1 MeV, deuterium bottleneck at 0.07 MeV (textbook
  values, from memory).

  SHARE_MAX = 0.0085 of all matter: Baryakhtar, Simon, Weiner, arXiv:2405.10358, 1.01 % of cold dark matter at
  1e-29 eV (95 %, Planck 2018 with SDSS BAO, early electron mass free), read in EUREKA R490 and R495, not here;
  held constant above 1e-29 eV (extrapolation). Planck alone gives about 0.0127.

EUREKA record: R463, R466, R469, R471 (first derivations and reviews), R486 (the program this module is
adapted from), R489 (its review), R493 (this adaptation).
Pure Python. Masses in eV unless said otherwise. Run: python3 proofs/quadratic_medium.py
"""
import os
import sys
from bisect import bisect_left
from functools import lru_cache
from math import asin, cos, exp, log, pi, sin, sqrt

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core_numbers as cn  # noqa: E402
import quadratic_field as qf  # noqa: E402

# ---- cosmology and bounds: imported ---------------------------------------------------------------------
H0_EV = qf.m_ev(cn.H0_PER_YEAR)
OMEGA_M, OMEGA_R, OMEGA_L = cn.OMEGA_M, cn.OMEGA_R, qf.OMEGA_L
OMEGA_B, OMEGA_DM = cn.OMEGA_B, cn.OMEGA_M - cn.OMEGA_B
Z_REC = cn.Z_REC
U_FROZEN = 0.01                                 # the 1 % shift of row N12
M_LOW, M_HIGH = qf.window(qf.XI_FREE, U_FROZEN)  # row N12 window of the free field: 7.4e-30 to 5.08e-29
MASSES = (M_LOW, 2e-29, M_HIGH)

# ---- particle physics -----------------------------------------------------------------------------------
SIGMA_UD_MEV = 45.0     # pion-nucleon sigma term (Gasser, Leutwyler, Sainio 1991; quoted from memory)
M_NUCLEON_MEV = 938.9
SIGMA_STRANGE = ((42.2, 44.9), (60.9, 41.0))   # (sigma_piN, sigma_s) in MeV, FLAG 2+1 and 2+1+1
M_E_MEV = 0.51099895    # CODATA 2018
T_NU_DEC_MEV = 2.0      # instantaneous neutrino decoupling (assumption)

# ---- nucleosynthesis window -----------------------------------------------------------------------------
BBN_LOW, BBN_HIGH = -0.0048, 0.0086             # He + D, Feng et al. arXiv:2609.18168 as quoted by STO (L17)
T_FREEZE_MEV, T_DEUTERIUM_MEV = 1.0, 0.07       # n/p freeze-out and deuterium bottleneck (textbook values)


def baryon_weight(sigma_mev=SIGMA_UD_MEV):
    """f = d ln(m_N / Lambda_QCD) / du from the light-quark sigma term(s) of a free nucleon.
    The default counts u and d only. Pass sigma_piN + sigma_s for the strange quark. Nuclear binding omitted."""
    return sigma_mev / M_NUCLEON_MEV


def strange_weights():
    """f with the strange quark, the two FLAG cases: about 0.093 and 0.109."""
    return tuple(baryon_weight(ud + s) for ud, s in SIGMA_STRANGE)


def portal_charge():
    """c = d ln(Lambda_QCD / M) / du for a Higgs portal with M fixed. Below the charm mass three heavy quarks
    give Lambda ~ v^(2/9) (one loop), so u = (7/9) ln v and c = (2/9) / (7/9) = 2/7."""
    dln_lambda = 3 * (2.0 / 27.0)
    return dln_lambda / (1.0 - dln_lambda)


def matter_coupling(c, C, f=None, dark=False):
    """K = C sum q_X Omega_X. Baryons: q = c + f. Dark matter: q = 0, or q = c if dark=True (assumption:
    its mass in units of Lambda_QCD does not move otherwise). Electrons' mass share is neglected."""
    f = baryon_weight() if f is None else f
    return C * ((c + f) * OMEGA_B + (c * OMEGA_DM if dark else 0.0))


def _e2(a):
    return OMEGA_M / a**3 + OMEGA_R / a**4 + OMEGA_L


def _rk4(rhs, t, y, p, h):
    a1 = rhs(t, y, p)
    a2 = rhs(t + h / 2, y + h / 2 * a1[0], p + h / 2 * a1[1])
    a3 = rhs(t + h / 2, y + h / 2 * a2[0], p + h / 2 * a2[1])
    a4 = rhs(t + h, y + h * a3[0], p + h * a3[1])
    return (y + h / 6 * (a1[0] + 2 * a2[0] + 2 * a3[0] + a4[0]),
            p + h / 6 * (a1[1] + 2 * a2[1] + 2 * a3[1] + a4[1]))


@lru_cache(maxsize=None)
def evolve(mass, K):
    """Start frozen at a = 1e-7 with phi = 1, after e+- annihilation. RK4 in ln a until m_eff / H > 30, then
    the adiabatic invariant a^3 omega envelope^2 = const to today.
    Returns (u(z = 1100) / u_ini, envelope of u today / u_ini)."""
    M2, k = (mass / H0_EV)**2, 3.0 * K

    def rhs(N, y, p):
        a = exp(N)
        e2 = _e2(a)
        dlnH = -(3 * OMEGA_M / a**3 + 4 * OMEGA_R / a**4) / (2 * e2)
        return p, -(3 + dlnH) * p - (M2 + k / a**3) / e2 * y

    N, y, p = log(1e-7), 1.0, 0.0
    N_rec, u_rec = -log(1 + Z_REC), None
    while True:
        a = exp(N)
        ratio = sqrt(abs(M2 + k / a**3) / _e2(a))
        if u_rec is None and N >= N_rec - 1e-12:
            u_rec = y * y
        if ratio > 30 and u_rec is not None:
            break
        if N > -1e-12:
            raise ValueError("field never starts to oscillate")
        h = min(0.01, 0.06 / max(ratio, 1e-9))
        if u_rec is None:
            h = min(h, N_rec - N)
        y, p = _rk4(rhs, N, y, p, h)
        N += h

    def omega(a):       # frequency of chi = a^(3/2) phi, in units of H0
        return sqrt(M2 + k / a**3 - 2.25 * (OMEGA_L - OMEGA_R / (3 * a**4)))

    a = exp(N)
    quad = y * y + ((p + 1.5 * y) * sqrt(_e2(a)) / omega(a))**2
    return u_rec, quad * a**3 * omega(a) / omega(1.0)


def envelope_lowering(mass, K):
    """1 - (today's envelope with matter) / (free field), same frozen value. Negative if raised."""
    return 1.0 - evolve(mass, K)[1] / evolve(mass, 0.0)[1]


def lower_edge(K, u_frozen=U_FROZEN):
    """Mass at which the drift amplitude m * u_envelope today equals the N5 bound (bisection).
    The drift falls with the mass, so masses below this one are excluded."""
    def ratio(m):
        return qf.m_per_year(m) * u_frozen * evolve(m, K)[1] / cn.drift_bound()
    lo, hi = 2e-30, 2e-29
    for _ in range(30):
        mid = sqrt(lo * hi)
        lo, hi = (mid, hi) if ratio(mid) > 1 else (lo, mid)
    return sqrt(lo * hi)


# ---- electron-positron annihilation ---------------------------------------------------------------------

def _fermion(x):
    """(rho / T^4, (rho - 3p) / T^4) per degree of freedom of an ideal Fermi gas, x = m / T, mu = 0."""
    h = 0.08
    rho = trace = 0.0
    for j in range(1, 500):
        y = j * h
        E = sqrt(y * y + x * x)
        w = y * y / (exp(min(E, 600.0)) + 1.0) * h / (2 * pi * pi)
        rho += w * E
        trace += w * x * x / E
    return rho, trace


@lru_cache(maxsize=None)
def plasma(n=1200):
    """Table of (N = ln a, T in MeV, Sigma_e) from 30 MeV to 5 keV, Sigma_e = (rho - 3p)_e / rho_total.
    Entropy is conserved: of photons, e+- and neutrinos above T_NU_DEC, of photons and e+- below it.
    Three massless neutrino families; after decoupling T_nu ~ 1 / a."""
    T_hi, T_lo = 30.0, 0.005
    rho_nu_1 = 6 * _fermion(0.0)[0]
    rows, N, prev, nu_dec = [], 0.0, None, None
    for i in range(n + 1):
        T = T_hi * (T_lo / T_hi)**(i / n)
        re, te = _fermion(M_E_MEV / T)
        rho_g = pi * pi / 15
        rho = rho_g + 4 * re
        s = 4 * rho_g / 3 + 4 * (4 * re - te) / 3       # s / T^3
        coupled = T > T_NU_DEC_MEV
        if coupled:
            s += rho_nu_1 * 4 / 3
        if prev is not None:
            T0, s0, coupled0 = prev
            if coupled0 and not coupled:                # drop the neutrino entropy from the previous point
                s0 -= rho_nu_1 * 4 / 3
            N -= log(s * T**3 / (s0 * T0**3)) / 3
        if coupled:
            rho_nu, nu_dec = rho_nu_1, None
        else:
            if nu_dec is None:
                nu_dec = N + log(T)
            rho_nu = rho_nu_1 * (exp(nu_dec - N) / T)**4
        rows.append((N, T, 4 * te / (rho + rho_nu)))
        prev = (T, s, coupled)
    return tuple(rows)


def annihilation_ratio(c, C, temperatures_mev):
    """u(T) / u(after annihilation) at each temperature. Electrons have q_e = 1 + c. Solves
    phi_NN + (1 + Sigma_e / 2) phi_N + 3 C q_e Sigma_e phi = 0 (bare mass negligible, field at rest before)."""
    rows = plasma()
    Ns = [r[0] for r in rows]

    def sigma(N):
        i = min(max(bisect_left(Ns, N), 1), len(Ns) - 1)
        w = min(max((N - Ns[i - 1]) / (Ns[i] - Ns[i - 1]), 0.0), 1.0)
        return rows[i - 1][2] + w * (rows[i][2] - rows[i - 1][2])

    def rhs(N, y, p):
        s = sigma(N)
        return p, -(1 + s / 2) * p - 3 * C * (1 + c) * s * y

    def N_of_T(T):
        for (N0, T0, _), (N1, T1, _) in zip(rows, rows[1:]):
            if T0 >= T >= T1:
                return N0 + (N1 - N0) * log(T0 / T) / log(T0 / T1)
        raise ValueError(T)

    targets = sorted((N_of_T(T), i) for i, T in enumerate(temperatures_mev))
    N, y, p = Ns[0], 1.0, 0.0
    at = [0.0] * len(temperatures_mev)
    for stop, i in targets + [(Ns[-1], None)]:
        steps = int((stop - N) / 0.01) + 1
        h = (stop - N) / steps
        for _ in range(steps):
            y, p = _rk4(rhs, N, y, p, h)
            N += h
        if i is not None:
            at[i] = y * y
    final = (y + p)**2          # phi_N decays as exp(-N) once the source is gone
    return [u / final for u in at]


def window_sigma(shift):
    """Distance of a shift from the middle of the BBN interval, the interval read as 1 sigma (assumption:
    its confidence level is not stated; this reading is the one that reproduces 1.2 sigma for 1 %)."""
    return (shift - (BBN_LOW + BBN_HIGH) / 2) / ((BBN_HIGH - BBN_LOW) / 2)


def bbn_tension(mass, c=0.0, C=0.25):
    """Sigmas at (deuterium, freeze-out) when u(z = 1100) = 1 % for this bare mass."""
    a = evolve(mass, matter_coupling(c, C))[0]
    r = annihilation_ratio(c, C, (T_DEUTERIUM_MEV, T_FREEZE_MEV))
    return tuple(window_sigma(U_FROZEN * x / a) for x in r)


# ---- the local tests today, at the least coupling the matter share allows ---------------------------------
SHARE_MAX = 0.0085


def share(mass, C, c, u_frozen=U_FROZEN):
    """Omega_phi / Omega_m today, with the mass induced by baryons in the history (dark matter uncoupled)."""
    return (mass / H0_EV)**2 * evolve(mass, matter_coupling(c, C))[1] * u_frozen / (3 * C * OMEGA_M)


def least_coupling(mass, c, share_max=SHARE_MAX, u_frozen=U_FROZEN):
    """Least C with share <= share_max (bisection; the share falls as C grows)."""
    lo, hi = 1e-3, 30.0
    for _ in range(28):
        mid = sqrt(lo * hi)
        lo, hi = (mid, hi) if share(mass, mid, c, u_frozen) > share_max else (lo, mid)
    return sqrt(lo * hi)


def passing_phases(mass, C, c, u_frozen=U_FROZEN, n=2000):
    """(share of phases today that pass MICROSCOPE and the clock bound N5, largest drift / N5 after free fall).
    phi = envelope * cos(theta). Free fall: (C phi / M)^2 <= D / (2 (c + Q_Earth)), D from N2. The share of
    phases states ignorance of theta; it is not a probability. Some phases always pass: u and du/dt vanish
    together near a zero of the field."""
    top = u_frozen * evolve(mass, matter_coupling(c, C))[1]             # envelope of u today
    beta2 = cn.n2_bound_on_Dq()[0] / (2 * (c + cn.solar_charges()["Earth"]))
    y = beta2 / (2 * C * top)                                            # cos^2(theta) <= y
    half = pi / 2 if y >= 1 else asin(sqrt(y))
    w, h0 = qf.m_per_year(mass), cn.H0_PER_YEAR
    passed, worst = 0, 0.0
    for i in range(n):
        th = pi / 2 - half + 2 * half * (i + 0.5) / n
        drift = 2 * top * cos(th) * (w * sin(th) + 1.5 * h0 * cos(th)) / cn.drift_bound()
        worst = max(worst, abs(drift))
        passed += abs(drift) <= 1
    return passed / n * 2 * half / pi, worst


def safe_shift(mass, c):
    """Largest frozen shift at which every phase passes free fall, at the least coupling (bisection)."""
    lo, hi = 1e-5, 0.03
    for _ in range(16):
        mid = sqrt(lo * hi)
        ok = passing_phases(mass, least_coupling(mass, c, u_frozen=mid), c, mid, 50)[0] >= 1
        lo, hi = (mid, hi) if ok else (lo, mid)
    return lo


def least_bbn_shift(C, c=0.0, points=13):
    """Smallest u between 1 and 0.07 MeV for a frozen value of 1 % afterwards."""
    ts = [T_FREEZE_MEV * (T_DEUTERIUM_MEV / T_FREEZE_MEV)**(i / (points - 1)) for i in range(points)]
    return U_FROZEN * min(annihilation_ratio(c, C, ts))


def local_tests():
    """The third note of row N12: for c = 0 and 2/7, least C, passing phases, drift and safe shift per mass."""
    out = {}
    for c in (0.0, portal_charge()):
        Cs = [least_coupling(m, c) for m in MASSES]
        out[c] = {"C": Cs, "passing": [passing_phases(m, C, c) for m, C in zip(MASSES, Cs)],
                  "safe": [safe_shift(m, c) for m in MASSES]}
    return out


def report():
    """All numbers of the two notes."""
    out = {"f": baryon_weight(), "f_strange": strange_weights(), "c_portal": portal_charge()}
    cases = (("c0_025", 0.0, 0.25), ("portal_025", portal_charge(), 0.25), ("portal_1", portal_charge(), 1.0))
    for key, c, C in cases:
        K = matter_coupling(c, C)
        out[key] = [envelope_lowering(m, K) for m in MASSES]
        out["edge_" + key] = lower_edge(K)
        out["strange_" + key] = [[envelope_lowering(m, matter_coupling(c, C, f=f)) for m in MASSES]
                                 for f in strange_weights()]
    out["edge_free"] = lower_edge(0.0)
    out["dark_025"] = [envelope_lowering(m, matter_coupling(portal_charge(), 0.25, dark=True)) for m in MASSES]
    out["bbn_ratio"] = annihilation_ratio(0.0, 0.25, (T_DEUTERIUM_MEV, T_FREEZE_MEV))
    out["u_rec"] = [evolve(m, matter_coupling(0.0, 0.25))[0] for m in (M_LOW, M_HIGH)]
    out["sigma_frozen"] = window_sigma(U_FROZEN)
    out["sigma_low"] = bbn_tension(M_LOW)
    out["sigma_high"] = bbn_tension(M_HIGH)
    return out


if __name__ == "__main__":
    for name, value in report().items():
        print(name, value)
    for c, row in local_tests().items():
        print("local tests, c = %.3f" % c, row)
    print("least shift during nucleosynthesis, c = 0:", [least_bbn_shift(least_coupling(m, 0.0)) for m in MASSES])
