"""Distance-to-edits bounds for all archived passive graphs."""
from collections import deque
from itertools import product
from pathlib import Path
import csv
import hashlib
import json

import numpy as np
from scipy import sparse
from scipy.sparse.csgraph import shortest_path
from scipy.stats import poisson

HERE=Path(__file__).resolve().parent
LAB=HERE.parents[4]


def edgekeys(edges,n):
    u,v=np.sort(edges,axis=1).T
    return u.astype(np.int64)*n+v


def graph(keys,n):
    u,v=np.divmod(keys,n)
    rows=np.r_[u,v]; cols=np.r_[v,u]
    return sparse.csr_matrix((np.ones(len(rows)),(rows,cols)),shape=(n,n))


def distance(adj,sources):
    d=np.full(adj.shape[0],-1,dtype=np.int32)
    d[sources]=0
    queue=deque(int(s) for s in sources)
    while queue:
        v=queue.popleft()
        for w in adj.indices[adj.indptr[v]:adj.indptr[v+1]]:
            if d[w]<0:
                d[w]=d[v]+1
                queue.append(int(w))
    return np.where(d<0,np.inf,d)


def support(a,b):
    n=int(max(a.max(),b.max()))+1
    ka,kb=edgekeys(a,n),edgekeys(b,n)
    common=np.intersect1d(ka,kb)
    diff=np.setxor1d(ka,kb)
    touched=np.unique(np.r_[diff//n,diff%n])
    assert len(diff)==40
    aa,bb=graph(ka,n),graph(kb,n)
    assert np.array_equal(np.diff(aa.indptr),np.diff(bb.indptr))
    r=distance(graph(common,n),touched)
    assert np.array_equal(r,distance(aa,touched)) and np.array_equal(r,distance(bb,touched))
    return (aa,bb),r,len(touched)


def normalized(adj):
    q=sparse.diags(1/np.sqrt(np.diff(adj.indptr)))
    return q@adj@q


def moments_check(graphs,r,order):
    A,B=[normalized(a) for a in graphs]
    basis=np.eye(A.shape[0])
    x,y=basis.copy(),basis.copy()
    max_error=0.
    for k in range(order+1):
        ids=np.where(2*r>=k)[0]
        if len(ids):
            error=float(np.max(np.abs(x[ids,ids]-y[ids,ids])))
            max_error=max(max_error,error)
            assert error<1e-12
        if k<order:
            x,y=A@x,B@y
    return max_error


def synthetic():
    # Two equal-degree graphs on ten vertices, with a far changed region.
    a=np.array([(k,k+1) for k in range(9)]+[(9,0)])
    b=a.copy()
    b[5],b[7]=(5,7),(6,8)
    n=10
    ka,kb=edgekeys(a,n),edgekeys(b,n)
    d=np.setxor1d(ka,kb)
    graphs=[graph(ka,n),graph(kb,n)]
    assert np.array_equal(np.diff(graphs[0].indptr),np.diff(graphs[1].indptr))
    r=distance(graph(np.intersect1d(ka,kb),n),np.unique(np.r_[d//n,d%n]))
    return moments_check(graphs,r,16)


def main():
    archive=LAB/'recovery05/snapshots.npz'
    observations=json.loads((LAB/'recovery05/observations.json').read_text())
    index={(x['history'],x['root'],x['g'],x['arm']):x for x in observations}
    rows,hists,checks=[],[],[]
    with np.load(archive,allow_pickle=False) as data:
        for h,root,g in product(range(1,33),(0,1),(3,4,5)):
            edges=[]
            for arm in ('local_passive','far_passive'):
                a=data[f'h{h}_r{root}_g{g}_{arm}_edges']
                expected=index[h,root,g,arm]['edges_sha256']
                assert hashlib.sha256(a.tobytes()).hexdigest()==expected
                edges.append(a)
            graphs,r,touched=support(*edges)
            if h in (1,12,20) and g==3:
                checks.append(moments_check(graphs,r,16))
            for cohort,ds in [('all',r),('original',r[:174])]:
                row=dict(history=h,root=root,g=g,cohort=cohort,n=len(ds),touched=touched,unreachable=int(np.isinf(ds).sum()))
                for k in (2,4,8,16,32):
                    row[f'identical_{k}']=float(np.mean(2*ds>=k))
                for t in (2,4,8,16):
                    row[f'heat_bound_{t}']=float(np.mean(poisson.sf(2*ds,t)))
                    if cohort=='all':
                        row[f'trace_bound_{t}']=min(10/len(r),row[f'heat_bound_{t}'])
                rows.append(row)
                vals,counts=np.unique(ds,return_counts=True)
                for v,c in zip(vals,counts):
                    hists.append(dict(history=h,root=root,g=g,cohort=cohort,distance=int(v) if np.isfinite(v) else 'infinity',count=int(c)))
    for name,table in [('levels',rows),('distances',hists)]:
        keys=list(dict.fromkeys(k for row in table for k in row))
        with (HERE/(name+'.csv')).open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=keys,lineterminator='\n');w.writeheader();w.writerows(table)
    out={}
    for g,cohort in product((3,4,5),('all','original')):
        subset=[r for r in rows if r['g']==g and r['cohort']==cohort]
        assert len(subset)==64
        out[f'g{g}_{cohort}']={}
        for k in subset[0]:
            if k.startswith(('identical_','heat_bound_','trace_bound_')):
                history=np.array([r[k] for r in subset]).reshape(32,2).mean(axis=1)
                out[f'g{g}_{cohort}'][k]={'mean':float(history.mean()),'median':float(np.median(history)),'min':float(history.min()),'max':float(history.max())}
    result=dict(graph_pairs=192,checks=checks,synthetic_error=synthetic(),summary=out,source_snapshot_sha256=hashlib.sha256(archive.read_bytes()).hexdigest())
    (HERE/'summary.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')

if __name__=='__main__':
    main()
