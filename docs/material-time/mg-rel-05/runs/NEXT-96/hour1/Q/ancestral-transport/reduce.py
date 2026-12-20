"""Exact topology reduction of common TD descendants to the original graph."""
from itertools import product
from pathlib import Path
import csv
import hashlib
import json

import numpy as np
from scipy import sparse
from scipy.linalg import solve
from scipy.sparse.csgraph import shortest_path
from scipy.sparse.linalg import splu

HERE=Path(__file__).resolve().parent
LAB=HERE.parents[4]


def terminal_weights(slots,births,cutoff):
    """Undo events in edge-slot order, keeping terminal length and resistance."""
    assert len(slots)==len(births)
    m=1+5*len(slots)
    r=np.ones(m)
    d=np.ones(m,dtype=np.int64)
    for t in range(len(slots)-1,cutoff-1,-1):
        parent=int(slots[t])
        tail=5*t
        assert 0<=parent<=tail
        rc=r[tail:tail+6]
        dc=d[tail:tail+6]
        if births[t]:
            a,b=rc[1]+rc[2],rc[3]+rc[4]
            rr=rc[0]+a*b/(a+b)+rc[5]
            dd=dc[0]+min(dc[1]+dc[2],dc[3]+dc[4])+dc[5]
        else:
            rr=rc[0]+rc[1]
            dd=dc[0]+dc[1]
        r[tail]=r[parent]
        d[tail]=d[parent]
        r[parent]=rr
        d[parent]=dd
    return r[:1+5*cutoff].copy(),d[:1+5*cutoff].copy()


def adj(edges,weights,n):
    u,v=edges.T
    return sparse.csr_matrix((np.r_[weights,weights],(np.r_[u,v],np.r_[v,u])),shape=(n,n))


def ground(edges,conductance,n):
    A=adj(edges,conductance,n)
    L=sparse.diags(np.asarray(A.sum(axis=1)).ravel())-A
    return L[1:,1:].tocsc()


def reduced(edges,rs,ds):
    n=int(edges.max())+1
    assert n==174
    G=ground(edges,1/rs,n).toarray()
    inv=np.zeros((n,n))
    inv[1:,1:]=solve(G,np.eye(n-1),assume_a='pos')
    diag=np.diag(inv)
    R=diag[:,None]+diag[None,:]-2*inv
    D=shortest_path(adj(edges,ds,n),directed=False)
    assert np.max(np.abs(R-R.T))<1e-8 and np.all(np.isfinite(D))
    assert np.min(R)>=-1e-10
    return R,D


def verify_full(edges,R,D):
    n=int(edges.max())+1
    lu=splu(ground(edges,np.ones(len(edges)),n))
    pairs=[(0,1),(2,17),(67,173),(3,90)]
    sources=np.array([i for i,j in pairs])
    target=np.array([j for i,j in pairs])
    current=np.zeros((n,len(pairs)))
    current[sources,range(len(pairs))]=1
    current[target,range(len(pairs))]=-1
    voltage=np.vstack([np.zeros((1,len(pairs))),lu.solve(current[1:,:])])
    full=voltage[sources,range(len(pairs))]-voltage[target,range(len(pairs))]
    error=float(np.max(np.abs(full/R[sources,target]-1)))
    assert error<1e-8,error
    fullD=shortest_path(adj(edges,np.ones(len(edges)),n),indices=sources,directed=False)
    assert np.array_equal(fullD[np.arange(len(pairs)),target],D[sources,target])
    return error


def synthetic():
    for kind,expected_r,expected_d in [(0,2,2),(1,3,4)]:
        r,d=terminal_weights([0],[kind],0)
        np.testing.assert_allclose(r,[expected_r])
        np.testing.assert_array_equal(d,[expected_d])
    # Select last slot at the second step of pure D, series lead gains 2.
    r,d=terminal_weights([0,5],[1,1],0)
    np.testing.assert_allclose(r,[5])
    np.testing.assert_array_equal(d,[7])
    # Select interior edge in a pure D graph and replace it with a T.
    r,d=terminal_weights([0,1],[1,0],0)
    np.testing.assert_allclose(r,[2+6/5])
    np.testing.assert_array_equal(d,[4])


