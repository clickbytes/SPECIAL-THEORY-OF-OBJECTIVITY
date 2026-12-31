"""Finite two-gap coverage. Dimensionless m=1, M=2, R=1. Arithmetic, not interval code."""
import json
from math import ceil, log, sqrt
from fractions import Fraction as Q
import mpmath as mp
from scipy.optimize import brentq

kappa = 1/3
rho = (sqrt(2)+1)/(sqrt(5)+2)

def run(h, noise):
    theta = noise+h*h
    steps = ceil(log(theta)/log(rho))
    K = 1+(steps+1)*4*(1+1/kappa)
    target = 4*(K*theta+K*K*h*h)
    # b=4/5, B=4, compatible e.g. with the conventional record.
    initial = (steps+1)*(noise+(4+8+4/3)*h)+theta
    e, r = initial, 1.
    history = []
    while e > target:
        T = sqrt(e)
        d = 2*T+(5*T+h)/kappa
        if r-d < .5:
            break
        # At radius r-2T even the heavy branch points outward
        # faster than the largest velocity used inside r-d, including mesh.
        new = theta+(steps+1)*(noise+4*(1+1/kappa)*T*h)
        assert new <= K*(theta+h*T)*(1+1e-14)
        assert new < .76*e
        history.append([e,r,d,new])
        e, r = new, r-d
    # Recompute all steps with different rounding and 65 decimal digits.
    with mp.workdps(65):
        H, N = map(lambda x: mp.mpf(str(x)), (h,noise))
        k = mp.mpf(1)/3
        z = N+H**2
        n = int(mp.ceil(mp.log(z)/mp.log((mp.sqrt(2)+1)/(mp.sqrt(5)+2))))
        assert n == steps
        E = z+(1+n)*(N+(12+mp.mpf(4)/3)*H)
        R = mp.mpf(1)
        for _ in history:
            D = (2+5/k)*mp.sqrt(E)+H/k
            v = lambda p:p/mp.sqrt(p*p+4)
            assert v(R-2*mp.sqrt(E))-2*mp.sqrt(E) > v(R-D)+2*mp.sqrt(E)+H
            R -= (2+5/k)*mp.sqrt(E)+H/k
            E = z+(n+1)*(N+4*(1+1/k)*H*mp.sqrt(E))
        assert abs(R-r) < 1e-13 and abs(E-e) < E*1e-13
    return dict(h=h, noise=noise, initial=initial, n=steps, target=target,
                reached=e<=target, final=e, radius=r, history=history)

def witness(n):
    h = 1/n
    # psi= (1-t^2)^3 / 2048 on [-1,1], t=4P/h-2
    # psi'' numerator -6+36t^2-30t^4 in [-6,24/5].
    assert 16*Q(6,2048) < Q(1,4)
    def f(p):
        return max(0.,1-(4*p/h-2)**2)**3/2048*h*h
    def df(p):
        t = 4*p/h-2
        return -24*h*t*max(0.,1-t*t)**2/2048
    assert f(.5*h) == h*h/2048
    assert all(f(j*h)==0 for j in range(-n,n+1))
    checks = 0
    worst = 0.
    for sign in (-1,1):
        for j in range(-4*n//5,4*n//5+1):
            b = j*h
            p = brentq(lambda p:p/sqrt(1+p*p)+sign*df(p)-b,-4.,4.,xtol=1e-15)
            ref = b/sqrt(1-b*b)
            assert abs(p-ref)<4e-15
            g = sqrt(1+p*p)+sign*f(p)-b*p
            worst = max(worst,abs(g-sqrt(1-b*b)))
            checks += 1
    assert worst<2e-15
    return dict(n=n,checks=checks,worst_dual=worst,peak=h*h/2048)

if __name__ == '__main__':
    print(json.dumps(dict(runs=[run(10.**-j,d) for d in (0.,1e-14)
                                for j in (3,5,7,9,12,16,24,40)],
                          witnesses=[witness(n) for n in (10,100,1000,10000)]),
                     indent=2))
