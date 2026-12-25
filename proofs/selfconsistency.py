"""A derivation of our own: self-consistent sequestered histories with dust.

Under sequestering (closure.py, C1) the residual constant must equal kappa <T> / 4 averaged over the very
history it shapes. For pressureless matter T = -rho, so Lambda = -kappa <rho> / 4 < 0, and with rho a^3 = C
the average is <rho> = C t_c / integral a^3 dt over the whole history (bang to crunch, duration t_c).
Write x = |Lambda| / (kappa <rho> / 4); a self-consistent history has x = 1.

H1  Flat space, dust and Lambda < 0: a^3 = (kappa C / |Lambda|) sin^2(omega t), omega = (3/2) sqrt(|Lambda|/3).
    Then <rho> = 2 |Lambda| / kappa and x = 2 for every Lambda. No flat dust history is self-consistent.
    (Lambda = 0 has an infinite history, where the average is not defined.)
H2  Closed space (k = +1), dust, Lambda = 0 (the cycloid): x = 0, also inconsistent.
H3  Closed space, dust and Lambda < 0: x runs continuously from 0 (Lambda -> 0) to 2 (curvature
    negligible), so a self-consistent history exists. Normalising the turnaround to a = 1, with
    u = |Lambda|/3 in units of the curvature term k/a_max^2, it is found numerically below.
PRIOR ART: closed self-consistent histories for one fluid of constant w were computed by P. P. Avelino,
"Vacuum energy sequestering and cosmic dynamics", arXiv:1410.4555 (2014), read in full on 2026-12-07; his
Fig. 5 plots (Lambda/3)/(-k/a_max^2) against w with the analytic limits 3 (w -> -1/3) and -2/3 (w -> 1).
`avelino_ratio(w)` below reproduces that curve as a gate; H3 is his result at w = 0. What is ours is only H1
(the exact flat value x = 2, which he does not state for closed-only models) and the reading through P2.
So with DeltaLambda = 0 (global sequestering + dust), **space must be closed**, and at the moment of maximum
expansion the vacuum term and the curvature term stand in a fixed ratio u*. Radiation, a transient dark
energy and inflation are not included; the statement is about the simplest history only.
"""
import math

import sympy as sp
from scipy.integrate import quad
from scipy.optimize import brentq


def h1_flat_dust_is_inconsistent():
    t, C, kappa, L = sp.symbols("t C kappa L", positive=True)       # L = |Lambda|
    w = sp.Rational(3, 2) * sp.sqrt(L / 3)
    a3 = kappa * C / L * sp.sin(w * t) ** 2
    H = sp.diff(a3, t) / (3 * a3)                                     # H = (1/3) d ln a^3 / dt
    friedmann = H ** 2 - (kappa * C / (3 * a3) - L / 3)
    assert sp.simplify(sp.trigsimp(friedmann.rewrite(sp.cos))) == 0
    tc = sp.pi / w
    I = sp.integrate(a3, (t, 0, tc))
    rho_avg = C * tc / I
    x = L / (kappa * rho_avg / 4)
    assert sp.simplify(x - 2) == 0
    return True


def _closed_history(u):
    """Turnaround at a = 1, k = 1, Lambda = -3u. Returns (t_c, integral a^3 dt, kappa C)."""
    kC = 3 * (1 + u)                                                  # H(1) = 0
    def H2(a):
        return kC / (3 * a ** 3) - 1 / a ** 2 - u
    # substitute a = sin^2(th) to soften both ends: da = 2 sin cos dth
    def dt(th):
        a = math.sin(th) ** 2
        h2 = H2(a)
        return 2 * math.sin(th) * math.cos(th) / (a * math.sqrt(max(h2, 1e-300)))
    half_t = quad(dt, 0, math.pi / 2, limit=400)[0]
    half_I = quad(lambda th: math.sin(th) ** 6 * dt(th), 0, math.pi / 2, limit=400)[0]
    return 2 * half_t, 2 * half_I, kC


def x_of_u(u):
    tc, I, kC = _closed_history(u)
    rho_avg_k = kC * tc / I                                            # kappa <rho>
    return (3 * u) / (rho_avg_k / 4)


def h2_cycloid():
    return x_of_u(1e-9)


