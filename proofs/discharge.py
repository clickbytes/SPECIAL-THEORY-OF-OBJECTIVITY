"""Vacuum discharge: can the transient part of dark energy be a held vacuum that steps down by membrane
nucleation, and does that decide the fork of O5?  Plan: docs/discharge-plan.md.

H13 (known idea, proved here) A negative constant plus any set of components with rho_i > 0 and w_i >= -1 has
    w_eff >= -1 wherever the total density is positive. The sum cannot cross the phantom divide. This is the
    global form of O5 (Lambda_res < 0 from ordinary matter, C3) with a transient dark energy phi on top.
    Prior art for the idea: Gomez-Valent and Gonzalez-Fuentes, arXiv:2508.00621 (abstract and summary read
    2026-12-08; paper not yet read in full): a true phantom crossing need not follow if the dark energy is a
    mix of standard and negative parts. What is ours: the statement as a theorem in the closed, sequestered
    setting, with the bound on the constant part from H8.
H14 (ours) A membrane of tension sigma carries w = -2/3 (a two-dimensional wall network, not a fluid of
    particles); its contribution to the average <T> under sequestering is the same as for a fluid of that w.
    Hence the closure ratio x(w) of H5 applies to it unchanged: x(-2/3) = 2 (1+2/3) / (1+2) = 10/9 > 1.
    Section R below.
"""
import sympy as sp

# ---------------------------------------------------------------- H13

def h13_no_phantom_from_sum():
    rho_phi, L, w_phi = sp.symbols("rho_phi L w_phi", real=True)      # L = |rho_Lambda| > 0
    rho = rho_phi - L                                                   # density: phi plus a negative constant
    p = w_phi * rho_phi + L                                             # pressure: p_Lambda = -rho_Lambda = +L
    w_eff_plus_1 = sp.simplify((rho + p) / rho)
    assert sp.simplify(w_eff_plus_1 - (1 + w_phi) * rho_phi / (rho_phi - L)) == 0
    # rho + p does not contain L at all: a constant never changes rho + p
    assert sp.simplify(rho + p - (1 + w_phi) * rho_phi) == 0
    # sign: with rho_phi > L > 0 (total density positive) and w_phi >= -1 the numerator is >= 0, denominator > 0
    num = (1 + w_phi) * rho_phi
    return sp.simplify(num.subs(w_phi, -1)) == 0                       # equality at w_phi = -1 only


def h13_general_sum():
    """Any number of components, all with rho_i > 0 and w_i >= -1, plus any constant: rho + p is the sum of
    (1 + w_i) rho_i >= 0, so w_eff + 1 = (sum (1+w_i) rho_i) / rho_total >= 0 whenever rho_total > 0."""
    r1, r2, w1, w2, L = sp.symbols("r1 r2 w1 w2 L", real=True)
    rho = r1 + r2 - L
    p = w1 * r1 + w2 * r2 + L
    assert sp.simplify(rho + p - ((1 + w1) * r1 + (1 + w2) * r2)) == 0
    return True


def h13_numeric_scan():
    """A grid over (w_phi >= -1, rho_phi > L > 0): w_eff never below -1 (exact arithmetic on rationals)."""
    from fractions import Fraction as F
    for wphi in (F(-1), F(-9, 10), F(-1, 2), F(0), F(1, 3)):
        for Lx in (F(1, 100), F(1, 10), F(1, 2)):
            for rp in (Lx * F(11, 10), Lx * 2, F(1)):
                if rp <= Lx:
                    continue
                rho, p = rp - Lx, wphi * rp + Lx
                if (rho + p) / rho < 0:
                    return False
    return True


# ---------------------------------------------------------------- H14 (the closure ratio for a wall network)

