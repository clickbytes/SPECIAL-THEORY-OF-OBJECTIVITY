"""Proposition D: the desert, its clock, and what the foundation F1 + F2 does and does not predict.

D1  Time in the radiation era. With H^2 = (8 pi^3 g / 90) T^4 / M_Pl^2 and a ~ t^(1/2), t = 1/(2H):
        t = sqrt(90 / (32 pi^3 g)) M_Pl / T^2,
    which for g = 106.75 (all Standard Model species) is 2.3e-7 s (GeV/T)^2.
    Proved symbolically; the table of epochs is arithmetic on it.
D2  Above the electroweak transition the Higgs vacuum value is zero, every mass b_X v vanishes,
    and by T1 of trace.py a gas without rest mass has no trace. The only rate left is the
    change of scale itself, d ln T / dt = -H = -1/(2t).
D3  The foundation in the Standard Model alone (numerical, three loops; the handover scripts):
    F1 lambda(M_Pl) = 0 holds at a top pole mass of 170.97 GeV, where F2 is not met:
    beta_lambda(M_Pl) = +1.3e-4. At the measured 172.57 GeV, lambda(M_Pl) = -0.0103.
D4  With a real scalar and a heavy neutrino, F1 and F2 are two equations in two free couplings
    (kappa, y_N). At the solution the Jacobian is non-singular, so by the implicit function theorem
    a solution exists for every nearby value of every other input: the pair of conditions selects
    couplings and predicts no observable. A prediction needs a third condition.
"""
import math
import os
import sys

import sympy as sp

HBAR_GEV_S = 6.582119569e-25          # hbar in GeV s (CODATA 2018, exact digits of the SI definition)
M_PL = 1.22e19                         # GeV, as in SEED (match146.py)
G_STAR = sp.Rational(427, 4)           # 106.75


def d1_radiation_clock():
    g, T, M, t = sp.symbols("g T M_Pl t", positive=True)
    H = sp.sqrt(8 * sp.pi ** 3 * g / 90) * T ** 2 / M
    a = sp.sqrt(t)                                         # radiation era
    assert sp.simplify(sp.diff(a, t) / a - 1 / (2 * t)) == 0
    t_of_T = sp.solve(sp.Eq(1 / (2 * t), H), t)[0]
    assert sp.simplify(t_of_T - sp.sqrt(sp.Rational(90, 32) / (sp.pi ** 3 * g)) * M / T ** 2) == 0
    coeff = float(t_of_T.subs({g: G_STAR, T: 1, M: M_PL})) * HBAR_GEV_S
    assert abs(coeff - 2.3e-7) < 0.1e-7, coeff
    return coeff


def epochs():
    """Seconds after the start of the radiation era at the temperatures named in the conversation."""
    c = d1_radiation_clock()
    rows = [("Planck scale (formula used beyond its range)", 1.22e19),
            ("heavy neutrino N, 2e14 GeV", 1.98e14),
            ("Standard Model lambda = 0, 4.5e10 GeV", 4.49e10),
            ("1 TeV", 1e3),
            ("electroweak transition, about 160 GeV", 160.0)]
    return [(name, T, c / T ** 2) for name, T in rows]


def d2_no_mass_no_trace():
    a, b, Lam, v = sp.symbols("a b Lambda v", positive=True)
    lepton = (0 * Lam + b * v)                              # a = 0: mass from the Higgs field only
    assert lepton.subs(v, 0) == 0
    t, T0 = sp.symbols("t T_0", positive=True)
    T = T0 / sp.sqrt(t)                                     # T ~ 1/a ~ t^(-1/2)
    assert sp.simplify(sp.diff(sp.log(T), t) + 1 / (2 * t)) == 0
    return True


def _sl():
    here = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, os.path.join(here, "..", "archive", "handover", "seed_lambda"))
    import seed_lambda
    return seed_lambda


def d3_foundation_standard_model():
    SL = _sl()
    crit = SL.solve(SL.Inputs(m_t=None), ("m_t",), (171.0,), conditions=("F1",))
    out = SL.decode(crit)
    lam_now = SL.decode(SL.Inputs())["state"][4]
    assert abs(crit.m_t - 170.97) < 0.01
    assert abs(out["beta_lambda"] - 1.34e-4) < 0.02e-4
    assert abs(lam_now + 0.0103) < 0.0001
    return crit.m_t, out["beta_lambda"], lam_now


def d4_two_conditions_two_couplings(steps=800):
    import numpy as np
    SL = _sl()
    base = SL.Inputs(M_S=1e3, lambda_S=0.1, steps=steps)
    sol = SL.solve(base, ("kappa", "y_N"), (0.30, 0.56))

    def F(k, y):
        o = SL.decode(SL.Inputs(M_S=1e3, lambda_S=0.1, steps=steps, kappa=k, y_N=y))
        return np.array([o["state"][4], o["beta_lambda"]])

    f0, e = F(sol.kappa, sol.y_N), 1e-4
    J = np.column_stack([(F(sol.kappa + e, sol.y_N) - f0) / e, (F(sol.kappa, sol.y_N + e) - f0) / e])
    det, cond = float(np.linalg.det(J)), float(np.linalg.cond(J))
    assert abs(f0[0]) < 1e-8 and abs(f0[1]) < 1e-8
    assert abs(det) > 1e-6 and cond < 1e4, (det, cond)
    return sol.kappa, sol.y_N, det, cond


if __name__ == "__main__":
    print("D1 t = %.3e s (GeV/T)^2" % d1_radiation_clock())
    for name, T, t in epochs():
        print("   %-48s T = %.3g GeV   t = %.1e s" % (name, T, t))
    print("D2", d2_no_mass_no_trace())
    print("D3 m_t(F1) = %.3f GeV, beta_lambda(M_Pl) = %+.2e, lambda(M_Pl) at 172.57 = %+.4f" % d3_foundation_standard_model())
    print("D4 kappa = %.4f, y_N = %.4f, det J = %.3e, cond J = %.1f" % d4_two_conditions_two_couplings())