def h3_selfconsistent_u():
    return brentq(lambda u: x_of_u(u) - 1.0, 1e-3, 1e3, xtol=1e-10)


ALL = [h1_flat_dust_is_inconsistent]

if __name__ == "__main__":
    print("H1 flat dust: x = 2 for every Lambda:", h1_flat_dust_is_inconsistent())
    print("H2 closed dust, Lambda -> 0: x = %.2e" % h2_cycloid())
    for u in (0.01, 0.1, 1, 10, 100):
        print("   u = %-6g x = %.4f" % (u, x_of_u(u)))
    us = h3_selfconsistent_u()
    print("H3 self-consistent closed history: u* = |Lambda|/3 / (k/a_max^2) = %.4f" % us)


# --- Gate against Avelino 2014 (arXiv:1410.4555, read in full 2026-12-07) -------------------------------
# Closed universe, one fluid rho = C a^-3(1+w), Lambda = <T>/4 with T = (3w - 1) rho (units kappa = 1).
# Turnaround a = 1, k = 1, l = Lambda/3 (signed): kappa C = 3 (1 - l).  Avelino's Fig. 5 plots
# (Lambda/3) / (-k/a_max^2) = -l, with the analytic limits 3 (w -> -1/3+) and -2/3 (w -> 1-), and l = 0 at w = 1/3.

def _fluid_residual(l, w):
    kC = 3 * (1 - l)
    def H2(a):
        return kC / 3 * a ** (-3 * (1 + w)) + l - 1 / a ** 2
    def dt(th):
        a = math.sin(th) ** 2
        return 2 * math.sin(th) * math.cos(th) / (a * math.sqrt(max(H2(a), 1e-300)))
    I3 = quad(lambda th: math.sin(th) ** 6 * dt(th), 0, math.pi / 2, limit=400)[0]
    # <kappa rho> = int kappa rho a^3 dt / int a^3 dt, with kappa rho a^3 = kC a^(-3w) and a = sin^2(th)
    rho_avg = quad(lambda th: kC * math.sin(th) ** (-6 * w) * dt(th), 0, math.pi / 2, limit=400)[0] / I3
    return 3 * l - (3 * w - 1) / 4 * rho_avg


def avelino_ratio(w):
    """-l = (Lambda/3)/(-k/a_max^2) for the self-consistent closed history of a fluid with constant w."""
    if abs(w - 1 / 3) < 1e-12:
        return 0.0
    lo, hi = (-50.0, -1e-9) if w < 1 / 3 else (1e-9, 0.999)
    return -brentq(lambda l: _fluid_residual(l, w), lo, hi, xtol=1e-12)


# --- Step 1 of the next plan: dust + radiation (2026-12-07) ----------------------------------------------
# Closed, turnaround a = 1, k = 1, l = Lambda/3 (signed). Radiation has T = 0, so it does not enter <T>,
# but it changes the history (and with it the 4-volume). r = rho_rad/rho_dust at turnaround = a_eq/a_max.

def _dust_rad_residual(l, r):
    # kappa(rho_d + rho_r)(1)/3 = 1 - l, with rho_r(1) = r rho_d(1)
    kd = 3 * (1 - l) / (1 + r)                       # kappa rho_d(1); kappa rho_r(1) = r kd
    def H2(a):
        return kd / 3 * (a ** -3 + r * a ** -4) + l - 1 / a ** 2
    def dt(th):
        a = math.sin(th) ** 2
        return 2 * math.sin(th) * math.cos(th) / (a * math.sqrt(max(H2(a), 1e-300)))
    t = quad(dt, 0, math.pi / 2, limit=400)[0]
    I3 = quad(lambda th: math.sin(th) ** 6 * dt(th), 0, math.pi / 2, limit=400)[0]
    rho_d_avg = kd * t / I3                          # <kappa rho_d> = kd * t / int a^3 dt
    return 3 * l + rho_d_avg / 4                     # Lambda = kappa <T>/4 = -<kappa rho_d>/4


def u_star_with_radiation(r):
    return -brentq(lambda l: _dust_rad_residual(l, r), -50.0, -1e-9, xtol=1e-12)


