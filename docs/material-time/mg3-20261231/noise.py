"""Global noise witness. Evaluate lag costs at arbitrary precision."""
from mpmath import mp
import json
mp.dps=72
k=mp.mpf('.01')
def check(D):
    D=mp.mpf(D)
    def f(x):
        return k*D*mp.log1p(x*x/(D*(1+x*x)))
    def df(x):
        return 2*k*D*x/((D+(1+D)*x*x)*(1+x*x))
    errors=[]
    for b in [mp.mpf(j)/100 for j in range(81)]+[mp.sqrt(D)*i for i in (.1,.5,1,2,10)]:
        s=mp.sqrt(1-b*b)
        gs=[]
        for a in (1,2):
            lo,hi=mp.mpf(0),mp.mpf(4)
            for _ in range(230):
                x=(lo+hi)/2
                if x/mp.hypot(a,x)+df(x)<b:
                    lo=x
                else:
                    hi=x
            g=mp.hypot(a,x)+f(x)-b*x-a*s
            assert -mp.mpf('1e-66')<=f(a*b/s)-g<=36*k*k*D
            gs.append(g)
        errors.append(abs(gs[1]-gs[0])/D)
    assert max(errors)<1
    return dict(D=str(D),largest_fraction=float(max(errors)),half=float(f(mp.mpf('.5'))))
print(json.dumps([check('1e-'+str(n)) for n in (3,6,12,24,40)],indent=2))
