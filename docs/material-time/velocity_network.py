"""One-loop literature replication and restricted velocity-network Laplacian."""
from __future__ import annotations
import json
import math
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm


def beta(cf, cb, g):
    p=math.pi**2
    bc_f=g*g*(cf-cb)/(6*p*cb*(cf+cb)**2)
    bc_b=g*g*(cb*cb-cf*cf)/(8*p*cb*cf**3)
    bg=g**3*(3*cb*cf**2+2*cb**2*cf+cb**3+4*cf**3)/(8*p*cb*cf**3*(cf+cb)**2)
    return np.array([bc_f,bc_b,bg])


def flow(cb0,g0,rtol=1e-10,atol=1e-12,fixed_g=False):
    decades=np.array([0,3,6,12,19,30])
    s=decades*np.log(10)
    def rhs(t,y):
        v=-beta(*y)
        if fixed_g:
            v[2]=0
        return v
    sol=solve_ivp(rhs,(0,s[-1]),[1,cb0,g0],method="DOP853",t_eval=s,rtol=rtol,atol=atol)
    assert sol.success
    return sol.y.T


def full_flows():
    rows=[]
    for cb0 in [.9,1,1.1,1.5]:
        for g0 in [.1,.3,1.]:
            ans=flow(cb0,g0)
            tight=flow(cb0,g0,rtol=2e-13,atol=2e-15)
            fixed=flow(cb0,g0,fixed_g=True)
            data=[]
            for d, (cf,cb,g), (cff,cbf,gf) in zip([0,3,6,12,19,30],ans,fixed):
                data.append(dict(decades=d,cf=cf,cb=cb,g=g,
                                 mismatch=abs(cb/cf-1),fixed_g_mismatch=abs(cbf/cff-1)))
            rows.append(dict(cb0=cb0,g0=g0,max_tolerance_difference=np.max(abs(ans-tight)),steps=data))
    return rows


def jacobian(G):
    S=np.asarray(G)**2
    nf,nb=S.shape
    return np.block([[np.diag(S.sum(axis=1)),-S],[-6*S.T,6*np.diag(S.sum(axis=0))]])/(24*math.pi**2)


def network(label,G,w=None):
    J=jacobian(G)
    weights=np.array([6,6,6,1,1,1],dtype=float)
    root=np.sqrt(weights)
    sym=root[:,None]*J/root[None,:]
    vals,vecs=np.linalg.eigh(sym)
    x0=np.array([-.04,.06,.02,.04,-.02,-.03])
    x=expm(-19*math.log(10)*J)@x0
    null=vecs[:,abs(vals)<1e-12]
    asympt=(null @ (null.T @ (root*x0)))/root
    # Cut: F3/B3 (total W=7) versus F1,F2,B1,B2 (W=14).
    # WJ edge weight: 6 G_ia²/(24 pi²). Nonzero only F2--B3 for bridge.
    bound=None if w is None else 6*(.3*w)**2/(24*math.pi**2)*(1/7+1/14)
    return dict(model=label,w=w,eigenvalues=vals.tolist(),nullity=int(sum(abs(vals)<1e-12)),
                weakest_positive=float(min(vals[vals>1e-12])) if any(vals>1e-12) else None,
                cut_bound=bound,weighted_mean0=float(weights@x0/sum(weights)),weighted_mean=float(weights@x/sum(weights)),
                spread0=float(np.ptp(x0)),spread19=float(np.ptp(x)),
                asymptotic=asympt.tolist(),x19=x.tolist(),
                symmetry_residual=float(np.max(abs(sym-sym.T))),row_sum_residual=float(np.max(abs(J.sum(axis=1)))))


def run():
    ns=[network("complete",.3*np.ones((3,3))),network("diagonal",.3*np.eye(3))]
    for w in [0,.01,.1,.3,1]:
        ns.append(network("bridge",.3*np.array([[1,1,0],[0,1,w],[0,0,1]]),w))
    return dict(schema=1,flows=full_flows(),networks=ns)


if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,indent=2,allow_nan=False))