# --- H5, H6: k <= 0 is excluded for every -1 < w < 1/3 (2026-12-07) ------------------------------------
# Kaloper and Padilla 2014 (arXiv:1406.0711, read in full 2026-12-07), section on FRW solutions after their
# eq. (46), argue for k <= 0 and -1 < w < 1/3 that every Lambda_eff < 0 gives a recollapse and that "one needs
# to pick the combination which solves (45), which as we see exists". Their eq. (45) is
#     Lambda_eff = -(1 - 3w) int dt a^3 rho / (4 int dt a^3),
# the same condition as ours. H5 shows that for k = 0 the combination does not exist for any w in that range;
# H6 shows the same numerically for k < 0 with dust. So closure needs k > 0, as Avelino's solutions have.

def h5_flat_one_fluid_never_selfconsistent():
    t, L, w, p = sp.symbols("t L w p", positive=True)
    kap_rho_max = L                                                   # H = 0 at turnaround: kappa rho_max / 3 = L / 3
    # flat: H^2 = kappa rho / 3 - L/3 with rho ∝ a^-3(1+w). y = a^(3(1+w)/2) = sin(Om t), Om = (3(1+w)/2) sqrt(L/3)
    W = sp.Symbol("W", real=True)                                     # w as a real symbol for the ODE check
    Om = sp.Rational(3, 2) * (1 + W) * sp.sqrt(L / 3)
    y = sp.sin(Om * t)
    H = sp.diff(y, t) / y * 2 / (3 * (1 + W))                         # H = (2 / (3(1+w))) d ln y / dt
    kap_rho = kap_rho_max / y ** 2                                     # rho ∝ a^-3(1+w) = y^-2
    assert sp.simplify(sp.trigsimp(H ** 2 - (kap_rho / 3 - L / 3))) == 0
    # a^3 = y^p with p = 2/(1+w); a^3 rho ∝ y^(p-2). Wallis: int_0^pi sin^q = sqrt(pi) Gamma((q+1)/2) / Gamma(q/2 + 1)
    def wallis(q):
        return sp.sqrt(sp.pi) * sp.gamma((q + 1) / 2) / sp.gamma(q / 2 + 1)
    avg_ratio = sp.simplify(sp.expand_func(wallis(p - 2) / wallis(p)))  # <kappa rho> / L
    assert sp.simplify(avg_ratio - p / (p - 1)) == 0
    x = sp.simplify(1 / ((1 - 3 * w) / 4 * (p / (p - 1)).subs(p, 2 / (1 + w))))   # |Lambda| / (kappa <-T> / 4)
    assert sp.simplify(x - 2 * (1 - w) / (1 - 3 * w)) == 0
    # x = 1 only at w = -1; for -1 < w < 1/3, x - 1 = (1 + w) / (1 - 3w) > 0
    assert sp.simplify(x - 1 - (1 + w) / (1 - 3 * w)) == 0
    return True


def x_open_dust(u):
    """k = -1, dust, turnaround a = 1, Lambda = -3u (needs u > 1). x = |Lambda| / (kappa <rho> / 4)."""
    kC = 3 * (u - 1)
    def H2(a):
        return kC / (3 * a ** 3) + 1 / a ** 2 - u
    def dt(th):
        a = math.sin(th) ** 2
        return 2 * math.sin(th) * math.cos(th) / (a * math.sqrt(max(H2(a), 1e-300)))
    t = quad(dt, 0, math.pi / 2, limit=400)[0]
    I3 = quad(lambda th: math.sin(th) ** 6 * dt(th), 0, math.pi / 2, limit=400)[0]
    return 3 * u / (kC * t / I3 / 4)


ALL.append(h5_flat_one_fluid_never_selfconsistent)


def x_flat_numeric(w):
    """Numerical cross-check of H5: k = 0, one fluid, turnaround a = 1, Lambda = -3 (so kappa rho(1) = 3)."""
    def H2(a):
        return a ** (-3 * (1 + w)) - 1
    def dt(th):
        a = math.sin(th) ** 2
        return 2 * math.sin(th) * math.cos(th) / (a * math.sqrt(max(H2(a), 1e-300)))
    I3 = quad(lambda th: math.sin(th) ** 6 * dt(th), 0, math.pi / 2, limit=400)[0]
    rho = quad(lambda th: 3 * math.sin(th) ** (-6 * w) * dt(th), 0, math.pi / 2, limit=400)[0] / I3
    return 3 / ((1 - 3 * w) * rho / 4)


