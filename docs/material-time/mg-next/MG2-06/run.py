"""MG2-06 conditional mathematical controls for coupled classical fields."""
import hashlib
import json
from pathlib import Path
import time

import numpy as np
from scipy.optimize import brentq

HERE = Path(__file__).parent
GADGETS = [
    [(0,2),(2,3),(3,5),(2,4),(4,5),(5,1)],
    [(0,2),(2,1),(2,3),(3,4),(4,5),(5,3)],
]
PATHS = [(0,2,3,5),(0,2,3,4)]
COUPLINGS = np.array([1.,4.])

def canonical(a,b):
    return min(a,b),max(a,b)

def degrees(edges,n):
    return np.bincount(np.asarray(edges).ravel(),minlength=n)

def potential_edges(q, edges, lam):
    i,j = np.asarray(edges).T
    diff = q[i]-q[j]
    return (diff**2 @ COUPLINGS)/2 + lam*np.prod(diff**2,axis=1)/4

def energy(q,p,edges,lam):
    d=degrees(edges,len(q))
    return float(np.sum(p**2/d[:,None])/2 + potential_edges(q,edges,lam).sum())

def force(q,edges,lam):
    i,j = np.asarray(edges).T
    diff=q[i]-q[j]
    edge_force=-(diff*COUPLINGS+lam*diff*diff[:,::-1]**2/2)
    result=np.zeros_like(q)
    np.add.at(result,i,edge_force)
    np.add.at(result,j,-edge_force)
    return result

def verlet(q,p,edges,lam,dt):
    d=degrees(edges,len(q))[:,None]
    p_half=p+dt*force(q,edges,lam)/2
    new_q=q+dt*p_half/d
    new_p=p_half+dt*force(new_q,edges,lam)/2
    return new_q,new_p

def total_energy(q,p,stores,lam):
    return energy(q,p,list(stores),lam)+sum(stores.values())

def switch(q, stores, path, lam):
    a,b,c,d=path
    old=[canonical(a,b),canonical(c,d)]
    new=[canonical(a,c),canonical(b,d)]
    central=canonical(b,c)
    if len(set(path))!=4 or any(e not in stores for e in old+[central]) or any(e in stores for e in new):
        return stores.copy(), False, None
    delta=float(potential_edges(q,new,lam).sum()-potential_edges(q,old,lam).sum())
    if stores[central]<delta:
        return stores.copy(),False,delta
    updated=stores.copy()
    updated[central]-=delta
    for old_edge,new_edge in zip(old,new):
        updated[new_edge]=updated.pop(old_edge)
    return updated,True,delta

def connected(edges,n):
    reachable={0}
    while True:
        expanded=reachable | {v for a,b in edges for u,v in [(a,b),(b,a)] if u in reachable}
        if expanded==reachable:
            return len(reachable)==n
        reachable=expanded

def initial(model,rep,lam,density):
    edges=GADGETS[model]
    d=degrees(edges,6)
    rng=np.random.default_rng(np.random.SeedSequence([20261220,6,model,rep,1]))
    q,p=rng.normal(size=(2,6,2))
    q-=(q*d[:,None]).sum(axis=0)/d.sum()
    p-=p.mean(axis=0)
    target=6*density
    scale=brentq(lambda a:energy(a*q,a*p,edges,lam)-target,0,10,xtol=1e-14)
    return q*scale,p*scale

