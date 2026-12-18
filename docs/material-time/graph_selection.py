"""Equal-valency spectral laws and large-N graph-selection control."""
from __future__ import annotations
import json
import math
import numpy as np
from scipy.special import roots_legendre
from scipy.optimize import brentq


def ring_symbol(n,r):
    q=2*math.pi*np.arange(n)/n
    return sum(2*(1-np.cos(j*q)) for j in range(1,r+1))


def lattice(d,n,r):
    v=ring_symbol(n,r)
    x=v
    for _ in range(d-1):
        x=x[...,None]+v
    return x.ravel(),None,0.


def tree(n):
    x,w=roots_legendre(n)
    x=x*(2*math.sqrt(7))
    w=w*(2*math.sqrt(7))*8*np.sqrt(28-x*x)/(2*math.pi*(64-x*x))
    err=abs(float(np.sum(w))-1)
    return 8-x,w/w.sum(),err


def blocks(n):
    A=np.ones((9,9),dtype=complex)-np.eye(9,dtype=complex)
    A[0,1]=A[1,0]=0
    q=2*math.pi*np.arange(n)/n
    mats=np.broadcast_to(A,(n,9,9)).copy()
    mats[:,1,0]=np.exp(1j*q)
    mats[:,0,1]=np.exp(-1j*q)
    eig=np.linalg.eigvalsh(8*np.eye(9)-mats).ravel()
    return np.maximum(eig,0),None,0.


def cliques():
    return np.array([0.,9.]),np.array([1/9,8/9]),0.


def models(refine=False):
    yield "ring_range4",lattice(1,8192 if refine else 4096,4)
    yield "torus2_range2",lattice(2,512 if refine else 256,2)
    yield "torus4_nearest",lattice(4,48 if refine else 32,1)
    yield "regular_tree8",tree(512 if refine else 256)
    yield "connected_K9_chain",blocks(4096 if refine else 2048)
    yield "disconnected_K9",cliques()


def analyze(name, data):
    l,w,norm_err=data
    def avg(a):
        return float(np.mean(a)) if w is None else float(w@a)
    heat=[]
    for t in [.1,.3,1,3,10,30]:
        v=np.exp(-t*l)
        k=avg(v)
        heat.append(dict(t=t,heat=k,spectral_dimension=2*t*avg(l*v)/k))
    rows=[]
    for b in [.05,.1,.14]:
        def eq(m):
            return avg(1/(l+m*m))-b
        m=brentq(eq,1e-8,20.,xtol=1e-13)
        f=.5*(avg(np.log(l+m*m))-b*m*m)
        rows.append(dict(beta=b,m=m,saddle_f=f,gap_residual=eq(m)))
    return dict(model=name,mean_lambda=avg(l),normalization_error=norm_err,
                min_lambda=float(l.min()),heat=heat,rows=rows)


def run():
    base=[analyze(n,d) for n,d in models()]
    refined=[analyze(n,d) for n,d in models(True)]
    comparison=[]
    for a,b in zip(base,refined):
        comparison.append(dict(model=a["model"],max_mass_difference=max(abs(x["m"]-y["m"]) for x,y in zip(a["rows"],b["rows"])),
                               max_free_energy_difference=max(abs(x["saddle_f"]-y["saddle_f"]) for x,y in zip(a["rows"],b["rows"]))))
    ranks=[]
    for j,b in enumerate([.05,.1,.14]):
        ranks.append(dict(beta=b,ascending_f=[r["model"] for r in sorted(refined,key=lambda r:r["rows"][j]["saddle_f"])]))
    return dict(schema=1,base=base,refined=refined,comparison=comparison,ranks=ranks)


if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,indent=2,allow_nan=False))