# --- H7: what a positive residual Lambda needs in the global version (2026-12-07) --------------------------
# Closed space, dust plus a fluid with 1/3 < w < 1, turnaround a = 1, k = 1. s = rho_w / rho_dust at turnaround.
# Lambda changes sign where <T> = 0, i.e. int a^3 (-rho_d + (3w - 1) rho_w) dt = 0 on the Lambda = 0 history.

def _sign_balance(s, w):
    kd = 3 / (1 + s)                                   # kappa rho_d(1); Lambda = 0, H(1) = 0
    def H2(a):
        return kd / 3 * (a ** -3 + s * a ** (-3 * (1 + w))) - 1 / a ** 2
    def dt(th):
        a = math.sin(th) ** 2
        return 2 * math.sin(th) * math.cos(th) / (a * math.sqrt(max(H2(a), 1e-300)))
    dust = quad(dt, 0, math.pi / 2, limit=400)[0]                                    # int rho_d a^3 dt / rho_d(1)
    other = quad(lambda th: math.sin(th) ** (-6 * w) * dt(th), 0, math.pi / 2, limit=400)[0]   # int rho_w a^3 / rho_w(1)
    return (3 * w - 1) * s * other - dust


def stiff_share_for_zero_lambda(w):
    """Share s* of the w-fluid at turnaround above which the residual Lambda is positive."""
    return brentq(lambda s: _sign_balance(s, w), 1e-12, 1e3, xtol=1e-14)


def h7_stiff_average_diverges():
    """For w = 1 near the bang (stiff matter dominates): a^3 = c t, kappa rho = 1/(3 t^2), so rho a^3 ∝ 1/t and
    the 4-volume integral of T = 2 rho diverges logarithmically (noted by Avelino 2014 after his eq. 10)."""
    t, c, eps = sp.symbols("t c epsilon", positive=True)
    a3 = c * t
    H = sp.diff(a3, t) / (3 * a3)
    kap_rho = 3 * H ** 2
    assert sp.simplify(kap_rho - 1 / (3 * t ** 2)) == 0
    integrand = sp.simplify(kap_rho * a3)                  # ∝ 1/t
    I = sp.integrate(integrand, (t, eps, 1))
    assert sp.limit(I, eps, 0) == sp.oo
    return True


ALL.append(h7_stiff_average_diverges)


# --- H8: the measured curvature bounds the residual Lambda (2026-12-07) -----------------------------------
# Planck 2018 VI (arXiv:1807.06209v4, read for this number on 2026-12-07), eq. (47b):
#     Omega_K = 0.0007 +- 0.0019 (68 %, TT,TE,EE+lowE+lensing+BAO).
# Closed space means Omega_K < 0; at two standard deviations Omega_K >= 0.0007 - 2 * 0.0019 = -0.0031.
# Assumption (stated, not derived): the transient dark energy has decayed before the turnaround, so that dust,
# curvature and Lambda_res govern it (H3, with radiation negligible by H4), and the turnaround lies in the future.
# Then |Lambda_res| / 3 = u* k / a_max^2 < u* k / a_0^2 = u* (-Omega_K) H0^2, and with Lambda_obs = 3 Omega_L H0^2
#     |Lambda_res| / Lambda_obs < u* (-Omega_K) / Omega_L.

PLANCK_OMEGA_K = (0.0007, 0.0019)
PLANCK_OMEGA_L = 0.685


def h8_bound(n_sigma=2.0):
    ok_min = PLANCK_OMEGA_K[0] - n_sigma * PLANCK_OMEGA_K[1]
    u = h3_selfconsistent_u()
    return u * (-ok_min) / PLANCK_OMEGA_L, ok_min


def h8_inequality():
    u, k, amax, a0, H0, OL = sp.symbols("u k a_max a_0 H_0 Omega_L", positive=True)
    lam_res = 3 * u * k / amax ** 2
    OK = -k / (a0 ** 2 * H0 ** 2)
    ratio = lam_res / (3 * OL * H0 ** 2)
    bound = u * (-OK) / OL
    # bound / ratio = (a_max / a_0)^2 > 1 when a_max > a_0
    assert sp.simplify(bound / ratio - (amax / a0) ** 2) == 0
    return True