def main():
    snap=LAB/'recovery05/snapshots.npz'
    obs=json.loads((LAB/'recovery05/observations.json').read_text())
    idx={(r['history'],r['root'],r['g'],r['arm']):r for r in obs}
    rows,checks=[],[]
    with np.load(snap,allow_pickle=False) as archive:
        for h,root,g in product(range(1,33),(0,1),(3,4,5)):
            weights=None
            for arm in ('local_passive','far_passive'):
                key=f'h{h}_r{root}_g{g}_{arm}'
                initial=f'h{h}_r{root}_g3_{arm}'
                edges=archive[key+'_edges']
                old=archive[initial+'_edges']
                assert hashlib.sha256(edges.tobytes()).hexdigest()==idx[h,root,g,arm]['edges_sha256']
                assert hashlib.sha256(old.tobytes()).hexdigest()==idx[h,root,3,arm]['edges_sha256']
                slots,births=(archive[key+'_'+k] for k in ('slots','births'))
                for k,arr in [('slots',slots),('births',births)]:
                    assert np.array_equal(arr,archive[f'h{h}_r{root}_g{g}_control_{k}'])
                rs,ds=terminal_weights(slots,births,43)
                if weights is None:
                    weights=(rs,ds,np.bincount(edges.ravel()))
                else:
                    assert all(np.array_equal(a,b) for a,b in zip(weights,(rs,ds,np.bincount(edges.ravel()))))
                R,D=reduced(old,rs,ds)
                if h in (1,12,20) and g>3:
                    checks.append(dict(history=h,root=root,g=g,arm=arm,relative_error=verify_full(edges,R,D)))
                n=R.shape[0]
                rmean=float(R.sum()/(n*(n-1)))
                rows.append(dict(history=h,root=root,g=g,arm=arm,
                                old_mean_resistance=rmean,old_mean_distance=float(D.sum()/(n*(n-1))),
                                terminal_resistance=float(R[0,1]),terminal_distance=float(D[0,1]),
                                mean_commute=2*len(edges)*rmean,descendant_resistance_mean=float(rs.mean()),
                                descendant_distance_mean=float(ds.mean())))
    keys=list(rows[0])
    with (HERE/'levels.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=keys,lineterminator='\n');writer.writeheader();writer.writerows(rows)
    metrics=['old_mean_resistance','old_mean_distance','terminal_resistance','terminal_distance']
    values=np.array([[r[k] for k in metrics] for r in rows]).reshape(32,2,3,2,4)
    logs=np.log(values[:,:,:,1,:]/values[:,:,:,0,:])
    # Keep both roots in each history block and shared draws across all 12 summaries.
    blocks=logs.mean(axis=1)
    rng=np.random.default_rng(2026122051)
    boot=blocks[rng.integers(32,size=(20000,32))].mean(axis=1)
    lo,hi=np.exp(np.quantile(boot,[.05/24,1-.05/24],axis=0))
    result={}
    for i,g in enumerate((3,4,5)):
        for j,k in enumerate(metrics):
            result[f'g{g}_{k}']=dict(ratio=float(np.exp(blocks[:,i,j].mean())),
                                      ci=[float(lo[i,j]),float(hi[i,j])],
                                      root_pair_increases=int((logs[:,:,i,j]>1e-12).sum()),
                                      history_increases=int((blocks[:,i,j]>1e-12).sum()),
                                      ties=int((abs(logs[:,:,i,j])<=1e-12).sum()))
    synthetic()
    payload=dict(graphs=len(rows),full_checks=checks,summary=result,source_sha256=hashlib.sha256(snap.read_bytes()).hexdigest())
    (HERE/'summary.json').write_text(json.dumps(payload,indent=2,allow_nan=False)+'\n')

if __name__=='__main__':
    main()