def h14_wall_closure_ratio():
    """x(w) = 2(1-w)/(1-3w) (H5, selfconsistency.py). A network of domain walls has w = -2/3: x = 10/9 != 1, so
    a flat sequestered history made of walls alone does not close (x = 1 only at w = -1)."""
    w = sp.symbols("w")
    x = 2 * (1 - w) / (1 - 3 * w)
    assert sp.solve(sp.Eq(x, 1), w) == [-1]
    return sp.nsimplify(x.subs(w, sp.Rational(-2, 3))) == sp.Rational(10, 9)


def h14_equation_of_state_by_dimension():
    """A p-dimensional defect network (p = 0 dust, 1 strings, 2 walls) has w = -p/3 for a scaling network of
    tension-dominated defects: the comoving density of p-dimensional objects dilutes as a^-(3-p), and the
    continuity equation d(rho)/d ln a = -3 (1 + w) rho then gives w = -p/3 (dust 0, strings -1/3, walls -2/3)."""
    a, p_dim = sp.symbols("a p", positive=True)
    rho = a ** (-(3 - p_dim))
    # continuity: d(rho)/dlna = -3 (1 + w) rho
    w = sp.simplify(-sp.diff(rho, a) * a / (3 * rho) - 1)
    return sp.simplify(w + p_dim / 3) == 0


ALL = [h13_no_phantom_from_sum, h13_general_sum, h13_numeric_scan, h14_wall_closure_ratio,
       h14_equation_of_state_by_dimension]


# ---------------------------------------------------------------- R1, R2 (rate), R3 (percolation), P0

import math

HBAR_C_EV_M = 1.973269804e-7          # eV m
M_PL_RED_EV = 2.435e27                # reduced Planck mass, eV
H0_EV = 67.4 * 1e3 / 3.0857e22 * 6.582119569e-16   # 67.4 km/s/Mpc in eV (hbar H0)
OMEGA_L = 0.69
RHO_L_EV4 = 3 * OMEGA_L * H0_EV ** 2 * M_PL_RED_EV ** 2      # today's dark-energy density, eV^4


def r1_bounce_exponent(tension_ev3, step_ev4):
    """Thin-wall, probe-brane exponent B = (27 pi^2 / 2) T^4 / (Delta rho)^3 (Kaloper and Westphal 2023, eq. 3;
    Halverson, Khoury and Long 2026, eq. 4.4). Gravity ignored: valid when the bubble is much smaller than the
    horizon, which r2 checks."""
    return 27 * math.pi ** 2 / 2 * tension_ev3 ** 4 / step_ev4 ** 3


def r2_required_exponent():
    """Rate per Hubble four-volume Gamma/H0^4 = (M/H0)^4 exp(-B) with prefactor M = M_Pl (Halverson et al. 2026,
    eqs. 4.14 and 4.15 use M ~ M_Pl). Gamma = H0^4 needs B = 4 ln(M_Pl/H0)."""
    return 4 * math.log(M_PL_RED_EV / H0_EV)


def r2_tension_for_step(delta):
    """Tension T that makes Gamma = H0^4 for a step Delta rho = delta * rho_Lambda: T^4 = 2 B (step)^3 / (27 pi^2)."""
    B = r2_required_exponent()
    step = delta * RHO_L_EV4
    return (2 * B * step ** 3 / (27 * math.pi ** 2)) ** 0.25


def r2_bubble_radius_m(tension_ev3, step_ev4):
    """Flat-space thin-wall critical radius R = 3 T / (Delta rho), in metres (compare the Hubble radius 1.3e26 m)."""
    return 3 * tension_ev3 / step_ev4 * HBAR_C_EV_M


def r2_wgc_minimum_charge(tension_ev3):
    """Electric weak-gravity form Q/T >= sqrt(G_N) = 1/(sqrt(8 pi) M_Pl) (Kaloper and Westphal 2023, eq. 14), in eV^2.
    The flux strength needed for the step is then F = Delta rho / Q (Delta rho = Q F)."""
    return tension_ev3 / (math.sqrt(8 * math.pi) * M_PL_RED_EV)


