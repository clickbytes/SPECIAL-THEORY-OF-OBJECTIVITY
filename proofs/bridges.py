"""Bridges: each of the five changes of description, tied to the established result it rests on.

Nothing here is new physics. Each proposition re-derives a textbook statement in the notation of
this repository, so that the principle of objectivity is connected to known ground before anything
of its own is derived. `python -m pytest -q` runs all of it.

B1  (coordinates) A Lorentz boost leaves the Minkowski form unchanged: the interval is objective.
B2  (units) Buckingham's pi theorem for atoms, stars and gravity. The six quantities
    hbar, c, G, m_e, m_p, e^2/(4 pi eps0) have a dimension matrix of rank 3 over (mass, length,
    time), so exactly 3 independent dimensionless combinations exist, and
    alpha = e^2/(4 pi eps0 hbar c), beta = m_e/m_p, alpha_G = G m_p^2/(hbar c) are a basis of them.
    Everything invariant under a change of units is a function of these three.
B3  (units, for a field) In a Friedmann universe ds^2 = a(eta)^2 (-d eta^2 + dx^2), a massless
    scalar with xi = 1/6 obeys the flat wave equation after the rescaling chi = a phi: it cannot
    register the expansion. A mass term breaks this, as m^2 a^2 chi.
B4  (reference clock) The action of a free particle, L = -m sqrt(-eta(xdot, xdot)), is homogeneous
    of degree one in the velocities. Hence it is unchanged by any change of the parameter along the
    worldline, and its Hamiltonian vanishes identically: the parameter is not an observable; only
    relations between clocks are.
B5  (labelling of a history) The order relation of a finite history, relabelled by any permutation,
    has the same number of relations, the same longest chain and the same in/out-degree spectrum.
B6  (renormalisation scale) With the one-loop flow mu dg/dmu = -b0 g^3 the scale
    Lam = mu exp(-1/(2 b0 g^2)) does not depend on mu: (mu d/dmu + beta d/dg) Lam = 0.
    It is the invariant of change 5, and it has the dimension of a mass.
B7  (units and renormalisation scale together) Lam is homogeneous of degree one in mu. If a change
    of units by s rescales mu with every mass, Lam/v is unchanged; if mu is held fixed while the
    masses are rescaled, Lam/v changes by 1/s. A change of units with a fixed regulator is therefore
    not a change of description: it changes the invariant of proofs/scale.py.
"""
import itertools

import numpy as np
import sympy as sp