ALL.append(h8_inequality)


# --- H9: a rolling scalar that reaches the crunch makes the historic average diverge (2026-12-07) ----------
# Avelino 2014 (sec. III.B) shows this for a linear potential and adds that it "does not happen in general".
# H9 shows it for every potential that does not grow exponentially: in a collapse the kinetic energy of a
# homogeneous scalar grows as a^-6, faster than dust (a^-3) or any bounded or power-law potential, so the field
# reaches the crunch kinetic-dominated (w -> 1); there a^3 ∝ (t_c - t), the scalar's trace T = phidot^2 - 4V
# ≈ phidot^2 gives T a^3 ∝ 1/(t_c - t), and the integral diverges like ln(1/eps).
# Symbolic part: in exact kination the field is phi = phi_c + s ln(t_c - t) and the friction and acceleration
# terms each scale as (t_c - t)^-2, while V'(phi) for V = phi^n grows only as a power of ln: the potential is
# negligible, so kination is self-consistent. Numerical part: a closed dust universe with V = m^2 phi^2 / 2.
# CORRECTION (same day): Kaloper and Padilla 2014 (after their eq. 30, read) already note that for w = +1 "the
# divergence is at most logarithmic" and cut it off at the Planck density, where it is finite. With that cutoff
# H9 does not exclude a rolling scalar; it prices it: in the example below the scalar adds 0.976 to the integral
# per decade of collapse in a, against -4.53 from all the dust of the collapse, so it overtakes the dust about
# 4.3 decades below a = 0.1. A history with H at turnaround ~ H0 reaches the Planck density about 20 decades of a
# below the onset of kination, so there the scalar dominates <T> by a factor of about 4 and the history with
# Lambda_res ~ 0 is not self-consistent. Whether a self-consistent one with a large positive Lambda_res exists
# (it would oppose the collapse) is not computed. Standing: a scalar that drives the collapse is disfavoured,
# not excluded.

def h9_kination_self_consistent():
    tau, s, n, c = sp.symbols("tau s n c", positive=True)       # tau = t_c - t > 0
    a3 = c * tau
    H = -sp.diff(a3, tau) / (3 * a3)                            # d/dt = -d/dtau
    phi = s * sp.log(tau)
    phid = -sp.diff(phi, tau)
    # kination Friedmann: H^2 = phid^2 / 6 (kappa = 1): fixes s = sqrt(2/3)
    assert sp.simplify((H ** 2 - phid ** 2 / 6).subs(s, sp.sqrt(sp.Rational(2, 3)))) == 0
    # field equation terms: phidd + 3 H phid = 0 exactly in kination
    phidd = sp.diff(phid, tau) * (-1)
    assert sp.simplify(phidd + 3 * H * phid) == 0
    # the potential force for V = phi^n is n phi^(n-1) ~ (ln tau)^(n-1), against (tau)^-2: ratio -> 0
    ratio = n * sp.Abs(sp.log(tau)) ** (n - 1) * tau ** 2
    assert sp.limit(ratio.subs(n, 4), tau, 0, "+") == 0
    # T a^3 = phid^2 a^3 ∝ 1/tau: the integral diverges logarithmically
    eps = sp.symbols("epsilon", positive=True)
    J = sp.integrate((phid ** 2 * a3).subs(s, sp.sqrt(sp.Rational(2, 3))), (tau, eps, 1))
    assert sp.limit(J, eps, 0, "+") == sp.oo
    return True


