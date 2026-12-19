"""Held-out normalized Laplacian spectral persistence with deflated SLQ."""
import argparse
import json
import sys
import time

import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.sparse import coo_matrix, diags, eye
from scipy.sparse.csgraph import shortest_path, connected_components

from relational_growth_grammar import GADGETS, sync, step


T = 2.**(np.arange(-8,201)/8)
LOGT = np.log(T)
ORDERS = (128,256)
PROBES = 32


def plateau(mask, ds):
    inds=np.flatnonzero(mask)
    if len(inds)==0:
        return dict(octaves=0.,median=None,start=None,end=None,points=0)
    runs=np.split(inds,np.where(np.diff(inds)>1)[0]+1)
    best=max(runs,key=len)
    return dict(octaves=float((best[-1]-best[0])/8),median=float(np.median(ds[best])),
                start=float(T[best[0]]),end=float(T[best[-1]]),points=len(best))


def observables(P,K):
    ds=2*T*K/np.maximum(P,1e-300)
    slope=np.gradient(np.log(np.maximum(ds,1e-300)),LOGT,axis=-1)
    return ds,slope


def estimate(P,K):
    n=len(P);a=P.mean(axis=0);b=K.mean(axis=0)
    ds,slope=observables(a,b)
    la=(P.sum(axis=0)-P)/(n-1);lb=(K.sum(axis=0)-K)/(n-1)
    ld,ls=observables(la,lb)
    def jack(z):return np.sqrt((n-1)/n*np.sum((z-z.mean(axis=0))**2,axis=0))
    return dict(P=a,ds=ds,slope=slope,P_se=P.std(axis=0,ddof=1)/np.sqrt(n),ds_se=jack(ld),slope_se=jack(ls))


def masks(est,n,order128,first,second):
    P,ds,s=est['P'],est['ds'],est['slope']
    nominal=(P>=10/n)&(ds>=.8)&(abs(s)<=.15)
    robust=(P-2*est['P_se']>=10/n)&(ds-2*est['ds_se']>=.8)&(abs(s)+2*est['slope_se']<=.15)
    nested=(abs(P-order128['P'])<=.02*P)&(abs(ds-order128['ds'])<=.05)&(abs(s-order128['slope'])<=.05)
    def agree(key,floor):
        tol=np.maximum(3*np.hypot(first[key+'_se'],second[key+'_se']),floor)
        return abs(first[key]-second[key])<=tol
    split=agree('P',.02*P)&agree('ds',.05)&agree('slope',.05)
    return nominal,robust,nested,split


def quadrature(L,u,z,n):
    z=z-u*np.dot(u,z);w2=float(np.dot(z,z));q=z/np.sqrt(w2)
    q_old=np.zeros_like(q);last=0.;alphas=[];betas=[]
    for j in range(ORDERS[-1]):
        v=L@q-last*q_old
        alpha=float(np.dot(q,v));v-=alpha*q
        # Explicit orthogonal projection prevents exact-zero contamination.
        v-=u*np.dot(u,v)
        beta=float(np.linalg.norm(v));alphas.append(alpha)
        if beta<1e-14 or j==ORDERS[-1]-1:break
        betas.append(beta);q_old,q=q,v/beta;last=beta
    results=[];min_ritz=2.
    for order in ORDERS:
        m=min(order,len(alphas));vals,vec=eigh_tridiagonal(alphas[:m],betas[:m-1])
        min_ritz=min(min_ritz,float(vals.min()));assert vals.min()>=-1e-9
        vals=np.maximum(vals,0.);weights=(vec[0,:]**2)*w2/n
        decay=np.exp(-T[:,None]*vals)
        results.append((1/n+decay@weights,decay@(weights*vals)))
    return results,min_ritz,len(alphas)


