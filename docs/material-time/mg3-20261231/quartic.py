"""MG III R05F. Fixed fourth-order envelope and signed examples."""

from mpmath import mp
import sympy as sy

mp.dps = 175
r, e, L = sy.symbols("r e L", positive=True)
s = sy.sqrt(1-r*r)
D = 1-2*r**2
t = (r*s)**4/(e*L)
A = e/2*(sy.log(1+t)-t/(1+t))
first = 2*r**3*s**2*D*t/(L*(1+t)**2)
second = 2*r**2*t/(L*(1+t)**2)*(-2*r**4+r**2-1+8*D**2/(1+t))
assert sy.cancel(sy.diff(A,r)-first) == 0
assert sy.cancel(sy.diff(first,r)-second) == 0
assert sy.cancel(r*s*s*first-2*e*D*t**2/(1+t)**2) == 0
assert sy.limit(A/r**8, r, 0) == 1/(4*e*L**2)
assert sy.limit(A/(1-r*r)**4, r, 1, dir='-') == 1/(4*e*L**2)
print("PASS symbolic derivatives, origin and high-speed orders")


def shape(w,eps,scale):
    s = 1/mp.hypot(1,w)
    r = w*s
    D = 1-2*r*r
    t = (r*s)**4/(eps*scale)
    a = eps/2*(mp.log1p(t)-t/(1+t))
    first = 2*r**3*s**2*D*t/(scale*(1+t)**2)
    second = 2*r*r*t/(scale*(1+t)**2)*(-2*r**4+r*r-1+8*D**2/(1+t))
    assert abs(second)*s**3 <= 5/scale
    assert s*abs(first) <= r/(2*scale)
    return r,s,a,first,second


def state(u,p,eps,scale,sign):
    # Solve u*w - sign*A'(w/sqrt(1+w^2)) = p using the uniform contraction.
    w = p/u
    for _ in range(160):
        r,s,a,first,second = shape(w,eps,scale)
        if abs(u*w-p-sign*first) <= mp.mpf("1e-150")*(1+p):
            break
        w = (p+sign*first)/u
    else:
        raise ArithmeticError("fixed point did not converge")
    gap = sign*a-(p*s-u*r)**2/(mp.hypot(u,p)+u*s+p*r)
    curvature = s**3/(u-sign*s**3*second)
    assert curvature > 0
    assert abs(s-u/mp.hypot(u,p)) <= 2*eps/u+mp.mpf("1e-145")
    assert sign*gap >= 0
    assert abs(gap) <= p**4*8/scale
    return gap,curvature,r


def bounds(y,X,C,d):
    a = 1/y
    kap = 1/mp.hypot(1,X)**3
    rho = (mp.hypot(1,X)+1)/(mp.hypot(y,X)+y)
    b = kap*(1-a*a)/4
    j = int(mp.ceil(mp.log(b)/mp.log(rho)))
    k = int(mp.ceil(mp.log(1/d)/(4*mp.log(y))))
    assert rho**j <= b < rho**(j-1)
    assert a**(4*k) <= d < a**(4*(k-1))
    # Aggregate quadratic penalty for the k splits via a geometric sum.
    geom = (1-a**(2*k))/(1-a*a)
    assert kap/(8*geom) >= b/2
    return C*X**4*a**(4*k)+k*d, C*(2*X)**4*a**(4*k)+(k+j)*d


def dual(U,b,q,eps,scale,sign,d):
    s = mp.sqrt(1-b*b)
    p = U*b/s
    for _ in range(50):
        h,k,r = state(1,p,eps,scale,sign)
        H,K,R = state(U,p,eps,scale,sign)
        lo,hi = mp.hypot(1,p),mp.hypot(U,p)
        grad = q*R+(1-q)*(p/hi+r-p/lo)-b
        cur = q*K+(1-q)*(U**2/hi**3+k-1/lo**3)
        assert cur > 0
        if abs(grad)<mp.mpf("1e-130"):
            break
        p -= grad/cur
    else:
        raise ArithmeticError("mixed dual solve failed")
    value = hi+(1-q)*h+q*H-b*p-U*s-sign*shape(b/s,eps,scale)[2]
    assert abs(value) <= (1-q)*d+mp.mpf("1e-132")
    return abs(value)/d


def check(y,X,C,j):
    d = mp.mpf(10)**(-j)
    L = max(80*y,8/C)
    eps = d/(2*mp.log(y))
    J = d*mp.log(1/d)/(4*mp.log(y))
    upper,lower = bounds(y,X,C,d)
    hs = {}
    worst,largest = mp.mpf(0),mp.mpf(0)
    unit = mp.root(eps*L,4)
    for sign in (-1,1):
        for p in (mp.mpf(0),unit/10,unit,X/10,X,10*X,1/unit):
            h,k,v = state(1,p,eps,L,sign)
            H,K,V = state(y,p,eps,L,sign)
            assert abs(H-h) <= d
            assert max(abs(h),abs(H)) <= C*p**4
            if p<=X:
                assert -lower <= h <= upper
            if p==X:
                hs[sign]=h
            worst = max(worst,abs(H-h)/d)
            for q in (mp.mpf(0),mp.mpf("0.4"),mp.mpf(1)):
                blend = q*H+(1-q)*h
                assert abs(blend-h)<=q*d and abs(blend-H)<=(1-q)*d
                assert q*K+(1-q)*(y*y/mp.hypot(y,p)**3+k-1/mp.hypot(1,p)**3)>0
                assert abs(blend)<=C*p**4
        for q in (mp.mpf(0),mp.mpf("0.4"),mp.mpf(1)):
            largest = max(largest,dual(y,mp.mpf("0.6"),q,eps,L,sign,d))
    return [(hs[1]-hs[-1])/(2*J),worst,largest]


print("M/m R/m C0 exponent half_distance_over_J preblend_gap_over_d mixed_lag_error_over_d")
for params in ((mp.mpf(4)/3,1,1),(mp.mpf(2),mp.mpf('0.5'),mp.mpf('0.001')),(mp.mpf(301)/300,1,1)):
    y,X,C=map(mp.mpf,params)
    for j in (3,6,12,24,50,100):
        print(mp.nstr(y,8),mp.nstr(X,3),mp.nstr(C,3),j,*(mp.nstr(x,10) for x in check(y,X,C,j)))
print("PASS 18 cases, 108 mixed stationary lag checks")