def h9_numeric(m=1.0, phi0=0.3, phidot0=0.05):
    """Closed dust + scalar (V = m^2 phi^2/2) from a turnaround at a = 1 to the crunch.
    Returns [(ln(1/eps), w_phi, J)] with J = int (phidot^2 - 4V) a^3 dt up to t_c - eps (time of a = a_min)."""
    import numpy as np
    from scipy.integrate import solve_ivp
    rp0 = 0.5 * phidot0 ** 2 + 0.5 * m * m * phi0 ** 2
    D = 3.0 - rp0
    def rhs(t, y):
        a, ad, ph, pd, J = y
        V = 0.5 * m * m * ph * ph
        rd = D / a ** 3
        rp, pp = 0.5 * pd * pd + V, 0.5 * pd * pd - V
        return [ad, -a * (rd + rp + 3 * pp) / 6, pd, -3 * ad / a * pd - m * m * ph, (pd * pd - 4 * V) * a ** 3]
    out = []
    for amin in (1e-1, 1e-2, 1e-3, 1e-4):
        ev = lambda t, y: y[0] - amin
        ev.terminal = True
        sol = solve_ivp(rhs, [0, 50], [1.0, 0.0, phi0, phidot0, 0.0], events=ev, rtol=1e-11, atol=1e-14)
        a, ad, ph, pd, J = sol.y[:, -1]
        V = 0.5 * m * m * ph * ph
        out.append((amin, (0.5 * pd * pd - V) / (0.5 * pd * pd + V), J))
    return out


ALL.append(h9_kination_self_consistent)


# --- H10: the self-consistent solve for dust + a rolling scalar, with a Planck cutoff (2026-12-07) ---------
# Closed, turnaround at a = 1 (k = 1, kappa = 1), dust + scalar V = m^2 phi^2 / 2 (m = 1: a light field, mass of the
# order of the curvature scale at turnaround) + Lambda. Both halves of the history are integrated from the
# turnaround (forwards to the crunch, backwards to the bang) until the density reaches RHO_NUM; beyond that the
# field is kinetic-dominated (checked: kinetic fraction > 0.9997 there) and |H| a^3 is constant, so the rest of
# int T a^3 dt up to the cutoff rho_cut is added analytically: 6 |H| a^3 per e-fold, (1/6) ln(rho_cut/RHO_NUM)
# e-folds. The 4-volume beyond RHO_NUM is negligible. Self-consistency: Lambda = <T>/4.

_H10_RHO_NUM = 1e10


def _h10_half(L, direction, phi0, phidot0, m=1.0, quartic=None, potential=None):
    from scipy.integrate import solve_ivp
    if potential is not None:
        V, Vp = potential
    elif quartic is None:
        V, Vp = (lambda p: 0.5 * m * m * p * p), (lambda p: m * m * p)
    else:
        V, Vp = (lambda p: quartic * p ** 4 / 4), (lambda p: quartic * p ** 3)
    D = 3.0 - 0.5 * phidot0 ** 2 - V(phi0) - L
    def rhs(t, y):
        a, ad, ph, pd, A, J = y
        v_ = V(ph)
        rd, K = D / a ** 3, 0.5 * pd * pd
        return [ad, -a * (rd + K + v_ + 3 * (K - v_)) / 6 + a * L / 3, pd, -3 * ad / a * pd - Vp(ph),
                a ** 3, (-rd + pd * pd - 4 * v_) * a ** 3]
    def ev(t, y):
        a, ad, ph, pd, A, J = y
        return math.log(D / a ** 3 + 0.5 * pd * pd + V(ph)) - math.log(_H10_RHO_NUM)
    ev.terminal = True
    s = solve_ivp(rhs, [0, direction * 200], [1, 0, phi0, phidot0, 0, 0], events=ev, rtol=1e-10, atol=1e-14,
                  method="LSODA")
    if s.status != 1:
        return None                                   # no crunch (or bang) reached: Lambda too large
    a, ad, ph, pd, A, J = s.y[:, -1]
    return abs(A), J * (1 if direction > 0 else -1), 6 * abs(ad / a) * a ** 3


def h10_mismatch(L, rho_cut, phi0=0.3, phidot0=0.05):
    f, b = _h10_half(L, +1, phi0, phidot0), _h10_half(L, -1, phi0, phidot0)
    if f is None or b is None:
        return None
    dN = math.log(rho_cut / _H10_RHO_NUM) / 6
    return (f[1] + b[1] + (f[2] + b[2]) * dN) / (f[0] + b[0]) / 4 - L


def h10_root(rho_cut, lo, hi, phi0=0.3, phidot0=0.05):
    return brentq(lambda L: h10_mismatch(L, rho_cut, phi0, phidot0), lo, hi, xtol=1e-6)