def b1_boost_preserves_interval():
    w = sp.symbols("w", real=True)                      # rapidity
    L = sp.Matrix([[sp.cosh(w), -sp.sinh(w), 0, 0], [-sp.sinh(w), sp.cosh(w), 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
    eta = sp.diag(-1, 1, 1, 1)
    assert sp.simplify(L.T * eta * L - eta) == sp.zeros(4, 4)
    return True


def b2_buckingham():
    # columns: hbar, c, G, m_e, m_p, e^2/(4 pi eps0); rows: mass, length, time
    D = sp.Matrix([[1, 0, -1, 1, 1, 1],
                   [2, 1, 3, 0, 0, 3],
                   [-1, -1, -2, 0, 0, -2]])
    assert D.rank() == 3 and len(D.nullspace()) == 3
    alpha = sp.Matrix([-1, -1, 0, 0, 0, 1])
    beta = sp.Matrix([0, 0, 0, 1, -1, 0])
    alpha_G = sp.Matrix([-1, -1, 1, 0, 2, 0])
    for vec in (alpha, beta, alpha_G):
        assert D * vec == sp.zeros(3, 1)                # dimensionless
    assert sp.Matrix.hstack(alpha, beta, alpha_G).rank() == 3      # independent: a basis
    return True


def b3_conformal_scalar_in_frw():
    eta, x, y, z = sp.symbols("eta x y z", real=True)
    m = sp.symbols("m", real=True)
    a = sp.Function("a", positive=True)(eta)
    chi = sp.Function("chi")(eta, x, y, z)
    phi = chi / a
    lap = lambda f: sum(sp.diff(f, q, 2) for q in (x, y, z))
    R = 6 * sp.diff(a, eta, 2) / a ** 3                 # Ricci scalar of the conformally flat metric
    # Box phi = -a^-4 d_eta(a^2 d_eta phi) + a^-2 lap phi  for g = a^2 diag(-1,1,1,1)
    box = -sp.diff(a ** 2 * sp.diff(phi, eta), eta) / a ** 4 + lap(phi) / a ** 2
    op = box - sp.Rational(1, 6) * R * phi - m ** 2 * phi
    flat = -sp.diff(chi, eta, 2) + lap(chi) - m ** 2 * a ** 2 * chi
    assert sp.simplify(a ** 3 * op - flat) == 0
    return True


def b4_reparametrisation():
    m, k = sp.symbols("m k", positive=True)
    u = sp.symbols("u0:4", real=True)
    eta = sp.diag(-1, 1, 1, 1)
    L = lambda vel: -m * sp.sqrt(-sum(eta[i, i] * vel[i] ** 2 for i in range(4)))
    assert sp.simplify(L([k * q for q in u]) - k * L(u)) == 0           # degree one: the action is parameter free
    p = [sp.diff(L(u), q) for q in u]
    H = sum(pi * q for pi, q in zip(p, u)) - L(u)
    assert sp.simplify(H) == 0                                          # Euler's theorem: no Hamiltonian for the parameter
    mass_shell = sum(eta[i, i] * p[i] ** 2 for i in range(4)) + m ** 2
    assert sp.simplify(mass_shell) == 0                                 # the constraint that replaces it
    return True


def _closure(rel):
    n = len(rel)
    r = rel.copy()
    for k, i, j in itertools.product(range(n), repeat=3):
        if r[i, k] and r[k, j]:
            r[i, j] = True
    return r


def _invariants(r):
    n = len(r)
    longest = [1] * n
    order = sorted(range(n), key=lambda i: r[:, i].sum())               # by number of predecessors
    for j in order:
        for i in range(n):
            if r[i, j]:
                longest[j] = max(longest[j], longest[i] + 1)
    return int(r.sum()), max(longest), sorted(r.sum(0).tolist()), sorted(r.sum(1).tolist())


def b5_relabelling(n=9, trials=20, seed=7):
    rng = np.random.default_rng(seed)
    for _ in range(trials):
        r = _closure(np.triu(rng.random((n, n)) < 0.3, 1))
        perm = rng.permutation(n)
        relabelled = r[np.ix_(perm, perm)]
        assert _invariants(r) == _invariants(relabelled)
    return True


mu, g, b0, s, v = sp.symbols("mu g b_0 s v", positive=True)
LAMBDA = mu * sp.exp(-1 / (2 * b0 * g ** 2))


def b6_rg_invariant_scale():
    beta_g = -b0 * g ** 3
    assert sp.simplify(mu * sp.diff(LAMBDA, mu) + beta_g * sp.diff(LAMBDA, g)) == 0
    return True


def b7_units_need_the_regulator():
    co_transformed = LAMBDA.subs(mu, s * mu) / (s * v)
    assert sp.simplify(co_transformed - LAMBDA / v) == 0
    regulator_fixed = LAMBDA / (s * v)
    assert sp.simplify(regulator_fixed / (LAMBDA / v) - 1 / s) == 0
    return True


ALL = [b1_boost_preserves_interval, b2_buckingham, b3_conformal_scalar_in_frw, b4_reparametrisation,
       b5_relabelling, b6_rg_invariant_scale, b7_units_need_the_regulator]

if __name__ == "__main__":
    for f in ALL:
        print(f.__name__, "proved" if f() else "FAILED")
