"""Bridge 3: fixed against dynamical structure (absolute structures), and what it gives the principle.

Ground: D. Giulini, "Some remarks on the notions of general covariance and background independence",
arXiv:gr-qc/0603087, Lect. Notes Phys. 721, 105 (2007), read in full on 2026-12-07 (pdftotext of the
arXiv PDF). Definition 7 there (after Anderson and Friedman): "Any field which is either not dynamical
or whose solutions are all locally diffeomorphism equivalent is called an absolute structure." Giulini
also notes, from Moser's theorem, that metric volume elements modulo constant factors are absolute in
pure gravity: locally one can always choose coordinates with |det g| = 1.

F1  One scale alone is locally absolute. For any positive density rho(x1, ..., xn) the map
    y1 = integral_0^x1 rho(s, x2, ..., xn) ds, yk = xk (k > 1) has Jacobian determinant rho: in the
    new coordinates the density is 1. So a single field of scale (a density, a mass per volume, a
    conformal factor read as a density) carries no local content by itself.
F2  A ratio of two scales is not. For two densities rho_A, rho_B the ratio r = rho_A / rho_B is a scalar
    function: under any change of coordinates and any common change of units Omega(x) it is pulled
    back, r'(y) = r(x(y)). Its level sets and the vanishing or not of its gradient are invariant. A non-
    constant r cannot be made constant by any admissible change of description.
F3  Hence, in the sense of Definition 7, "the" scale of matter is absolute, and the only candidates
    for non-absolute (dynamical) scale structure are dimensionless ratios such as v/Lambda_QCD
    (proofs/scale.py, S2). In the Standard Model with general relativity these ratios are constants of
    the Lagrangian: not dynamical, so absolute by the first clause of Definition 7. Counting them:
    with base units (mass, length, time) the quantities hbar, c, G, v, Lambda_QCD form a dimension
    matrix of rank 3, so exactly two independent dimensionless ratios, v/M_Pl and Lambda_QCD/M_Pl,
    are fixed constants. (Masses of individual fermions add Yukawa couplings, already dimensionless.)
F4  The principle stated as a selection rule: "an objective theory contains no absolute structure
    except the causal (conformal) class" requires v/M_Pl and Lambda/M_Pl to be values of fields.
    Then N2 to N5 bound those fields' couplings. The rule is not refutable by a null result (a field
    may couple arbitrarily weakly), only confirmable; this is Kretschmann's objection in a new place,
    and it is recorded as such. What can be tested is O6, and its numbers bound it.
"""
import sympy as sp


def f1_single_scale_can_be_gauged_away():
    x1, x2, x3, s = sp.symbols("x1 x2 x3 s", real=True)
    rho = sp.Function("rho", positive=True)
    y1 = sp.Integral(rho(s, x2, x3), (s, 0, x1))
    Y = sp.Matrix([y1, x2, x3])
    J = Y.jacobian(sp.Matrix([x1, x2, x3]))
    assert sp.simplify(J.det().doit() - rho(x1, x2, x3)) == 0
    return True


def f2_ratio_is_invariant():
    x, y, k = sp.symbols("x y k", real=True)
    Om = sp.Function("Omega", positive=True)(x)
    rA, rB = sp.Function("rho_A", positive=True)(x), sp.Function("rho_B", positive=True)(x)
    # common change of units: both scale by the same Omega(x) power
    ratio = rA / rB
    assert sp.simplify((Om ** k * rA) / (Om ** k * rB) - ratio) == 0
    # change of coordinates x = X(y): the ratio is pulled back; its derivative obeys the chain rule,
    # so it vanishes at a point iff it vanishes at the image point (X' != 0)
    X = sp.Function("X")(y)
    pulled = ratio.subs(x, X)
    lhs = sp.diff(pulled, y)
    rhs = sp.diff(ratio, x).subs(x, X) * sp.diff(X, y)
    assert sp.simplify(lhs - rhs) == 0
    return True


def f3_count_fixed_ratios():
    # columns: hbar, c, G, v (mass), Lambda_QCD (mass); rows: mass, length, time
    D = sp.Matrix([[1, 0, -1, 1, 1],
                   [2, 1, 3, 0, 0],
                   [-1, -1, -2, 0, 0]])
    assert D.rank() == 3
    null = D.nullspace()
    assert len(null) == 2
    # v / M_Pl with M_Pl = sqrt(hbar c / G): exponents (-1/2, -1/2, 1/2, 1, 0)
    v_over_mpl = sp.Matrix([-sp.Rational(1, 2), -sp.Rational(1, 2), sp.Rational(1, 2), 1, 0])
    lam_over_mpl = sp.Matrix([-sp.Rational(1, 2), -sp.Rational(1, 2), sp.Rational(1, 2), 0, 1])
    assert D * v_over_mpl == sp.zeros(3, 1) and D * lam_over_mpl == sp.zeros(3, 1)
    assert sp.Matrix.hstack(v_over_mpl, lam_over_mpl).rank() == 2
    return True


ALL = [f1_single_scale_can_be_gauged_away, f2_ratio_is_invariant, f3_count_fixed_ratios]

if __name__ == "__main__":
    for f in ALL:
        print(f.__name__, "proved" if f() else "FAILED")