# --- H11: what is objective at the singular ends (2026-12-07) ----------------------------------------------
# By change 5 (B7) a value that moves with the regulator is not objective; what does not move is. H10's root
# rises with ln(rho_cut): +0.884 (1e120), +0.916 (1e240); at 1e480 the root search near the edge was not reliable;
# it cannot pass the largest Lambda for which the history still recollapses (the edge, ~0.985 here): beyond it
# there is no crunch and no finite 4-volume. So the cutoff-independent statement is the bound
#     Lambda_res(cutoff) < Lambda_edge  for every cutoff,
# with Lambda_res increasing in the cutoff. Near the edge the 4-volume grows without bound and the numerics are
# fragile; the bound is the robust part.

def h11_collapse_edge(phi0=0.3, phidot0=0.05, lo=0.97, hi=0.99, n=25):
    def ok(L):
        return _h10_half(L, 1, phi0, phidot0) is not None and _h10_half(L, -1, phi0, phidot0) is not None
    assert ok(lo) and not ok(hi)
    for _ in range(n):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if ok(mid) else (lo, mid)
    return lo


def h11_root_ln(ln_ratio_decades, upper, phi0=0.3, phidot0=0.05):
    """H10's root for a cutoff of 10^decades times the turnaround density (no float overflow)."""
    def mis(L):
        f, b = _h10_half(L, 1, phi0, phidot0), _h10_half(L, -1, phi0, phidot0)
        dN = (ln_ratio_decades * math.log(10) - math.log(_H10_RHO_NUM)) / 6
        return (f[1] + b[1] + (f[2] + b[2]) * dN) / (f[0] + b[0]) / 4 - L
    return brentq(mis, 0.8, upper, xtol=1e-8)


def h10_quartic_root(decades, lo, hi, lam=1.0, phidot0=0.05):
    """H10 with V = lam phi^4 / 4, phi0 chosen so that V(phi0) = 0.045 as in the quadratic case."""
    phi0 = (4 * 0.045 / lam) ** 0.25
    def mis(L):
        f, b = _h10_half(L, 1, phi0, phidot0, quartic=lam), _h10_half(L, -1, phi0, phidot0, quartic=lam)
        dN = (decades * math.log(10) - math.log(_H10_RHO_NUM)) / 6
        return (f[1] + b[1] + (f[2] + b[2]) * dN) / (f[0] + b[0]) / 4 - L
    return brentq(mis, lo, hi, xtol=1e-6)


# --- H12: the cutoff replaced by a bounce (2026-12-07) -------------------------------------------------------
# PLAN step 3. Model (imported, the effective equation of loop quantum cosmology): H^2 = (rho/3)(1 - rho/rho_c),
# with the continuity equation unchanged, so kination still has rho a^6 = const. Near the singular end the
# integrand of H10's J is phi_dot^2 a^3 = 2 rho a^3, and per e-fold N = |ln a| it is tail / sqrt(1 - x),
# x = rho/rho_c, where tail = 6|H_GR| a^3 = 2 sqrt(3 rho a^6) is H10's constant. With dN = dx/(6x):
#     J(bounce) - J(x0) = (tail/6) * integral_{x0}^{1} dx / (x sqrt(1 - x)) = (tail/6) * ln((1 + s)/(1 - s)),
# s = sqrt(1 - x0), which is (tail/6) ln(4/x0) + O(x0). A hard cutoff at rho_cut gives (tail/6) ln(rho_cut/rho0).
# So a bounce at rho_c is exactly a hard cutoff at 4 rho_c. H10 and H11 hold unchanged with rho_cut = 4 rho_c;
# the bound of H11 survives, and the cutoff becomes a physical density. (With the value rho_c = 0.41 rho_Pl
# usually quoted for loop quantum cosmology, rho_cut = 1.6 rho_Pl: within a factor 2 of Kaloper and Padilla's
# choice, a change of ln(1.6)/6 in N. That value is imported and not used in the proof.)
# Not settled: after a bounce the history continues. If it repeats, the average over one cycle equals the
# average over all, but the total 4-volume is infinite, which the global form of O5 does not allow
# (D'Amico et al. 2017). A bounce is consistent with the global form only for a single cycle.

