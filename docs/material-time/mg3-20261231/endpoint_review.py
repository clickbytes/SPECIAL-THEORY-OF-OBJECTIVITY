"""MG III R05D. Endpoint witness and exploratory signed-pair controls."""

from mpmath import mp
import sympy as sp
import sys

pilot = "--pilot" in sys.argv

mp.dps = 175
r, e, L = sp.symbols("r e L", positive=True)
t = r**2*(1-r**2)/(e*L)
A = e*(sp.log(1+t)-t/(1+t))
dr = 2*r*(1-2*r**2)*t/(L*(1+t)**2)
d2r = (2*(1-6*r**2)*t/(L*(1+t)**2)
       + 4*(1-2*r**2)**2*t*(1-t)/(L*(1-r**2)*(1+t)**3))
assert sp.cancel(sp.diff(A, r)-dr) == 0
assert sp.cancel(sp.diff(dr, r)-d2r) == 0
assert sp.cancel(r*(1-r**2)*dr-2*e*(1-2*r**2)*t**2/(1+t)**2) == 0
assert sp.limit(A/r**4, r, 0) == 1/(2*e*L**2)
assert sp.limit(A/(1-r**2)**2, r, 1, dir='-') == 1/(2*e*L**2)
print("PASS derivatives, global numerator and endpoint orders")


def shape(y, eps, scale):
    # y = r/s, equivalent to the magnitude of the conventional momentum over u.
    s = 1/mp.hypot(1, y)
    r = y*s
    t = (r*s)**2/(eps*scale)
    a = eps*(mp.log1p(t)-t/(1+t))
    first = 2*r*(1-2*r*r)*t/(scale*(1+t)**2)
    second_scaled = (2*(1-6*r*r)*t*s**3/(scale*(1+t)**2)
                     + 4*(1-2*r*r)**2*t*(1-t)*s/(scale*(1+t)**3))
    return r, s, a, first, second_scaled


def shift(u, P, eps, scale, sign):
    # Newton in y. Parent study uses bisection in speed.
    y = P/u
    for _ in range(60):
        r, s, a, first, second = shape(y, eps, scale)
        slope = u-sign*second
        assert slope > 0
        residual = u*y-sign*first-P
        if abs(residual) < mp.mpf("1e-150")*(1+P):
            break
        y -= residual/slope
        assert y > 0
    else:
        raise ArithmeticError("stationary rapidity solve did not converge")
    ref = mp.hypot(u, P)
    # Rationalize the difference of the two square-root terms at small eps.
    h = sign*a-(P*s-u*r)**2/(ref+u*s+P*r)
    assert h >= sign*shape(P/u, eps, scale)[2] - mp.mpf("1e-145")
    assert h <= sign*a + mp.mpf("1e-145")
    assert ref-P+h > 0
    factor = 1 if scale == 1 else (1-1/(2*scale))**(-2)
    assert abs(s-u/ref) <= 2*eps/u*(factor if pilot else 1) + mp.mpf("1e-145")
    return h, s**3/slope, r


def direct(u, P, eps, scale, sign):
    # Extra cross-check without the derivative. Ternary search in r.
    def objective(x):
        z = x*x*(1-x*x)/(eps*scale)
        return u*mp.sqrt(1-x*x)+x*P+sign*eps*(mp.log1p(z)-z/(1+z))

    lo, hi = mp.mpf(0), mp.mpf(1)
    for _ in range(440):
        x, y = (2*lo+hi)/3, (lo+2*hi)/3
        if objective(x) > objective(y):
            hi = y
        else:
            lo = x
    return objective((lo+hi)/2)-mp.hypot(u, P)


