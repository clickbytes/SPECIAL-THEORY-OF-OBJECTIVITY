"""R03F. Rational root isolation and deterministic interval classification."""
import sympy as sp
from mpmath import mp

from bands_replay import WORDS, twisted
from tuned_replay import repeated_trace

lam = sp.symbols("lambda")


def polynomial(word, compliance):
    coeffs = repeated_trace(word, len(word), compliance)
    return sp.Poly.from_list(list(reversed(coeffs)), lam, domain=sp.QQ)


def interval(poly, low, high):
    """Enclose polynomial on rational interval with exact Horner evaluation."""
    left, right = 0, 0
    for c in poly.all_coeffs():
        terms = left*low, left*high, right*low, right*high
        left, right = min(terms)+c, max(terms)+c
    return left, right


def real(v):
    return mp.mpf(int(v.p))/int(v.q)


def numerical_check(a, c, compliance, eig, tr):
    mp.dps = 115
    phase = mp.acos(real(tr)/2)
    reports=[]
    for word in (a,c):
        weights=[1/real(compliance[int(i)]) for i in word]
        vals = mp.eighe(twisted(weights, phase), eigvals_only=True)
        error, rank = min((abs(v-real(eig)), j+1) for j,v in enumerate(vals))
        if error >= mp.mpf("1e-55"):
            raise ArithmeticError((error, rank))
        reports.append((rank, mp.nstr(error, 4)))
    print("  phase",mp.nstr(phase, 16),"bands A,C by ascending lambda",reports)


def analyze(name,compliance):
    a,b,c = WORDS[-1]
    ta,tb,tc = (polynomial(w,compliance) for w in (a,b,c))
    assert ta==tb
    diff = tc - ta
    factor, parts = diff.factor_list()
    print(name,"compliance",compliance,"delta =",factor)
    for poly, mult in parts:
        print("  factor",poly.as_expr(),"multiplicity",mult)
    assert factor*sp.prod(p.as_expr()**m for p,m in parts).expand()==diff.as_expr()
    order = min(i[0] for i in diff.monoms())
    q=diff.exquo(sp.Poly(lam**order,lam,domain=sp.QQ))
    assert q.eval(0)!=0
    boundary=sp.gcd(q,ta*ta-4)
    print("order",order,"residual degree",q.degree(),"boundary gcd",boundary.as_expr())
    real_roots = q.intervals(eps=sp.Rational(1,10**90))
    counts={"negative":0,"in":0,"out":0,"edge":0,"unresolved":0}
    outside_lower=[]
    for (lo,hi),m in real_roots:
        assert hi-lo <= sp.Rational(1,10**90)
        if hi<0:
            counts["negative"]+=m
            continue
        assert lo>0
        middle=(lo+hi)/2
        left,right=interval(ta,lo,hi)
        if left>2 or right < -2:
            tag="out"
            outside_lower.append(max(left-2,-2-right))
        elif left > -2 and right < 2:
            tag="in"
        elif boundary.count_roots(lo,hi):
            tag="edge"
        else:
            tag="unresolved"
        print("lambda",sp.N(middle,16),"mult",m,"trace",sp.N(ta.eval(middle),16),
              "enclosure width",sp.N(right-left,3),tag)
        counts[tag]+=m
        if tag=="in":
            numerical_check(a,c,compliance,middle,ta.eval(middle))
    assert q.count_roots(-sp.oo,sp.oo)==len(real_roots)
    print("counts by multiplicity",counts,"non-real",q.degree()-sum(counts.values()))
    # Regression expectations recorded after the first complete run.
    assert order=={"baseline":4,"tuned":5}[name]
    assert q.degree()==16-order and boundary.degree()==0
    assert counts["out"]==q.degree()-2 and len(real_roots)==counts["out"]
    assert sum(counts.values())==counts["out"]
    if outside_lower:
        gap=min(outside_lower)
        print("certified minimum distance of out-of-band trace from [-2,2] >",
              sp.floor(gap*10**10)/10**10 - sp.Rational(1,10**10))


if __name__=="__main__":
    analyze("baseline",(sp.S.One,sp.Rational(1,4),sp.Rational(1,25)))
    analyze("tuned",(sp.Rational(31,19),sp.Rational(23,95),sp.S.One))