def h12_bounce_is_a_cutoff_at_four_rho_c():
    x, x0 = sp.symbols("x x0", positive=True)
    s = sp.sqrt(1 - x)
    F = -sp.log((1 + s) / (1 - s))                                     # antiderivative of 1/(x sqrt(1-x))
    assert sp.simplify(sp.diff(F, x) - 1 / (x * sp.sqrt(1 - x))) == 0
    through_bounce = sp.limit(F, x, 1, "-") - F.subs(x, x0)
    hard_cut = sp.log(4 / x0)                                          # hard cutoff at rho_cut = 4 rho_c
    assert sp.limit(through_bounce - hard_cut, x0, 0, "+") == 0
    corr = sp.series(through_bounce - hard_cut, x0, 0, 2).removeO()
    assert sp.simplify(sp.expand_log(corr, force=True) + x0 / 2) == 0     # the correction is -x0/2: O(rho/rho_c)
    return True


ALL.append(h12_bounce_is_a_cutoff_at_four_rho_c)



def h10_exponential_root(decades, lo, hi, lam=1.0, v0=0.045, phidot0=0.05):
    """H10 with V = v0 exp(-lam phi), lam^2 < 6, phi0 = 0 so that V(phi0) = 0.045 as in the other cases."""
    pot = (lambda p: v0 * math.exp(-lam * p), lambda p: -lam * v0 * math.exp(-lam * p))
    def mis(L):
        f, b = _h10_half(L, 1, 0.0, phidot0, potential=pot), _h10_half(L, -1, 0.0, phidot0, potential=pot)
        dN = (decades * math.log(10) - math.log(_H10_RHO_NUM)) / 6
        return (f[1] + b[1] + (f[2] + b[2]) * dN) / (f[0] + b[0]) / 4 - L
    return brentq(mis, lo, hi, xtol=1e-6)


def h10_exponential_edge(lam=1.0, v0=0.045, phidot0=0.05, lo=0.95, hi=0.98, n=18):
    pot = (lambda p: v0 * math.exp(-lam * p), lambda p: -lam * v0 * math.exp(-lam * p))
    ok = lambda L: all(_h10_half(L, d, 0.0, phidot0, potential=pot) is not None for d in (1, -1))
    assert ok(lo) and not ok(hi)
    for _ in range(n):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if ok(mid) else (lo, mid)
    return lo



# --- H13: the bang end is kinetic for any share of potential energy at the turnaround (2026-12-07) ----------
# PLAN (after v0.1.0) step 3. Expected outcome, written in PLAN.md before computing: going back from the
# turnaround, kinetic domination at the bang is generic. Checked for m^2 phi^2/2 with Lambda = 0, phi_dot = 0 at
# the turnaround and up to 88 % of the turnaround density in the potential: at a density of 1e10 the kinetic
# fraction is above 0.9998 in every case. Slow roll attracts forward in time and so repels backward. A history
# that is potential-dominated at its start, as Kaloper and Padilla assume, must start exactly on the slow-roll
# trajectory or without a singular bang (a no-boundary start, say). Otherwise H10's logarithm at the bang is
# present. The expectation holds.

def h13_kinetic_fraction_at_bang(phi0, L=0.0, phidot0=0.0, m=1.0, rho_end=1e10):
    from scipy.integrate import solve_ivp
    V, Vp = (lambda p: 0.5 * m * m * p * p), (lambda p: m * m * p)
    D = 3.0 - 0.5 * phidot0 ** 2 - V(phi0) - L
    assert D > 0
    def rhs(t, y):
        a, ad, ph, pd = y
        K, rd, v = 0.5 * pd * pd, D / a ** 3, V(ph)
        return [ad, -a * (rd + K + v + 3 * (K - v)) / 6 + a * L / 3, pd, -3 * ad / a * pd - Vp(ph)]
    def ev(t, y):
        a, ad, ph, pd = y
        return math.log(D / a ** 3 + 0.5 * pd * pd + V(ph)) - math.log(rho_end)
    ev.terminal = True
    s = solve_ivp(rhs, [0, -200], [1, 0, phi0, phidot0], events=ev, rtol=1e-10, atol=1e-14, method="LSODA")
    assert s.status == 1
    a, ad, ph, pd = s.y[:, -1]
    return 0.5 * pd * pd / (D / a ** 3 + 0.5 * pd * pd + V(ph))
