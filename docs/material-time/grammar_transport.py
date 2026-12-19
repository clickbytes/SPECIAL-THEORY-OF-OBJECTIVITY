"""Conditional free scalar-wave and resistor diagnostics of supplied graph grammar."""
import argparse
import hashlib
import json
from pathlib import Path
import platform
import time

import numpy as np
import scipy
from scipy.sparse import coo_matrix,diags,eye
from scipy.sparse.csgraph import shortest_path,connected_components
from scipy.sparse.linalg import eigsh,splu,spsolve,LinearOperator,ArpackNoConvergence

from relational_growth_grammar import GADGETS, sync, step

HERE=Path(__file__).parent
BASE=20261219
SIGMA=-1e-8


def rng(*parts):
    return np.random.default_rng(np.random.SeedSequence([BASE,*parts]))


def adjacency(edges,n):
    u,v=np.asarray(edges,dtype=int).T
    A=coo_matrix((np.ones(2*len(edges)),(np.r_[u,v],np.r_[v,u])),shape=(n,n)).tocsr()
    degree=np.array(A.sum(axis=1)).ravel()
    assert np.max(A.data)==1 and min(degree)>0 and connected_components(A,directed=False)[0]==1
    return A,degree


def low_modes(L,zero,label):
    n=L.shape[0]
    try:
        solver=splu((L-SIGMA*eye(n,format='csr')).tocsc())
    except (RuntimeError,ValueError) as e:
        return dict(passed=False,error=f'shift-invert factorization: {e}')
    inv=LinearOperator(L.shape,matvec=solver.solve,dtype=float)
    results=[];bases=[]
    for start in range(2):
        try:
            vals,V=eigsh(L,k=12,ncv=32,sigma=SIGMA,which='LM',OPinv=inv,tol=1e-10,
                         maxiter=5000,v0=rng(*label,880,start).normal(size=n))
        except (ArpackNoConvergence,RuntimeError,ValueError) as e:
            return dict(passed=False,error=f'start {start}: {type(e).__name__}',previous_starts=results)
        idx=np.argsort(vals);vals=vals[idx];V=V[:,idx]
        residuals=np.linalg.norm(L@V-V*vals,axis=0)
        alignment=float(np.dot(V[:,0],zero)**2)
        gap=float(vals[1]);group_tol=max(1e-12,1e-5*gap,10*float(max(residuals)))
        rank=int(np.count_nonzero(np.abs(vals[1:]-gap)<=group_tol))
        base=V[:,1:rank+1]
        gates=dict(zero=abs(vals[0])<=1e-9,alignment=alignment>=1-1e-6,
                   residual=max(residuals)<=1e-8,positive_resolved=gap>100*max(float(max(residuals[:2])),1e-15),
                   multiplet_boundary=rank>=1 and rank+1<len(vals) and vals[rank+1]-gap>group_tol)
        result=dict(eigenvalues=vals.tolist(),residuals=residuals.tolist(),zero_alignment_squared=alignment,
                    gap=gap,multiplet_rank=rank,group_tolerance=group_tol,gates=gates)
        results.append(result);bases.append(base)
    l1,l2=results[0]['gap'],results[1]['gap'];r1,r2=results[0]['multiplet_rank'],results[1]['multiplet_rank']
    rank_equal=r1==r2
    overlap=float(np.linalg.norm(bases[0].T@bases[1],'fro')**2/r1) if r1 and rank_equal else 0.
    comparison=dict(gap_agreement=abs(l1-l2)<=max(1e-12,1e-4*l1),rank_agreement=rank_equal,
                    projector_overlap_fraction=overlap,overlap_pass=overlap>=1-1e-5)
    passed=all(all(row['gates'].values()) for row in results) and all(comparison[x] for x in ['gap_agreement','rank_agreement','overlap_pass'])
    return dict(passed=bool(passed),starts=results,comparison=comparison,
                gap=float((l1+l2)/2) if passed else None,multiplet_rank=r1 if passed else None)


def measure(edges,n,label,g,path=False):
    A,degree=adjacency(edges,n)
    norm=diags(1/np.sqrt(degree));L=(eye(n)-norm@A@norm).tocsr()
    zero=np.sqrt(degree/degree.sum());zero_res=float(np.linalg.norm(L@zero));assert zero_res<=1e-10
    sampler=rng(*label,881)
    source=sampler.choice(n,size=32,replace=False)
    distances=shortest_path(A,directed=False,unweighted=True,indices=np.r_[0,1,source]);assert np.isfinite(distances).all()
    means=distances[2:].sum(axis=1)/(n-1)
    combo=(diags(degree)-A).tocsc();keep=np.r_[0,np.arange(2,n)];red=combo[keep][:,keep].tocsc()
    rhs=np.zeros(n-1);rhs[0]=1
    potential=spsolve(red,rhs);residual=float(np.max(abs(red@potential-rhs)))
    resistance=float(potential[0]);assert residual<=1e-7 and resistance>0
    low=low_modes(L,zero,label)
    result=dict(n=n,edges=len(edges),generation=g,degree_hist=np.bincount(degree.astype(int)).tolist(),zero_residual=zero_res,
                terminal_distance=float(distances[0,1]),diameter_lower_bound=float(distances.max()),
                mean_distance=float(means.mean()),source_se=float(means.std(ddof=1)/np.sqrt(32)),
                mean_sources=means.tolist(),source_vertices=source.tolist(),resistance=resistance,resistance_residual=residual,
                commute_time=2*len(edges)*resistance,low_modes=low)
    if path:
        # Stable form of 1−cos(theta).
        values=2*np.sin(np.pi*np.arange(1,3)/(2*(n-1)))**2
        errors=[]
        if 'starts' in low:
            for row in low['starts']:
                observed=np.array(row['eigenvalues'][1:3]);errors.append((observed-values).tolist())
        pass_path=low['passed'] and low['multiplet_rank']==1 and all(np.all(abs(np.asarray(err))<=np.maximum(1e-12,1e-4*values)) for err in errors)
        result['path_reference']=dict(exact_eigenvalues=values.tolist(),errors=errors,passed=bool(pass_path),
                                      exact_mean_distance=(n+1)/3,exact_resistance=n-1,
                                      resistance_relative_error=resistance/(n-1)-1)
        if not pass_path:low['passed']=False;low['gap']=None
    return serial(result)