def r3_crossing_ratio(eta):
    """A bubble wall is the future light cone of the nucleation point p. An observer inside it, at comoving
    distance d from p, now a = t0 - t_p after nucleation, eta = d/a: the past light cone crosses the wall at
    look-back tau = (a^2 - d^2) / (2 (a + d cos theta)) (c = 1, flat space). The ratio of the longest to the
    shortest look-back over the sky is (1 + eta)/(1 - eta). A step seen at one redshift in one direction is seen
    at a different redshift in another unless eta << 1."""
    a, d, th = sp.symbols("a d theta", positive=True)
    tau = (a ** 2 - d ** 2) / (2 * (a + d * sp.cos(th)))
    tmax = (a ** 2 - d ** 2) / (2 * (a - d))
    tmin = (a ** 2 - d ** 2) / (2 * (a + d))
    assert sp.simplify(tmax / tmin - (a + d) / (a - d)) == 0
    return (1 + eta) / (1 - eta)


def r3_guth_weinberg_epsilon(gamma_over_h4):
    """Expected number of nucleations in the past light cone of a point in de Sitter (flat slicing, from t = -inf):
    epsilon = 4 pi Gamma / (3 H^4) (Guth and Weinberg 1983) [memory: the form, not read here]. P(not yet hit) = exp(-epsilon)."""
    return 4 * math.pi * gamma_over_h4 / 3


def p0_closed_space_bound(omega_k_milli, err_milli, n_sigma=3.0, u_star=0.938):
    """H8 with a measured Omega_K = (value +- err) 1e-3 and no assumption w = -1: the closed-side lower bound is
    value - n sigma err, and |Lambda_res| / Lambda_obs < u* (-Omega_K_min) / Omega_Lambda (H8)."""
    k_min = (omega_k_milli - n_sigma * err_milli) * 1e-3
    return u_star * max(-k_min, 0.0) / OMEGA_L


def r_rate_gate():
    return abs(r2_required_exponent() - 553) < 3 and 2.2e-3 < r2_tension_for_step(1.0) ** (1 / 3) < 3.0e-3


def r_bubble_is_small():
    T = r2_tension_for_step(1.0)
    R = r2_bubble_radius_m(T, RHO_L_EV4)
    return R < 1e-2 and R / 1.3e26 < 1e-27


def r_percolation_anisotropy():
    return abs(r3_crossing_ratio(0.5) - 3.0) < 1e-12 and r3_crossing_ratio(0.1) < 1.23


def p0_gate_dynamical():
    lcdm = p0_closed_space_bound(2.3, 1.1)         # DESI + CMB, LCDM + Omega_K (Table 5)
    dyn = p0_closed_space_bound(1.1, 1.3)          # DESI + CMB + Pantheon+, w0 wa free (Table 5)
    return 0.0010 < lcdm < 0.0018 and 0.0035 < dyn < 0.0045


ALL += [r_rate_gate, r_bubble_is_small, r_percolation_anisotropy, p0_gate_dynamical]

if __name__ == "__main__":
    for f in ALL:
        print(f.__name__, f())
    B = r2_required_exponent()
    print('B =', B)
    for d in (1.0, 0.1, 0.01):
        T = r2_tension_for_step(d)
        print('delta', d, 'T^(1/3) meV', T ** (1 / 3) * 1e3, 'R m', r2_bubble_radius_m(T, d * RHO_L_EV4), 'Qmin eV^2', r2_wgc_minimum_charge(T), 'F eV^2', d * RHO_L_EV4 / r2_wgc_minimum_charge(T))
    print('rho_L^(1/4) meV', RHO_L_EV4 ** 0.25 * 1e3)
    print('H8 bounds', p0_closed_space_bound(2.3, 1.1), p0_closed_space_bound(1.1, 1.3), p0_closed_space_bound(0.6, 1.3), p0_closed_space_bound(0.8, 1.3))