def bridge_info(A,degree):
    n=A.shape[0];disc=np.full(n,-1,dtype=int);low=np.zeros(n,dtype=int);parent=np.full(n,-1,dtype=int)
    subtree=degree.astype(float).copy();disc[0]=low[0]=0;tick=1;bridges=[]
    stack=[(0,int(A.indptr[0]))]
    while stack:
        v,pos=stack[-1]
        if pos<A.indptr[v+1]:
            w=int(A.indices[pos]);stack[-1]=(v,pos+1)
            if w==parent[v]:continue
            if disc[w]<0:
                parent[w]=v;disc[w]=low[w]=tick;tick+=1
                stack.append((w,int(A.indptr[w])))
            else:low[v]=min(low[v],disc[w])
        else:
            stack.pop();p=parent[v]
            if p>=0:
                subtree[p]+=subtree[v]
                if low[v]>disc[p]:bridges.append(subtree[v])
                low[p]=min(low[p],low[v])
    assert tick==n
    return dict(bridges=len(bridges),min_bridge_conductance=float(min(1/min(x,degree.sum()-x) for x in bridges)) if bridges else None)


def geometry(A,degree,seed):
    n=len(degree);rng=np.random.default_rng(seed);sample=rng.choice(n,size=16,replace=False)
    d=shortest_path(A,directed=False,unweighted=True,indices=np.r_[0,1,sample]);means=d[2:].sum(axis=1)/(n-1)
    return dict(terminal_distance=float(d[0,1]),diameter_lower_bound=float(d.max()),mean_distance=float(means.mean()),
                distance_se=float(means.std(ddof=1)/4),degree_hist=np.bincount(degree.astype(int),minlength=4).tolist(),**bridge_info(A,degree))


def exact_reference(L,n):
    ev,V=np.linalg.eigh(L.toarray());assert ev[0]>=-1e-9 and abs(ev[0])<=1e-9 and ev[1]>0
    ev=np.maximum(ev,0.);val=np.exp(-T[:,None]*ev);P=val.mean(axis=1);K=(val@ev)/n
    ds,slope=observables(P,K);nom=(P>=10/n)&(ds>=.8)&(abs(slope)<=.15)
    rank=int(np.searchsorted(ev,ev[16]+1e-9,side='right')-1)
    diag=(V[:,1:rank+1]**2).sum(axis=1)/rank
    support=float(1/(n*np.dot(diag,diag)))
    return dict(P=P,ds=ds,slope=slope,nominal=nom,plateau=plateau(nom,ds),lowmode_rank=rank,
                lowmode_projector_support=support,normalized_laplacian_gap=float(ev[1]))


def serial(obj):
    if isinstance(obj,dict):return {k:serial(v) for k,v in obj.items()}
    if isinstance(obj,list):return [serial(x) for x in obj]
    if isinstance(obj,np.ndarray):return obj.tolist()
    if isinstance(obj,np.generic):return obj.item()
    return obj