def control(model,rep,lam,density):
    edges=[canonical(*e) for e in GADGETS[model]]
    q,p=initial(model,rep,lam,density)
    H=energy(q,p,edges,lam)
    analytic=force(q,edges,lam)
    gradient=np.zeros_like(q)
    eps=1e-6
    for index in np.ndindex(q.shape):
        shift=np.zeros_like(q)
        shift[index]=eps
        gradient[index]=(energy(q+shift,p,edges,lam)-energy(q-shift,p,edges,lam))/(2*eps)
    shift=np.array([.31,-.27])
    force_error=float(np.max(np.abs(gradient+analytic)))
    shifts=dict(energy=abs(energy(q+shift,p,edges,lam)-H),
                force=float(np.max(np.abs(force(q+shift,edges,lam)-analytic))))
    momentum_error=float(np.max(np.abs(analytic.sum(axis=0))))
    path=PATHS[model]
    stores={e:.1 for e in edges}
    updated,accepted,delta=switch(q,stores,path,lam)
    standard_error=abs(total_energy(q,p,updated,lam)-total_energy(q,p,stores,lam))/total_energy(q,p,stores,lam)
    standard_min=min(updated.values())
    a,b,c,d=path
    inverse=(a,c,b,d)
    ample=stores.copy()
    ample[canonical(b,c)]=max(.1,.1+delta)
    forward,ok,delta=switch(q,ample,path,lam)
    reverse,back,_=switch(q,forward,inverse,lam)
    reversible_error=max(abs(reverse[e]-ample[e]) for e in ample) if set(reverse)==set(ample) else float('inf')
    jump_error=abs(total_energy(q,p,forward,lam)-total_energy(q,p,ample,lam))/total_energy(q,p,ample,lam)
    rejection_base=ample if delta>0 else forward
    rejection_path=path if delta>0 else inverse
    rejection_base=rejection_base.copy()
    rejection_base[canonical(b,c)]=0.
    rejected,reject_accept,reject_delta=switch(q,rejection_base,rejection_path,lam)
    degree_ok=np.array_equal(degrees(list(forward),6),degrees(edges,6))
    connectivity_ok=connected(list(forward),6)
    assert force_error<1e-7 and max(shifts.values())<1e-12 and momentum_error<1e-12
    assert ok and back and degree_ok and connectivity_ok and jump_error<=1e-10 and reversible_error<1e-12
    assert standard_error<=1e-10 and standard_min>=0 and min(forward.values())>=0
    assert reject_delta>0 and not reject_accept and rejected==rejection_base
    trajectory=[]
    for dt in [.02,.01,.005]:
        qt,pt=q.copy(),p.copy()
        max_drift=0.
        for _ in range(round(1/dt)):
            qt,pt=verlet(qt,pt,edges,lam,dt)
            max_drift=max(max_drift,abs(energy(qt,pt,edges,lam)-H)/H)
        trajectory.append(dict(dt=dt,relative_energy_error=max_drift,passes=max_drift<=1e-4,
                               momentum_drift=float(np.max(np.abs(pt.sum(axis=0)-p.sum(axis=0))))))
    return dict(model=model,replicate=rep,lambda_=lam,density=density,initial_energy=H,force_error=force_error,
                shift_errors=shifts,force_total_error=momentum_error,standard_accepted=accepted,delta=delta,
                standard_jump_error=standard_error,minimum_store=standard_min,ample_jump_error=jump_error,
                reverse_error=reversible_error,degree_preserved=bool(degree_ok),connected=connectivity_ok,
                forced_rejection_delta=reject_delta,forced_rejection_pass=True,trajectory=trajectory)

def linear_control(edges):
    A=np.zeros((6,6))
    for a,b in edges:
        A[a,b]=A[b,a]=1.
    d=A.sum(axis=1)
    normalized=np.eye(6)-A/np.sqrt(d[:,None]*d[None,:])
    w1=np.linalg.eigvalsh(normalized)
    w2=np.linalg.eigvalsh(4*normalized)
    positive=w1>1e-12
    ratios=np.sqrt(w2[positive]/w1[positive])
    error=float(np.max(np.abs(ratios-2)))
    assert error<1e-12
    return dict(eigenvalues_s=w1.tolist(),eigenvalues_t=w2.tolist(),ratio_error=error)

def main():
    start=time.monotonic()
    checks=[control(model,rep,lam,density) for model in range(2) for rep in range(4)
            for lam in [0,1] for density in [.01,.1]]
    data=dict(model_id="MG2-CONTINUOUS-RESERVOIR",status="CONDITIONAL",assumptions="six-vertex exact controls only",
              model_ids=["D","T"],seed_prefix=[20261220,6],linear=[linear_control(g) for g in GADGETS],
              command="OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python run.py",
              checks=checks,wall_seconds=time.monotonic()-start,
              hashes={name:hashlib.sha256((HERE/name).read_bytes()).hexdigest() for name in ["PROTOCOL.md","EXECUTION.md","run.py"]},
              pending=["174,1038,6222-node field trajectories","Poisson topology schedules","geometry and criticality prerequisites"])
    (HERE/"results.json").write_text(json.dumps(data,indent=2)+"\n")

if __name__=="__main__":
    main()
