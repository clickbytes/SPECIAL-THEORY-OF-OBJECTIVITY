"""Proposition S: only non-universal scale breaking is observable (postulate O6).

Model (assumption A-S1): the mass of a kind of matter X has two origins,

    m_X = a_X * Lam + b_X * v,        a_X, b_X >= 0 dimensionless,

Lam the strong-interaction scale, v the Higgs vacuum value. f_X = b_X v / m_X is the Higgs-made
fraction of the mass. Clocks made of X tick at a rate proportional to m_X (Compton frequency).
Everything below is proved symbolically with sympy; `python -m pytest` runs it.

S1  A common change of scale (Lam, v) -> (s Lam, s v) multiplies every mass by s: every ratio
    m_A / m_B is unchanged. A common factor is a change of units (time-matters D3-001, D3-008).
S2  d ln m_X / d ln v = f_X and d ln m_X / d ln Lam = 1 - f_X, so along any change of the two
    scales   d ln(m_A/m_B) = (f_A - f_B) d ln(v/Lam).
    One number, delta = ln(v/Lam), carries all that clocks of two kinds can compare.
S3  Free fall. A body whose mass depends on position through a field, with Lagrangian
    L = (1/2) m(x) xdot^2 - m(x) c^2, released at rest accelerates by a = -c^2 d ln m/dx.
    With S2 the difference between two kinds is  a_A - a_B = -c^2 (f_A - f_B) d(delta)/dx:
    the same number f_A - f_B, the same field delta.
S4  Common time (time-matters ARC-058). The matrix of rates R_ij = a_i Lam_j + b_i v_j of kinds
    i under conditions j has every 2x2 minor equal to (a_1 b_2 - a_2 b_1)(Lam_1 v_2 - Lam_2 v_1).
    So the kinds share one time (rank one) exactly when all kinds have the same composition
    a_i : b_i, or v/Lam is the same under all conditions.
"""
import sympy as sp

Lam, v, s, c = sp.symbols("Lambda v s c", positive=True)
aA, bA, aB, bB = sp.symbols("a_A b_A a_B b_B", positive=True)


def mass(a, b, L=Lam, V=v):
    return a * L + b * V


def higgs_fraction(a, b):
    return b * v / mass(a, b)


def s1_common_scale_is_units():
    ratio = mass(aA, bA) / mass(aB, bB)
    scaled = mass(aA, bA, s * Lam, s * v) / mass(aB, bB, s * Lam, s * v)
    assert sp.simplify(mass(aA, bA, s * Lam, s * v) - s * mass(aA, bA)) == 0
    assert sp.simplify(scaled - ratio) == 0
    return True


def s2_ratio_follows_one_number():
    m = mass(aA, bA)
    fA, fB = higgs_fraction(aA, bA), higgs_fraction(aB, bB)
    assert sp.simplify(v * sp.diff(sp.log(m), v) - fA) == 0
    assert sp.simplify(Lam * sp.diff(sp.log(m), Lam) - (1 - fA)) == 0
    # general variation: d ln(mA/mB) = (fA - fB) (d ln v - d ln Lam)
    dlnv, dlnL = sp.symbols("dlnv dlnL")
    lnr = sp.log(mass(aA, bA) / mass(aB, bB))
    d = v * sp.diff(lnr, v) * dlnv + Lam * sp.diff(lnr, Lam) * dlnL
    assert sp.simplify(d - (fA - fB) * (dlnv - dlnL)) == 0
    return True


def s3_free_fall():
    t = sp.symbols("t")
    x = sp.Function("x")(t)
    m = sp.Function("m")
    L = sp.Rational(1, 2) * m(x) * sp.diff(x, t) ** 2 - m(x) * c ** 2
    eom = sp.diff(sp.diff(L, sp.diff(x, t)), t) - sp.diff(L, x)
    acc = sp.solve(sp.Eq(eom, 0), sp.diff(x, t, 2))[0]
    at_rest = acc.subs(sp.diff(x, t), 0)
    X = sp.symbols("X")
    expected = -c ** 2 * sp.diff(sp.log(m(X)), X)
    assert sp.simplify(at_rest.subs(x, X).doit() - expected) == 0
    # with m_X(delta(x)): difference of accelerations = -c^2 (fA - fB) delta'
    delta = sp.Function("delta")(X)
    L0 = sp.symbols("Lambda_0", positive=True)          # Lam fixed, v = L0 exp(delta)
    mA = mass(aA, bA, L0, L0 * sp.exp(delta))
    mB = mass(aB, bB, L0, L0 * sp.exp(delta))
    fA = bA * L0 * sp.exp(delta) / mA
    fB = bB * L0 * sp.exp(delta) / mB
    da = -c ** 2 * (sp.diff(sp.log(mA), X) - sp.diff(sp.log(mB), X))
    assert sp.simplify(da + c ** 2 * (fA - fB) * sp.diff(delta, X)) == 0
    return True


def s4_common_time_is_rank_one():
    a1, b1, a2, b2, L1, v1, L2, v2 = sp.symbols("a_1 b_1 a_2 b_2 Lambda_1 v_1 Lambda_2 v_2", positive=True)
    R = sp.Matrix([[a1 * L1 + b1 * v1, a1 * L2 + b1 * v2],
                   [a2 * L1 + b2 * v1, a2 * L2 + b2 * v2]])
    assert sp.expand(R.det() - (a1 * b2 - a2 * b1) * (L1 * v2 - L2 * v1)) == 0
    return True


ALL = [s1_common_scale_is_units, s2_ratio_follows_one_number, s3_free_fall, s4_common_time_is_rank_one]

if __name__ == "__main__":
    for f in ALL:
        print(f.__name__, "proved" if f() else "FAILED")
