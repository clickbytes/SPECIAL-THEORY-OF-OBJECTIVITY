"""Bridge 4: the trace anomaly, in the two forms this theory needs. Proved symbolically.

A1  Dimensional transmutation carries the whole hadron mass. Let a mass M depend on the
    renormalisation scale mu and the coupling g only through the invariant scale of B6,
    M = c * Lambda(mu, g), Lambda = mu exp(-1/(2 b0 g^2)). Then M is mu-independent along the flow,
    mu dM/dmu |_g = M (dimension one), and therefore
        M = -beta(g) dM/dg.
    By the Feynman-Hellmann theorem dM/dg is the expectation of dH/dg, the gluon field strength term,
    so the mass is entirely the beta-function term of the trace: the quantum source of O3.
A2  Two origins in one trace. For m = a Lambda + b v, with v a classical parameter of the Lagrangian
    (the Higgs value) and Lambda from transmutation,
        m = -beta dm/dg + v dm/dv:
    the anomaly term returns a Lambda and the classical mass term returns b v. The decomposition of
    proofs/scale.py is the decomposition of the trace into its quantum and classical parts.
A3  The desert is not traceless. For a plasma with pressure p = T^4 F(g(T)), beta = dg/d ln T,
    energy density e = T dp/dT - p, the trace is
        e - 3p = T^4 beta(g) F'(g),
    which vanishes for every g only if beta = 0 or F does not depend on g. In an interacting plasma
    without rest masses (the epoch above the electroweak transition) scale is still broken, at the
    rate set by the beta-functions. This corrects D2 and the reading "matter does not tick in the
    desert": the classical clock (rest mass) stops, the quantum one (running) does not.
"""
import sympy as sp

mu, g, b0, c, v, a, b, T = sp.symbols("mu g b_0 c v a b T", positive=True)
LAM = mu * sp.exp(-1 / (2 * b0 * g ** 2))
BETA = -b0 * g ** 3


def a1_mass_is_anomaly():
    M = c * LAM
    assert sp.simplify(mu * sp.diff(M, mu) + BETA * sp.diff(M, g)) == 0       # invariant along the flow
    assert sp.simplify(mu * sp.diff(M, mu) - M) == 0                          # dimension one
    assert sp.simplify(M + BETA * sp.diff(M, g)) == 0                         # M = -beta dM/dg
    return True


def a2_two_origins_in_the_trace():
    m = a * LAM + b * v
    anomaly = -BETA * sp.diff(m, g)
    classical = v * sp.diff(m, v)
    assert sp.simplify(anomaly - a * LAM) == 0
    assert sp.simplify(classical - b * v) == 0
    assert sp.simplify(anomaly + classical - m) == 0
    return True


def a3_plasma_trace():
    F = sp.Function("F")
    gT = sp.Function("g")(T)
    p = T ** 4 * F(gT)
    e = T * sp.diff(p, T) - p
    beta_T = T * sp.diff(gT, T)                                               # dg / d ln T
    trace = sp.simplify(e - 3 * p)
    assert sp.simplify(trace - T ** 4 * beta_T * sp.diff(F(gT), gT)) == 0
    # free radiation (F constant) or a fixed point (beta = 0): traceless
    assert sp.simplify((T * sp.diff(T ** 4 * 5, T) - T ** 4 * 5) - 3 * T ** 4 * 5) == 0
    return True


ALL = [a1_mass_is_anomaly, a2_two_origins_in_the_trace, a3_plasma_trace]

if __name__ == "__main__":
    for f in ALL:
        print(f.__name__, "proved" if f() else "FAILED")
