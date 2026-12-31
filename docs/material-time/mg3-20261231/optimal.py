"""MG III R05D. Energies divided by the lighter rest energy in each run."""
import json
from mpmath import mp
mp.dps=160


def psi(t):
    return mp.log1p(t)-t/(1+t)


def h(u,x,e):
    # Scalar equation for the radial speed, monotone from the concavity proof.
    lo,hi=mp.mpf(0),mp.mpf(1)
    for _ in range(510):
        b=(hi+lo)/2
        t=b*b/e
        derivative=2*b*t/(1+t)**2
        test=u*b/mp.sqrt(1-b*b)-derivative
        if test>x:
            hi=b
        else:
            lo=b
    s=mp.sqrt(1-b*b)
    val=u*s+e*psi(t)+x*b-mp.hypot(u,x)
    assert abs(u*b/s-derivative-x)<mp.mpf('1e-137')*(1+x)
    assert val+mp.mpf('1e-138')>=e*psi((x/mp.hypot(u,x))**2/e)
    return val


def minimum(A,b,d):
    k=max(0,int(mp.ceil(mp.log(d/(A*(1-b)))/mp.log(b))))
    f=lambda i:A*b**i+d*i
    assert (not k or f(k-1)>=f(k)) and f(k+1)>=f(k)
    return k,f(k)


def test(m,M,R,exponent):
    y=M/m
    a=1/y
    X=R/m
    d=mp.mpf(10)**(-exponent)
    e=d/(2*mp.log(y))
    rho=(mp.hypot(1,X)+1)/(mp.hypot(y,X)+y)
    kap=(1+X*X)**(-mp.mpf('1.5'))
    bstar=kap*(1-a*a)
    j=0
    while rho**j>bstar/2:
        j+=1
    b0=rho**j
    C=b0/(1-b0/bstar)
    b=b0
    for i in range(21):
        assert mp.almosteq(b,b0*a**(2*i)/(1-b0*(1-a**(2*i))/bstar),
                           rel_eps=mp.mpf('1e-135'))
        assert 0<b<=C*a**(2*i)
        b=a*a*b/(1-b/kap)
    ku,pos=minimum(X**2/(2*(y-1)),a*a,d)
    kl,neg=minimum(C*X*X/2,a*a,d)
    bound=max(pos+d,neg+j*d)
    maxgap=mp.mpf(0)
    for x in [X/10,X,10*X]:
        l=h(mp.mpf(1),x,e)
        r=h(y,x,e)
        assert abs(r-l)<=d
        maxgap=max(maxgap,abs(r-l)/d)
        if x==X:
            witness=l
            assert l<=bound
    denom=d*mp.log(1/d)
    return dict(m=float(m),M=float(M),R=float(R),minus_log10_delta_over_m=exponent,
                j=j,ku=ku,kl=kl,ratio_lower=float(witness/denom),
                ratio_upper=float(bound/denom),limit=float(1/(2*mp.log(y))),
                max_checked_gap_over_delta=float(maxgap))


if __name__=='__main__':
    data=[test(*map(mp.mpf,params),p) for params in
          [(3,4,3),(30,40,30),(3,'3.01',3),(1,2,'0.5')]
          for p in (3,6,12,24,50,100)]
    for i in range(6):
        assert all(data[i][k]==data[i+6][k] for k in ('ratio_lower','ratio_upper','limit'))
    print(json.dumps(data,indent=2))
