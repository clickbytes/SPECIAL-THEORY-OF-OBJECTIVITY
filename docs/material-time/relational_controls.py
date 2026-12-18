"""Frozen addendum: dimension, Lorentz and quantum controls."""
import json
import math
import numpy as np

def f(d):
    return math.gamma(d+1)*math.gamma(d/2)/(2*math.gamma(1.5*d))

def invert(r):
    lo,hi=1.,20.
    for _ in range(60):
        mid=(lo+hi)/2
        if f(mid)>r:lo=mid
        else:hi=mid
    return (lo+hi)/2

def points(rng,n,d):
    t=.5*rng.random(n)**(1/d)
    t=np.where(rng.random(n)<.5,t,1-t)
    k=d-1
    direction=rng.normal(size=(n,k))
    direction/=np.linalg.norm(direction,axis=1)[:,None]
    radius=np.minimum(t,1-t)*rng.random(n)**(1/k)
    return t,direction*radius[:,None]

def run():
    rng=np.random.default_rng(20261219)
    dims=[]; n=500000
    for d in range(2,6):
        t,x=points(rng,n,d); u,y=points(rng,n,d)
        yes=(t-u)**2>np.sum((x-y)**2,axis=1)
        r=float(np.mean(yes)); err=math.sqrt(r*(1-r)/n)
        dims.append(dict(d=d,n=n,r=r,se=err,expected=f(d),inferred=invert(r),nearest=min(range(2,6),key=lambda j:abs(r-f(j)))))
    p=rng.random((250,2))
    def order(q):
        return np.all(q[:,None,:]<q[None,:,:],axis=2)
    ref=order(p)
    boosts=[]
    for eta in [-2,-1,0,1,2]:
        a,b=math.exp(-eta),math.exp(eta)
        q=p*np.array([a,b])
        n1=sum(.1*(i+.5)<a for i in range(math.ceil(a/.1)+1))
        n2=sum(.1*(i+.5)<b for i in range(math.ceil(b/.1)+1))
        boosts.append(dict(eta=eta,order_differences=int(np.count_nonzero(ref!=order(q))),lattice_count=n1*n2,area=a*b))
    assert all(x['order_differences']==0 for x in boosts)
    quantum=[]
    for prob in [0,.25,.5,1]:
        for t in [0,math.pi,2*math.pi,4*math.pi]:
            fid=1-4*prob*(1-prob)*math.sin(t/2)**2
            quantum.append(dict(p=prob,tau=t,fidelity=fid,trace_distance=math.sqrt(max(0,1-fid)),path_length=t*math.sqrt(prob*(1-prob))))
    ket=np.array([1,0,0,1])/math.sqrt(2)
    pure=np.outer(ket,ket); mixed=np.diag([.5,0,0,.5])
    trace_dist=float(np.sum(np.abs(np.linalg.eigvalsh(pure-mixed)))/2)
    assert np.allclose(np.diag(pure),np.diag(mixed))
    return dict(seed=20261219,dimensions=dims,two_chains=[dict(n=n,r=(n-2)/(2*(n-1))) for n in (100,1000,10000)],boosts=boosts,quantum=quantum,clock_correlation=dict(same_diagonal=True,trace_distance=trace_dist,pure_coherence=float(pure[0,3]),mixed_coherence=float(mixed[0,3])))

if __name__=='__main__':
    print(json.dumps(run(),indent=2,allow_nan=False))