def serial(obj):
    if isinstance(obj,dict):return {k:serial(v) for k,v in obj.items()}
    if isinstance(obj,list):return [serial(x) for x in obj]
    if isinstance(obj,np.generic):return obj.item()
    return obj


def fit_slope(x,y):
    centered=x-x.mean();slope=np.dot(centered,y-y.mean())/np.dot(centered,centered)
    residual=y-y.mean()-slope*centered
    se=np.sqrt(np.dot(residual,residual)/(len(x)-2)/np.dot(centered,centered))
    return float(slope),float(se)


def fit_rows(rows,label,path):
    tail=sorted(rows,key=lambda a:a['generation'])[-3:]
    if [r['generation'] for r in tail]!=[4,5,6] or any(not r['low_modes']['passed'] for r in tail):
        return dict(available=False,reason='missing or unresolved low-spectrum row at g=4,5,6')
    x=np.log([r['mean_distance'] for r in tail]);y=np.log(np.sqrt([r['low_modes']['gap'] for r in tail]))
    slope,se=fit_slope(x,y)
    result=dict(available=True,z=-slope,z_fit_se=se,resistance_exponent=fit_slope(x,np.log([r['resistance'] for r in tail]))[0],
                commute_exponent=fit_slope(x,np.log([r['commute_time'] for r in tail]))[0])
    sampler=rng(*label,882);bootx=[]
    for r in tail:
        means=np.array(r['mean_sources']);bootx.append(np.log(sampler.choice(means,size=(1000,32),replace=True).mean(axis=1)))
    X=np.stack(bootx,axis=1);centered=X-X.mean(axis=1,keepdims=True)
    draws=-(centered@(y-y.mean()))/np.sum(centered**2,axis=1)
    result.update(source_bootstrap_se=float(draws.std(ddof=1)),source_bootstrap_interval=np.quantile(draws,[.025,.975]).tolist())
    if path:
        result['path_z_gate']=abs(result['z']-1)<=.1
        result['path_z_exact_mean_distances']=-fit_slope(np.log([r['path_reference']['exact_mean_distance'] for r in tail]),y)[0]
    return result


def run(budget):
    deadline=time.monotonic()+budget;grows=[]
    grows.append(dict(model=0,schedule=0,rep=0,previous_g=0,name='P',rows=[]))
    for model,name in [(1,'D'),(2,'T')]:
        for schedule,rep in [(0,0),*((1,r) for r in (21,22,23))]:
            grows.append(dict(model=model,schedule=schedule,rep=rep,name=name,edges=[(0,1)],n=2,
                              previous_g=0,rng=rng(model,rep),rows=[]))
    stopped=None
    for g in [3,4,5,6]:
        for grow in grows:
            if time.monotonic()>deadline:
                stopped=dict(g=g,model=grow['name'],rep=grow['rep']);break
            m,s,r=grow['model'],grow['schedule'],grow['rep'];path=m==0
            n=2+4*(6**g-1)//5
            if path:
                vertices=[0,*range(2,n),1];edges=list(zip(vertices[:-1],vertices[1:]))
            else:
                gadget=GADGETS[grow['name']][0]
                if s==0:
                    while grow['previous_g']<g:
                        grow['edges'],grow['n']=sync(grow['edges'],grow['n'],gadget);grow['previous_g']+=1
                else:
                    while len(grow['edges'])<6**g:
                        grow['n']=step(grow['edges'],grow['n'],gadget,grow['rng'])
                assert grow['n']==n;edges=grow['edges']
            row=measure(edges,n,(m,s,r,g),g,path=path)
            grow['rows'].append(row)
        if stopped:break
    trajectories=[]
    for grow in grows:
        m,s,r=grow['model'],grow['schedule'],grow['rep']
        fit=fit_rows(grow['rows'],(m,s,r),m==0)
        trajectories.append(dict(model=grow['name'],schedule='sync' if s==0 else 'async',replicate=r,rows=grow['rows'],fit=fit))
    summaries={}
    for model in ['D','T']:
        selected=[t for t in trajectories if t['model']==model and t['schedule']=='async']
        z=[t['fit']['z'] for t in selected if t['fit']['available']]
        summaries[model]=dict(n_available=len(z),mean_z=float(np.mean(z)) if z else None,
                              se_z=float(np.std(z,ddof=1)/np.sqrt(len(z))) if len(z)>1 else None)
    return serial(dict(schema=1,protocol_sha256=hashlib.sha256((HERE/'grammar-transport-protocol.md').read_bytes()).hexdigest(),
                       versions=dict(python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__),
                       trajectories=trajectories,async_summaries=summaries,stopped=stopped))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--budget',type=float,default=225)
    args=parser.parse_args()
    print(json.dumps(run(args.budget),sort_keys=True,separators=(',',':'),allow_nan=False))
