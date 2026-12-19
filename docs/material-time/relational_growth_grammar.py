"""Bounded-degree edge-grammar growth, synchronized versus asynchronous."""
import json
import math

import numpy as np
from scipy.sparse import coo_matrix, diags, eye
from scipy.sparse.csgraph import shortest_path, connected_components
from scipy.sparse.linalg import spsolve

GADGETS = {
    'P': ([(0,2),(2,1)], 2, 2.),
    'D': ([(0,2),(2,3),(3,5),(2,4),(4,5),(5,1)], 4, 3.),
    'T': ([(0,2),(2,1),(2,3),(3,4),(4,5),(5,3)], 2, 2.),
}


def insert(edge, gadget, n):
    count=max(max(e) for e in gadget)-1
    vertices=[*edge,*range(n,n+count)]
    return [(vertices[i],vertices[j]) for i,j in gadget],n+count


def sync(edges,n,gadget):
    replacement=[]
    for e in edges:
        new,n=insert(e,gadget,n)
        replacement.extend(new)
    return replacement,n


def step(edges,n,gadget,rng):
    index=int(rng.integers(len(edges)))
    edge=edges[index]
    edges[index]=edges[-1]
    edges.pop()
    patch,n=insert(edge,gadget,n)
    edges.extend(patch)
    return n


def spectrum(A,degree):
    n=len(degree)
    if n>1500:
        return None
    if n<2:
        return None
    inv=diags(1/np.sqrt(degree)); L=eye(n)-inv@A@inv
    ev=np.linalg.eigvalsh(L.toarray()); assert ev[0]>-1e-10
    ev=np.maximum(0,ev)
    t=2.**(np.arange(-8,201)/8)
    values=np.exp(-t[:,None]*ev)
    returns=values.mean(axis=1); ds=2*t*(values@ev)/values.sum(axis=1)
    ln=np.log(np.maximum(ds,1e-300)); slope=np.gradient(ln,np.log(t))
    good=(ds>=.8)&(abs(slope)<=.15)&(returns>=10/n)
    spans=[]; start=None
    for i,yes in enumerate(good):
        if yes and start is None:start=i
        if start is not None and (not yes or i==len(good)-1):
            end=i if yes else i-1; spans.append((start,end)); start=None
    best=max(spans,key=lambda ab:ab[1]-ab[0]) if spans else None
    return dict(plateau_octaves=(best[1]-best[0])/8 if best else 0.,
                plateau_median=float(np.median(ds[best[0]:best[1]+1])) if best else None,
                normalized_laplacian_gap=float(ev[1]),times=t.tolist(),d_s=ds.tolist(),heat_return=returns.tolist())


def measure(edges,n,seed):
    u,v=np.array(edges,dtype=int).T
    A=coo_matrix((np.ones(2*len(edges)),(np.r_[u,v],np.r_[v,u])),shape=(n,n)).tocsr()
    assert max(A.data)==1 and connected_components(A,directed=False)[0]==1
    degree=np.array(A.sum(axis=1)).ravel();assert degree.max()<=3
    L=diags(degree)-A; rhs=np.zeros(n-1);rhs[0]=1
    # Ground terminal vertex 1; keep ordered list of remaining indices.
    keep=np.r_[0,np.arange(2,n)];red=L[keep][:,keep].tocsc();p=spsolve(red,rhs)
    residual=float(np.max(abs(red@p-rhs)));assert residual<=1e-7
    exact=n<=1500
    if exact:
        distances=shortest_path(A,directed=False,unweighted=True)
        means=distances.sum(axis=1)/(n-1)
        diameter=float(distances.max());terminal=float(distances[0,1]);vol_dist=distances
    else:
        rng=np.random.default_rng(seed);sample=rng.choice(n,size=min(32,n),replace=False)
        distances=shortest_path(A,directed=False,unweighted=True,indices=np.r_[0,1,sample])
        means=distances[2:].sum(axis=1)/(n-1)
        diameter=float(distances.max());terminal=float(distances[0,1]);vol_dist=distances[2:]
    return dict(n=n,edges=len(edges),max_degree=int(degree.max()),degree_hist=np.bincount(degree.astype(int),minlength=4).tolist(),
                terminal_distance=terminal,resistance=float(p[0]),residual=residual,diameter=diameter,exact_distances=exact,
                mean_distance=float(means.mean()),source_se=0. if exact else float(means.std(ddof=1)/math.sqrt(len(means))),
                balls={str(r):float((vol_dist<=r).sum(axis=1).mean()) for r in (1,2,4,8,16,32,64)},
                spectral=spectrum(A,degree))


def run():
    out=[]
    for i,(name,(gadget,l,r)) in enumerate(GADGETS.items()):
        E=len(gadget);targets=[E**g for g in (2,3,4,5)];v_new=max(max(e) for e in gadget)-1
        edges=[(0,1)];n=2;sync_rows=[]
        for g in range(1,6):
            edges,n=sync(edges,n,gadget)
            if g>=2:
                rec=measure(edges,n,np.random.SeedSequence([20261219,i,g,99]));rec['generation']=g
                assert rec['terminal_distance']==l**g
                assert abs(rec['resistance']/r**g-1)<=1e-7
                assert n==2+v_new*(E**g-1)//(E-1)
                sync_rows.append(rec)
        paths=[]
        for rep in range(12):
            rng=np.random.default_rng(np.random.SeedSequence([20261219,i,rep]));edges=[(0,1)];n=2;rows=[]
            for g,target in zip((2,3,4,5),targets):
                while len(edges)<target:n=step(edges,n,gadget,rng)
                assert len(edges)==target
                rec=measure(edges,n,np.random.SeedSequence([20261219,i,g,rep,77]));rec['generation']=g;rows.append(rec)
            paths.append(rows)
        exponent=math.log(l)/math.log(E)
        slopes=[float(np.polyfit(np.log(targets[-3:]),np.log([r['terminal_distance'] for r in seq[-3:]]),1)[0]) for seq in paths]
        res_slopes=[float(np.polyfit(np.log(targets[-3:]),np.log([r['resistance'] for r in seq[-3:]]),1)[0]) for seq in paths]
        means=np.mean([[r['terminal_distance'] for r in seq] for seq in paths],axis=0)
        mean=float(np.mean(slopes));ratio=float(means[-1]/sync_rows[-1]['terminal_distance'])
        out.append(dict(model=name,l=l,E=E,r=r,derived_global_dimension=1/exponent,sync=sync_rows,asynchronous=paths,
                        terminal_slopes=slopes,terminal_exponent=mean,terminal_exponent_se=float(np.std(slopes,ddof=1)/math.sqrt(len(paths))),
                        target_exponent=exponent,largest_ratio=ratio,resistance_slopes=res_slopes,
                        passes=abs(mean-exponent)<=.1 and .5<=ratio<=2))
    # Path with matched edge counts; exact analytical distances and degree distribution.
    # measure assumes terminal indices 0 and 1; replace terminal convention for path control by relabelling endpoints.
    matched=[]
    for E in (36,216,1296,7776):
        vertices=[0,*range(2,E+1),1]
        row=measure(list(zip(vertices[:-1],vertices[1:])),E+1,np.random.SeedSequence([20261219,E,556]));assert row['terminal_distance']==E
        matched.append(row)
    return dict(schema=1,models=out,matched_path=matched)


if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True,separators=(',',':'),allow_nan=False))