def measure(edges,n,model_i,schedule,rep,g,deadline):
    uv=np.asarray(edges,dtype=int).T;u,v=uv
    A=coo_matrix((np.ones(2*len(edges)),(np.r_[u,v],np.r_[v,u])),shape=(n,n)).tocsr()
    degree=np.array(A.sum(axis=1)).ravel();assert max(A.data)==1 and max(degree)<=3 and min(degree)>0
    assert connected_components(A,directed=False)[0]==1
    inv=diags(1/np.sqrt(degree));L=(eye(n)-inv@A@inv).tocsr()
    zero=np.sqrt(degree/degree.sum());zero_res=float(np.linalg.norm(L@zero));assert zero_res<=1e-10
    geom=geometry(A,degree,np.random.SeedSequence([20261219,model_i,schedule,rep,g,992]))
    exact=exact_reference(L,n) if g==4 else None
    if time.monotonic()>deadline:raise TimeoutError('after exact controls and geometry')
    rng=np.random.default_rng(np.random.SeedSequence([20261219,model_i,schedule,rep,g,991]))
    P=[[],[]];K=[[],[]];min_ritz=2.;orders=[]
    for i in range(PROBES):
        if time.monotonic()>deadline:raise TimeoutError(f'SLQ probe {i}/{PROBES}')
        z=2*rng.integers(0,2,size=n,dtype=np.int8).astype(float)-1
        pairs,ritz,order=quadrature(L,zero,z,n)
        min_ritz=min(min_ritz,ritz);orders.append(order)
        for j,(p,k) in enumerate(pairs):P[j].append(p);K[j].append(k)
    P=np.asarray(P);K=np.asarray(K)
    o128=estimate(P[0],K[0]);o256=estimate(P[1],K[1])
    a=estimate(P[1,:16],K[1,:16]);b=estimate(P[1,16:],K[1,16:])
    nominal,robust,nested,split=masks(o256,n,o128,a,b)
    result=dict(n=n,edges=len(edges),generation=g,schedule='sync' if schedule==0 else 'async',replicate=rep,
                model=('D' if model_i==1 else 'T'),zero_residual=zero_res,min_ritz=min_ritz,lanczos_steps=orders,
                geometry=geom,order128=o128,order256=o256,first_half=a,second_half=b,
                nominal_mask=nominal,robust_mask=robust,nested_mask=nested,split_mask=split,
                nominal_plateau=plateau(nominal,o256['ds']),validated_plateau=plateau(robust&nested&split,o256['ds']))
    if exact is not None:
        window=(exact['P']>=10/n)&(exact['ds']>=.8)
        limits={'P':.02*exact['P'],'ds':.05,'slope':.05};checks={}
        for key in limits:
            err=abs(o256[key]-exact[key]);allowed=np.maximum(limits[key],3*o256[key+'_se'])
            checks[key]=dict(max_absolute_error=float(max(err[window],default=0)),fail_points=int(np.sum(window&(err>allowed))))
        exact_nom=exact['nominal'];nested_fail=int(np.sum(exact_nom&~nested));split_fail=int(np.sum(exact_nom&~split))
        passed=all(v['fail_points']==0 for v in checks.values()) and not nested_fail and not split_fail
        result['exact']=exact
        result['validation']=dict(window_points=int(window.sum()),checks=checks,nested_fail_points=nested_fail,
                                  split_fail_points=split_fail,passed=bool(passed))
    return serial(result)


def run(budget):
    deadline=time.monotonic()+budget;grows=[]
    for i,name in ((1,'D'),(2,'T')):
        gadget=GADGETS[name][0]
        for schedule,rep in [(0,0),*( (1,r) for r in (12,13,14))]:
            grows.append(dict(model_i=i,schedule=schedule,rep=rep,gadget=gadget,edges=[(0,1)],n=2,
                              rng=np.random.default_rng(np.random.SeedSequence([20261219,i,rep])),previous_g=0,passed=True))
    rows=[];stopped=None
    for g in (4,5,6):
        for grow in grows:
            i,schedule,rep=grow['model_i'],grow['schedule'],grow['rep']
            label=dict(model='D' if i==1 else 'T',schedule='sync' if schedule==0 else 'async',replicate=rep,generation=g)
            if not grow['passed']:
                rows.append(dict(**label,gated='n1038 exact SLQ validation failed'))
                continue
            if time.monotonic()>deadline:
                stopped=f'{label} before growth';break
            start=time.monotonic()
            if schedule==0:
                while grow['previous_g']<g:
                    grow['edges'],grow['n']=sync(grow['edges'],grow['n'],grow['gadget']);grow['previous_g']+=1
            else:
                while len(grow['edges'])<6**g:
                    grow['n']=step(grow['edges'],grow['n'],grow['gadget'],grow['rng'])
            assert len(grow['edges'])==6**g and grow['n']==2+4*(6**g-1)//5
            try:r=measure(grow['edges'],grow['n'],i,schedule,rep,g,deadline)
            except TimeoutError as e:
                stopped=f'{label}: {e}';break
            if g==4:grow['passed']=r['validation']['passed']
            rows.append(r)
            print(f'{label} seconds={time.monotonic()-start:.3f} nominal={r["nominal_plateau"]["octaves"]} validated={r["validated_plateau"]["octaves"]} exactgate={grow["passed"]}',file=sys.stderr,flush=True)
        if stopped:break
    return dict(schema=1,times=T.tolist(),probes=PROBES,orders=list(ORDERS),rows=rows,stopped=stopped)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--budget',type=float,default=360)
    args=parser.parse_args()
    print(json.dumps(run(args.budget),sort_keys=True,separators=(',',':'),allow_nan=False))
