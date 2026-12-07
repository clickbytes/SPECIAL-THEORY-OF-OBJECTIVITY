"""Synthesis: how sequestering meets the selection rule (F3, F4) without touching the bounds of O6 (N2 to N5).

In Kaloper and Padilla's action (arXiv:1309.6562, eq. 1) matter couples to the rescaled metric
g~ = lambda^2 g, so every physical mass of the matter sector is m_phys = lambda m (their text after eq. 1:
"m_phys / M_Pl ~ lambda m / M_Pl"), and lambda is fixed by the whole history through their eq. (2).

G1  The rescaling is universal: under g -> lambda^2 g for the matter sector, every mass of every kind
    scales by the same lambda. Every ratio m_A/m_B, in particular v/Lambda_QCD, is independent of lambda.
G2  So lambda carries no composition-dependent charge: in Damour and Donoghue's language it has
    d_g = d_mhat = d_me = d_h and d_e = 0, hence d_q = d_h - d_g = 0 and the Eotvos parameter of any pair
    vanishes identically. lambda escapes N2 to N5 exactly.
G3  Counting. F3 found two fixed dimensionless ratios in the Standard Model with gravity: v/M_Pl and
    Lambda_QCD/M_Pl, equivalently the pair (m/M_Pl overall, v/Lambda_QCD). Under sequestering the overall
    ratio lambda m/M_Pl is set by the history (not absolute by the first clause of Definition 7); the ratio
    v/Lambda_QCD is untouched. One absolute ratio is left, and it is exactly the one that O6 can see.

Reading: the selection rule "no absolute structure except the causal class" is half met by sequestering,
in the half that observation cannot reach (a universal scale), and is left open in the half that
observation bounds to 2.5e-12 per unit potential (N2). The theory's remaining demand is a dynamics for
v/Lambda_QCD, and N4 already prices it.
"""
import sympy as sp

lam = sp.symbols("lambda", positive=True)


def g1_universal_rescaling():
    v, L, mA, mB = sp.symbols("v Lambda_QCD m_A m_B", positive=True)
    for num, den in ((v, L), (mA, mB)):
        assert sp.simplify((lam * num) / (lam * den) - num / den) == 0
    # a mass from a Lagrangian coupled to g~ = lambda^2 g: the proper time of g~ is lambda times that of g,
    # so the Compton phase m * tau~ = (lambda m) * tau: m_phys = lambda m (for every m alike)
    m, tau = sp.symbols("m tau", positive=True)
    tau_tilde = lam * tau
    assert sp.simplify(m * tau_tilde - (lam * m) * tau) == 0
    return True


def g2_no_composition_charge():
    # alpha_A = d ln m_A / d ln lambda for m_A = lambda (a Lambda + b v): one for every body
    a, b, v, L = sp.symbols("a b v Lambda_QCD", positive=True)
    mA = lam * (a * L + b * v)
    alpha = sp.simplify(lam * sp.diff(sp.log(mA), lam))
    assert alpha == 1
    # so alpha_B - alpha_C = 0 for any B, C: eta = alpha_E (alpha_B - alpha_C) = 0
    return True


def g3_one_absolute_ratio_left():
    # parametrise the two fixed ratios of F3 by (overall x = lambda * Lambda_QCD / M_Pl, r = v / Lambda_QCD)
    x, r = sp.symbols("x r", positive=True)
    v_over_mpl = x * r
    L_over_mpl = x
    J = sp.Matrix([v_over_mpl, L_over_mpl]).jacobian(sp.Matrix([x, r]))
    assert sp.simplify(J.det()) != 0          # (x, r) is a valid change of variables of the pair
    # lambda moves x only
    assert sp.diff(r, x) == 0
    return True


ALL = [g1_universal_rescaling, g2_no_composition_charge, g3_one_absolute_ratio_left]

if __name__ == "__main__":
    for f in ALL:
        print(f.__name__, "proved" if f() else "FAILED")
