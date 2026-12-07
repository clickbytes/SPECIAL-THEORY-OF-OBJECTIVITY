"""Proposition T: the trace of the energy-momentum tensor measures the breaking of scale (O1 to O3, O5).

Signature (-,+,+,+), c = 1, flat space unless said otherwise. Proved symbolically with sympy.

T1  Perfect fluid, T_mu_nu = (rho + p) u_mu u_nu + p g_mu_nu: the trace is -rho + 3p.
    Dust (p = 0): -rho, the rest-energy density, i.e. the density of Compton ticks times h.
    Radiation (p = rho/3): 0. Matter without rest mass has no trace.
T2  Massive scalar field with the improvement term xi (d_mu d_nu - eta_mu_nu Box) phi^2, on the
    equation of motion Box phi = m^2 phi:
        trace = (6 xi - 1) (d phi)^2 + (6 xi - 2) m^2 phi^2.
    At the conformal value xi = 1/6 the trace is exactly -m^2 phi^2: it vanishes when and only
    when the mass does. Classical scale breaking is mass.
T3  Maxwell field in n dimensions: trace = (1 - n/4) F_ab F^ab. It vanishes in n = 4.
T4  Closure (conditional). The trace of G_mu_nu + Lam g_mu_nu = kappa T_mu_nu in four dimensions
    is -R + 4 Lam = kappa T. IF the space-time average of R vanishes (the constraint of vacuum
    energy sequestering, an assumption taken from Kaloper and Padilla 2014 and not derived here),
    THEN Lam = kappa <T> / 4.
T5  The same identity in a Friedmann universe: with H^2 = kappa rho/3 + Lam/3 and
    addot/a = -kappa (rho + 3p)/6 + Lam/3, R = 6 (addot/a + H^2) equals 4 Lam - kappa (-rho + 3p).
"""
import sympy as sp


def t1_fluid_trace():
    rho, p = sp.symbols("rho p", real=True)
    eta = sp.diag(-1, 1, 1, 1)
    u = sp.Matrix([-1, 0, 0, 0])                      # u_mu in the rest frame, u.u = -1
    T = (rho + p) * u * u.T + p * eta
    trace = sum((eta.inv() * T)[i, i] for i in range(4))
    assert sp.simplify(trace - (-rho + 3 * p)) == 0
    assert trace.subs(p, 0) == -rho
    assert sp.simplify(trace.subs(p, rho / 3)) == 0
    return True


def t2_scalar_trace():
    t, x, y, z = X = sp.symbols("t x y z", real=True)
    m, xi = sp.symbols("m xi", real=True)
    phi = sp.Function("phi")(*X)
    eta = sp.diag(-1, 1, 1, 1)                        # equal to its inverse
    d = [sp.diff(phi, q) for q in X]
    dphi2 = sum(eta[i, i] * d[i] ** 2 for i in range(4))
    box = lambda f: sum(eta[i, i] * sp.diff(f, X[i], 2) for i in range(4))
    T = sp.zeros(4, 4)
    for i in range(4):
        for j in range(4):
            T[i, j] = (d[i] * d[j] - sp.Rational(1, 2) * eta[i, j] * (dphi2 + m ** 2 * phi ** 2)
                       - xi * (sp.diff(phi ** 2, X[i], X[j]) - eta[i, j] * box(phi ** 2)))
    trace = sum(eta[i, i] * T[i, i] for i in range(4))
    # equation of motion: Box phi = m^2 phi  ->  phi_tt = laplacian(phi) - m^2 phi
    phitt = sum(sp.diff(phi, q, 2) for q in (x, y, z)) - m ** 2 * phi
    on_shell = sp.expand(trace.subs(sp.diff(phi, t, 2), phitt))
    claim = (6 * xi - 1) * dphi2 + (6 * xi - 2) * m ** 2 * phi ** 2
    assert sp.simplify(on_shell - sp.expand(claim)) == 0
    assert sp.simplify(on_shell.subs(xi, sp.Rational(1, 6)) + m ** 2 * phi ** 2) == 0
    return True


def t3_maxwell_trace():
    for n in (2, 3, 4, 5, 6):
        eta = sp.diag(-1, *([1] * (n - 1)))
        F = sp.zeros(n, n)
        for i in range(n):
            for j in range(i + 1, n):
                F[i, j] = sp.Symbol("F_%d%d" % (i, j), real=True)
                F[j, i] = -F[i, j]
        Fup = eta * F * eta                           # F^{ab}
        F2 = sum(F[i, j] * Fup[i, j] for i in range(n) for j in range(n))
        T = F * eta * F.T - sp.Rational(1, 4) * eta * F2      # F_ma F_n^a - eta F^2/4
        trace = sum((eta * T)[i, i] for i in range(n))
        assert sp.expand(trace - (1 - sp.Rational(n, 4)) * F2) == 0
        if n == 4:
            assert sp.expand(trace) == 0
    return True


def t4_closure_conditional():
    R, Lam, kappa, T = sp.symbols("R Lambda kappa T", real=True)
    trace_eq = sp.Eq(-R + 4 * Lam, kappa * T)         # trace of G + Lam g = kappa T, since g^mn G_mn = -R
    sol = sp.solve(trace_eq.subs(R, 0), Lam)[0]       # averaged, with <R> = 0 assumed
    assert sp.simplify(sol - kappa * T / 4) == 0
    return True


def t5_friedmann_consistency():
    rho, p, Lam, kappa = sp.symbols("rho p Lambda kappa", real=True)
    H2 = kappa * rho / 3 + Lam / 3
    acc = -kappa * (rho + 3 * p) / 6 + Lam / 3
    R = 6 * (acc + H2)
    assert sp.simplify(R - (4 * Lam - kappa * (-rho + 3 * p))) == 0
    return True


ALL = [t1_fluid_trace, t2_scalar_trace, t3_maxwell_trace, t4_closure_conditional, t5_friedmann_consistency]

if __name__ == "__main__":
    for f in ALL:
        print(f.__name__, "proved" if f() else "FAILED")
