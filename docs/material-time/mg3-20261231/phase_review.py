"""One-dimensional clock review. Read phase.json beside this file or at argv[1]."""

from decimal import Decimal as D, getcontext
from fractions import Fraction as Q
import json
from pathlib import Path
import sys

import sympy as sy

getcontext().prec = 85
origin = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("phase.json")
data = json.loads(origin.read_text(encoding="utf-8"))


def inverse(m, e, p):
    """Maximize F(v)+v*p without differentiating F or using the momentum map."""
    m, e, p = map(D, (m, e, p))

    def obj(v):
        s = (1-v*v).sqrt()
        return m*s + e*(1-s)**2 + p*v

    lo, hi = D(-1), D(1)
    for _ in range(225):
        u, v = (2*lo+hi)/3, (lo+2*hi)/3
        if obj(u) <= obj(v):
            lo = u
        else:
            hi = v
    x = (lo+hi)/2
    return obj(x), x


def conventional(m, p):
    return (D(m)**2+D(p)**2).sqrt()


def comparison(m, e, p):
    x, v = inverse(m, e, p)
    y, w = inverse(m+1, e, p)
    gap0 = conventional(m+1, p) - conventional(m, p)
    if p and D(e):
        assert 0 < y-x < gap0
    else:
        assert abs(y-x-gap0) < D('1e-68')
    assert x > abs(p) and y > abs(p)
    # Test the exact convolution at Q = the lower-branch momentum at w,
    # obtained solely from the standard gap branch and total momentum.
    q = p-w/(1-w*w).sqrt()
    assert abs(inverse(m, e, q)[0]+conventional(1,p-q)-y) < D('1e-64')
    return v, w, y-x, gap0


def fq(x):
    return D(x.numerator)/D(x.denominator)


for row in data["fixed_P"]:
    p = D(row["P"])
    got = comparison(3, '0.25', p)
    for key, x in zip(("beta_ground", "beta_excited", "gap", "standard"), got, strict=True):
        assert abs(D(str(row[key]))-x) < D("1e-15")
    comparison(3, '0', p)

for v, source in zip([Q(0), Q(3,5), Q(4,5)], data["exact"], strict=True):
    s, lag, p, E, shell, dp = map(Q, source)
    assert s*s+v*v == 1 and lag == E-v*p == 3*s+(1-s)**2/4
    assert shell == E*E-p*p-9 and dp == p-3*v/s
    got, speed = inverse(3, '0.25', fq(p))
    assert abs(got-fq(E)) < D('1e-68') and abs(speed-fq(v)) < D('1e-35')

# Independent noninteracting example, common v=3/5. A and B have e=1/4.
ea, va = inverse(3, '0.25', D(87)/40)
eb, vb = inverse(4, '0.25', D(117)/40)
ec, vc = inverse(7, '0.5', D('5.1'))
wrong, _ = inverse(7, '0.25', D('5.1'))
assert max(abs(v-D('0.6')) for v in (va,vb,vc)) < D('1e-35')
assert abs(ea+eb-ec) < D('1e-68') and abs(ec-D('8.68')) < D('1e-68')
assert wrong < ec
# A different momentum split at the same total energy label costs more.
assert inverse(3, '0.25', D(2))[0]+inverse(4, '0.25', D('3.1'))[0] > ec
# Independent check of the unequal-P issue in the standard theory.
assert conventional(3,3)+conventional(3,1) < D(4*10+4**2).sqrt()

# Analytic perturbation hidden at all tested fixed-P points. The factors
# vanish to order two at the exact squared conventional speeds.
t = sy.symbols("t")
speeds2 = {sy.Rational(p*p, m*m+p*p) for m in (3,4) for p in (1,3,30)}
poly = sy.Poly(t**4*(1-t*t)**2*sy.prod((t*t-w)**2 for w in speeds2), t)
assert poly.degree() > 0 and poly.eval(sy.Rational(1,2)) > 0
for w in speeds2:
    assert poly.eval(sy.sqrt(w)) == poly.diff().eval(sy.sqrt(w)) == 0
assert poly.eval(0) == poly.diff().eval(0) == poly.diff().diff().eval(0) == 0
assert poly.eval(1) == poly.eval(-1) == 0
B = sum(abs(a) for a in poly.diff().diff().all_coeffs())
assert B > 0 and B/(B+1) < 1

# Component offsets satisfy one row per independently justified composition.
test_mats = {
    'AB=C': [[1,1,-1]],
    'AB=C, A=C': [[1,1,-1],[1,0,-1]],
    'AB=C, A=C, B=C': [[1,1,-1],[1,0,-1],[0,1,-1]],
}
nullities = [len(sy.Matrix(x).nullspace()) for x in test_mats.values()]
assert nullities == [2,1,0]
print("PASS raw fixed-P records", len(data["fixed_P"]), "and conventional controls")
print("PASS exact rows", len(data["exact"]), "and infimal convolution")
print("PASS extensive pair at P=5.1 has E=8.68, one-offset E=%.12f" % wrong)
print("PASS hidden finite-grid polynomial degree", poly.degree())
print("PASS independently imposed composition nullities", nullities)
print("PASS fixed lab relative momentum counterexample already in SR")
