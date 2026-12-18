"""Quantum-critical Ising controls: direct spin ED and exact fermion dispersion."""
from __future__ import annotations
import json
import math
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh


def dispersion2(h, q):
    """E² in units of (2J)², dimensionless q=ka."""
    return (1-h)**2 + 4*h*math.sin(q/2)**2


def spectrum():
    out = []
    for h in [.5,.8,.9,.99,.999,1.001,1.01,1.1,1.2,2]:
        rows=[]
        for q in [.01,.1,.5,1.]:
            e2=dispersion2(h,q)
            kg=(1-h)**2+h*q*q
            rows.append(dict(q=q,e2=e2,kg=kg,relative_error=e2/kg-1,
                             duality_residual=e2-h*h*dispersion2(1/h,q)))
        out.append(dict(h=h,gap_over_2J=abs(1-h),speed_over_2Ja=math.sqrt(h),
                        xi_over_a=1/abs(math.log(h)),
                        gap_xi_over_hbar_c=abs(1-h)/(math.sqrt(h)*abs(math.log(h))),rows=rows))
    return out


def spin_gap(n, h):
    # Direct spin basis; no Jordan-Wigner transform or spectral input.
    size = 1 << n
    states = np.arange(size,dtype=np.int64)
    diag = np.zeros(size)
    for j in range(n-1):
        diag -= 1 - 2*(((states >> j) ^ (states >> (j+1))) & 1)
    rr=[states]; cc=[states]; vv=[diag]
    for j in range(n):
        rr.append(states)
        cc.append(states ^ (1 << j))
        vv.append(np.full(size,-h))
    m=coo_matrix((np.concatenate(vv),(np.concatenate(rr),np.concatenate(cc))),shape=(size,size)).tocsr()
    # Deterministic nonsymmetric start to sample both parity sectors.
    rng=np.random.default_rng(20261218+n)
    vals=np.sort(eigsh(m,k=2,which="SA",tol=1e-12,v0=rng.normal(size=size),return_eigenvectors=False))
    return float(vals[1]-vals[0])


def fermion_gap(n,h):
    m=h*np.eye(n)+np.diag(np.ones(n-1),k=1)
    return 2*float(np.linalg.svd(m,compute_uv=False)[-1])


def finite_size():
    rows=[]
    for n in [4,6,8,10,12]:
        for h in [.8,1,1.2]:
            ed=spin_gap(n,h)
            jw=fermion_gap(n,h)
            rows.append(dict(n=n,h=h,spin_gap=ed,fermion_gap=jw,abs_diff=abs(ed-jw),
                             bulk_gap=2*abs(1-h),critical_exact=None if h!=1 else 4*math.sin(math.pi/(4*n+2))))
    crit=[dict(n=n,n_gap=4*n*math.sin(math.pi/(4*n+2))) for n in [8,16,32,64,128,256,512]]
    return dict(rows=rows,critical_scaling=crit,max_abs_diff=max(r["abs_diff"] for r in rows))


def continuum():
    rows=[]
    for mu in [0,.2,1.]:
        for p in [.2,1.,2.]:
            for a in [.2,.1,.05,.025,.0125]:
                h=math.exp(mu*a)
                e2=dispersion2(h,a*p)/(a*a)
                ideal=mu*mu+p*p
                rows.append(dict(mu=mu,p=p,a=a,E2=e2,ideal_E2=ideal,relative_error=e2/ideal-1,
                                 gap=abs(1-h)/a,c_eff=math.sqrt(h)))
    return rows


def run():
    return dict(schema=1,spectrum=spectrum(),finite_size=finite_size(),continuum=continuum())


if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,indent=2,allow_nan=False))
