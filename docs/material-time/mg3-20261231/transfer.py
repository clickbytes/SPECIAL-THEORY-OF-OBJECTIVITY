"""Paired log contrasts. Outputs are synthetic conditional checks."""
import numpy as np
from scipy.special import ndtr, ndtri
import json

designs=[('-+-++-++----+++-','--++--+--++--+++'),
         ('--++++-+-+----+-+-++++--','-++--++++------++++--++-')]
# name, signal, common, science bias, reference bias, cubic, cold lag
cases=[('null',0,0,0,0,0,0),('physical',1,0,0,0,0,0),('common',0,1,0,0,0,0),
       ('upstream',0,0,1,1,0,0),('alias',0,0,1,0,0,0),
       ('transfer+',0,0,1,1.5,0,0),('transfer-',0,0,1,.5,0,0),
       ('outside',0,0,1,2,0,0),('cubic',0,0,0,0,1,0),
       ('lag',0,0,0,0,0,1),('cancel',1,0,0,1,0,0)]
Z=ndtri(.975)
reps=50000
def signs(word):
    return np.array([1. if i=='+' else -1. for i in word])

def calculate(d,index,rho):
    s,w=map(signs,designs[d])
    n=len(s)
    t=np.arange(n)
    x=2*t/(n-1)-1
    weights=s*2/n
    rng=np.random.default_rng([2026123106,n,index])
    R=rho**abs(t[:,None]-t[None,:])
    assert np.allclose(R.diagonal(),1)
    sd=float(np.sqrt(weights@R@weights))
    # Generate by recursion, independent of the Toeplitz variance sum.
    e=rng.standard_normal((2,reps,n))
    for j in range(1,n):
        e[:,:,j]=rho*e[:,:,j-1]+np.sqrt(1-rho*rho)*e[:,:,j]
    es,er=e[0]@weights,(.5*e[0]+np.sqrt(.75)*e[1])@weights
    noise=[es,es-er]
    means=[]
    for _,signal,common,b1,b2,cubic,lag in cases:
        high=(s+1)/2
        a=signal*high+common*high+b1*high+1+2*x+3*x*x+w*(4-x+x*x)+w*s
        b=common*high
        ref=b2*high-2*x+w*x*x+2*s*w
        sci=a-b+cubic*x**3+lag*np.r_[0,s[:-1]]
        means.append([weights@sci,weights@(sci-ref)])
    assert np.allclose(means[1],means[4]) and np.allclose(means[0],means[2])
    ratios=[float(np.std(v,ddof=1)/sd) for v in noise]
    rows=[]
    for i,(name,signal,_,b1,b2,cubic,lag) in enumerate(cases):
        leak=cubic*(16/225 if n==16 else 0)-lag*2/n
        for j,est in enumerate(['alone','paired']):
            mu=signal+b1-j*b2+leak
            assert abs(means[i][j]-mu)<3e-14
            vals=noise[j]+means[i][j]
            for method,width in [('known',Z*sd),('white',Z*2/np.sqrt(n)),('bounded',Z*sd+.5)]:
                if method=='bounded' and j==0:
                    continue
                def inside(center):
                    return float(ndtr((center+width-mu)/sd)-ndtr((center-width-mu)/sd))
                rows.append([name,est,method,mu,float(np.mean(abs(vals)>width)),
                             1-inside(0),float(np.mean(abs(vals-signal)<=width)),inside(signal)])
    error=max(abs(row[i]-row[i+1]) for row in rows for i in [4,6])
    return dict(n=n,rho=rho,sd=sd,relative_sd=ratios,max_error=error,rows=rows)
res=[calculate(d,i,r) for d in range(2) for i,r in enumerate([-.6,0.,.8])]
print(json.dumps(dict(columns='case estimator method mean reject_mc reject_exact cover_mc cover_exact',
                      repetitions=reps,results=res),separators=(',',':')))
assert all(z['max_error']<.012 and all(abs(v-1)<.02 for v in z['relative_sd']) for z in res)