def probe(U, X, j):
    d = mp.mpf(10)**(-j)
    L = mp.log(1/d) if pilot else 32*U
    assert L > 4
    eps0 = d/(2*mp.log(U))
    eps = eps0*(1-1/(2*L))**2 if pilot else eps0
    signed = {}
    worst = mp.mpf(0)
    for sign, scale, ep in [(1, mp.mpf(1), eps0), (1, L, eps), (-1, L, eps)]:
        for P in [mp.mpf(0), mp.sqrt(ep*scale), X/10, X, 10*X, 1/mp.sqrt(ep*scale)]:
            h, cur, v = shift(mp.mpf(1), P, ep, scale, sign)
            H, cur_M, v_M = shift(U, P, ep, scale, sign)
            assert abs(H-h) <= d
            worst = max(worst, abs(H-h)/d)
            if P == X:
                if U == mp.mpf(4)/3 and j in (3, 100):
                    assert abs(h-direct(1,P,ep,scale,sign)) < mp.mpf("1e-140")
                if scale == 1:
                    base = h
                else:
                    signed[sign] = h
            if scale > 1:
                if not pilot:
                    assert abs(cur*mp.hypot(1,P)**3-1) <= 13/(2*L)
                for q in (mp.mpf(0), mp.mpf("0.4"), mp.mpf(1)):
                    blend = (1-q)*h+q*H
                    assert abs(blend-h) <= q*d
                    assert abs(blend-H) <= (1-q)*d
                    assert q*cur_M + (1-q)*(U**2/mp.hypot(U,P)**3 + cur-1/mp.hypot(1,P)**3) > 0
    assert signed[-1] < 0 < signed[1]
    if X==1:
        assert abs(signed[1]+signed[-1]) < mp.mpf("1e-145")
    normal = d*mp.log(1/d)/(2*mp.log(U))
    return [base/normal, signed[1]/normal, -signed[-1]/normal,
            (signed[1]-signed[-1])/(2*normal), worst]


print("M/m R/m j endpoint signed+ signed- half_distance max_gap_over_d")
for U, X in [(mp.mpf(4)/3,mp.mpf(1)), (mp.mpf(301)/300,mp.mpf(1)), (mp.mpf(2),mp.mpf("0.5"))]:
    for j in (3,6,12,24,50,100):
        print(mp.nstr(U,8), mp.nstr(X,3), j, *(mp.nstr(x,10) for x in probe(U,X,j)))
print("PASS 18 cases. Selected ternary comparisons and blend checks passed.")


def check_blended_dual(U, j, sign, q, b):
    # Independently solve the post-blend heavy lag at a given velocity.
    d = mp.mpf(10)**(-j)
    scale = 32*U
    ep = d/(2*mp.log(U))
    sm = mp.sqrt(1-b*b)
    p = U*b/sm
    for _ in range(60):
        h, k, v = shift(mp.mpf(1),p,ep,scale,sign)
        H, K, V = shift(U,p,ep,scale,sign)
        s1, sU = mp.hypot(1,p), mp.hypot(U,p)
        dv = (1-q)*(p/sU+v-p/s1)+q*V-b
        curvature = (1-q)*(U**2/sU**3+k-1/s1**3)+q*K
        assert curvature > 0
        if abs(dv)<mp.mpf("1e-135"):
            break
        p -= dv/curvature
    else:
        raise ArithmeticError("blended stationary solve did not converge")
    error = sU+(1-q)*h+q*H-b*p-U*sm-sign*shape(b/sm,ep,scale)[2]
    assert abs(error)<=(1-q)*d+mp.mpf("1e-135")
    return abs(error)/d


if not pilot:
    total = 0
    peak = 0
    for U in (mp.mpf(4)/3,mp.mpf(301)/300,mp.mpf(2)):
        for j in (3,12,100):
            for sign in (-1,1):
                for b in (mp.mpf("0.1"),mp.mpf("0.6"),mp.mpf("0.999")):
                    for q in (mp.mpf(0),mp.mpf("0.4"),mp.mpf(1)):
                        peak = max(peak,check_blended_dual(U,j,sign,q,b))
                        total += 1
    print("PASS", total, "post-blend stationary lag comparisons, peak/d", mp.nstr(peak,10))
