"""Periodic 4D random conductance cell problems, no physical time coordinate."""
from __future__ import annotations
import json
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import cg


def gradient(L,d=4):
    V=L**d
    cells=np.arange(V).reshape((L,)*d)
    tails=np.tile(np.arange(V),d)
    heads=np.concatenate([np.roll(cells,-1,axis=i).ravel() for i in range(d)])
    edges=np.arange(d*V)
    D=coo_matrix((np.concatenate([-np.ones(d*V),np.ones(d*V)]),
                 (np.tile(edges,2),np.concatenate([tails,heads]))),shape=(d*V,V)).tocsr()
    # Fix vertex 0; gradient is unchanged by potential shifts.
    return D[:,1:]


def effective(D,k):
    d,V=k.shape
    weights=k.ravel()
    WD=D.multiply(weights[:,None])
    Q=(D.T@WD).tocsr()
    P=diags(1/Q.diagonal())
    fields=[]
    residual=[]
    for j in range(d):
        base=np.repeat(np.eye(d)[j],V)
        b=-(D.T@(weights*base))
        if np.linalg.norm(b)==0:
            sol=np.zeros(V-1); info=0
        else:
            sol,info=cg(Q,b,rtol=1e-10,atol=0,M=P,maxiter=3000)
        if info!=0: raise RuntimeError(f"CG failed {info}")
        residual.append(float(np.linalg.norm(Q@sol-b)/max(np.linalg.norm(b),1e-30)))
        fields.append(base+D@sol)
    F=np.array(fields).T
    A=(F.T@(weights[:,None]*F))/V
    low=1/np.mean(1/k,axis=1)
    high=np.mean(k,axis=1)
    return dict(A=A.tolist(),anisotropy=float(np.linalg.norm(A/(np.trace(A)/d)-np.eye(d))),
                axis_ratio=float(A[0,0]/np.mean(np.diag(A)[1:])),
                min_eig=float(np.linalg.eigvalsh(A)[0]),
                lower_bound_min_eig=float(np.linalg.eigvalsh(A-np.diag(low))[0]),
                upper_bound_min_eig=float(np.linalg.eigvalsh(np.diag(high)-A)[0]),
                max_relative_residual=max(residual))


def summarize(rows):
    a=np.array([r["A"] for r in rows])
    z=np.array([r["anisotropy"] for r in rows])
    v=np.array([r["axis_ratio"] for r in rows])
    A=a.mean(axis=0)
    return dict(mean_A=A.tolist(),se_A=(a.std(axis=0,ddof=1)/np.sqrt(len(a))).tolist(),
                mean_tensor_anisotropy=float(np.linalg.norm(A/(np.trace(A)/4)-np.eye(4))),
                mean_individual_anisotropy=float(z.mean()),se_individual_anisotropy=float(z.std(ddof=1)/np.sqrt(len(z))),
                mean_axis_ratio=float(v.mean()),se_axis_ratio=float(v.std(ddof=1)/np.sqrt(len(v))))


def run():
    rng=np.random.default_rng(20261218)
    uniform=np.ones((4,4**4))
    D=gradient(4)
    bias=np.array([2,1,1,1])[:,None]
    controls=[effective(D,uniform),effective(D,uniform*bias)]
    results=[]
    for L in [4,6,8,12]:
        D=gradient(L)
        iso=[]; biased=[]
        for _ in range(12):
            k=np.exp(.5*rng.normal(size=(4,L**4))-.125)
            iso.append(effective(D,k));biased.append(effective(D,k*bias))
        results.append(dict(L=L,iso=iso,biased=biased,iso_summary=summarize(iso),biased_summary=summarize(biased)))
    return dict(schema=1,uniform=controls,results=results)


if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,indent=2,allow_nan=False))
