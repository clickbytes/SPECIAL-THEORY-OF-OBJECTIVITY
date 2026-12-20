"""Archived controlled-cut feasibility with two separate revisions."""
import csv
import hashlib
import importlib.util
import json
from itertools import product
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import eigsh

HERE=Path(__file__).resolve().parent
LAB=HERE.parents[4]
spec=importlib.util.spec_from_file_location('original_cut_matching',HERE.parent/'cut-matching/search.py')
original=importlib.util.module_from_spec(spec);spec.loader.exec_module(original)
Context=original.Context


def cuts_from_modes(edges,expected):
    n=int(edges.max())+1
    u,v=edges.T
    degree=np.bincount(edges.ravel())
    A=sparse.csr_matrix((np.ones(2*len(edges)),(np.r_[u,v],np.r_[v,u])),shape=(n,n))
    q=sparse.diags(1/np.sqrt(degree));L=sparse.eye(n)-q@A@q
    val,vec=eigsh(L,k=5,sigma=-1e-7,which='LM',v0=np.sin(np.arange(n)+.1),tol=1e-11)
    assert abs(val[1]/expected-1)<1e-6
    err=float(np.max(np.linalg.norm(L@vec-vec*val,axis=0)))
    assert err<1e-9
    cuts=[]
    for mode in (1,2,3):
        if min(val[mode]-val[mode-1],val[mode+1]-val[mode])<=max(1e-6*val[mode],100*err):
            continue
        f=vec[:,mode]/np.sqrt(degree)
        order=np.lexsort((np.arange(n),f));rank=np.empty(n,dtype=int);rank[order]=np.arange(n)
        a,b=np.sort(np.stack([rank[u],rank[v]],axis=1),axis=1).T
        boundary=np.cumsum(np.bincount(a,minlength=n)-np.bincount(b,minlength=n))[:-1]
        vols=np.cumsum(degree[order])[:-1]
        phi=boundary/np.minimum(vols,degree.sum()-vols)
        eligible=np.diff(f[order])>1e-12*np.ptp(f)
        k=int(np.argmin(np.where(eligible,phi,np.inf)))
        cut=rank<=k
        if degree[cut].sum()>degree.sum()/2:cut=~cut
        actual=float(np.count_nonzero(cut[u]!=cut[v])/degree[cut].sum())
        assert abs(actual-phi[k])<1e-12
        if mode==1:
            cuts.append((mode,actual,cut))
        elif cuts and actual<=2*cuts[0][1] and not any(np.array_equal(cut,c) or np.array_equal(cut,~c) for _,_,c in cuts):
            cuts.append((mode,actual,cut))
    return cuts


def search(ctx,edges,cut,h,root,band,index,relax):
    eligible=ctx.eligible[band]
    pairs=np.column_stack(np.where(np.triu(eligible,1)))
    if len(pairs)<2:return None
    rng=np.random.default_rng([0x4e394351,h,root,index])
    choices=pairs[rng.integers(len(pairs),size=(50000,2))].reshape(-1,4)
    unique=(np.diff(np.sort(edges[choices].reshape(-1,8),axis=1),axis=1)>0).all(axis=1)
    ids=np.flatnonzero(unique)
    a,b,c,d=choices[unique].T
    u,v=edges.T
    def lengths(i,j):
        return np.stack([ctx.distance[u[i],v[j]],ctx.distance[u[j],v[i]]],axis=1)
    def crossings(i,j):
        return (cut[u[i]]!=cut[v[j]]).astype(int)+(cut[u[j]]!=cut[v[i]]).astype(int)
    baseline=np.sort(np.column_stack([lengths(a,b),lengths(c,d)]),axis=1)
    crossing=crossings(a,b)+crossings(c,d)
    candidates=[]
    for swap in (0,1):
        x,y=(c,d) if swap==0 else (d,c)
        new=np.sort(np.column_stack([lengths(a,x),lengths(b,y)]),axis=1)
        if relax:
            length_match=(np.abs(new-baseline)<=1).all(axis=1)&(new.sum(axis=1)==baseline.sum(axis=1))
        else:
            length_match=(new==baseline).all(axis=1)
        match=eligible[a,x]&eligible[b,y]&length_match&((crossings(a,x)+crossings(b,y))!=crossing)
        candidates.extend((int(ids[j]),swap) for j in np.flatnonzero(match))
    for proposal,swap in sorted(candidates):
        a,b,c,d=map(int,choices[proposal])
        x,y=(c,d) if swap==0 else (d,c)
        ans=[ctx.valid([(a,b),(c,d)]),ctx.valid([(a,x),(b,y)])]
        if any(v is None for v in ans):continue
        output=[]
        for z,order in ans:
            final=edges.copy()
            for i,j in order:
                final[i,1],final[j,1]=final[j,1],final[i,1]
                adj=[set() for _ in range(174)]
                for s,t in final:
                    assert s!=t and t not in adj[s]
                    adj[s].add(t);adj[t].add(s)
                seen={0};todo=[0]
                while todo:
                    new=adj[todo.pop()]-seen
                    seen.update(new);todo.extend(new)
                assert len(seen)==174
            changed=np.flatnonzero(np.any(final!=edges,axis=1))
            assert sorted(changed)==sorted([a,b,c,d])
            assert np.array_equal(np.bincount(final.ravel()),np.bincount(edges.ravel()))
            L=sorted(ctx.distance[final[changed,0],final[changed,1]].tolist())
            output.append(dict(crossing=int(np.count_nonzero(cut[final[:,0]]!=cut[final[:,1]])),z=int(z),lengths=L,switches=order))
        output.sort(key=lambda r:r['crossing'])
        low,high=output
        assert low['crossing']<high['crossing'] and sum(low['lengths'])==sum(high['lengths'])
        assert max(abs(x-y) for x,y in zip(low['lengths'],high['lengths']))<=int(relax)
        return dict(proposal=proposal+1,low=low,high=high,relative_z_span=abs(low['z']-high['z'])/max(ctx.initial,1),
                    exact_length=low['lengths']==high['lengths'])
    return None


def main():
    directory=LAB/'recovery05'
    recs=json.loads((directory/'observations.json').read_text())
    lookup={(r['history'],r['root']):r for r in recs if r['g']==3 and r['arm']=='control'}
    rows,witnesses=[],[]
    with np.load(directory/'snapshots.npz',allow_pickle=False) as archive:
        for h,root in product(range(1,33),(0,1)):
            edges=archive[f'h{h}_r{root}_g3_control_edges']
            rec=lookup[h,root]
            assert hashlib.sha256(edges.tobytes()).hexdigest()==rec['edges_sha256']
            bank=cuts_from_modes(edges,rec['gap'])
            ctx=Context(edges)
            for i,band in enumerate(('short','middle','far')):
                for variant in ('R2a','R2b'):
                    available=bank[:1] if variant=='R2a' else bank
                    row=dict(history=h,root=root,band=band,variant=variant,available_modes=len(available),legal=0)
                    for mode,phi,cut in available:
                        found=search(ctx,edges,cut,h,root,band,i,variant=='R2a')
                        if found is None:continue
                        row.update(legal=1,mode=mode,phi=phi,exact_length=found['exact_length'],relative_z_span=found['relative_z_span'],proposal=found['proposal'])
                        witnesses.append(dict(**row,cut_vertices=np.flatnonzero(cut).tolist(),low=found['low'],high=found['high']))
                        break
                    rows.append(row)
    keys=list(dict.fromkeys(k for r in rows for k in r))
    with (HERE/'eligibility.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=keys,lineterminator='\n');writer.writeheader();writer.writerows(rows)
    (HERE/'witnesses.json').write_text(json.dumps(witnesses,indent=2)+'\n')
    summary={}
    for variant,band in product(('R2a','R2b'),('short','middle','far')):
        ok=[r for r in rows if r['variant']==variant and r['band']==band and r['legal']]
        counts={h:sum(r['history']==h for r in ok) for h in range(1,33)}
        summary[variant+'_'+band]=dict(roots=len(ok),paired_histories=sum(c==2 for c in counts.values()),root_counts=[sum(r['root']==root for r in ok) for root in (0,1)],
                                        exact_lengths=sum(r['exact_length'] for r in ok),modal_counts={mode:sum(r['mode']==mode for r in ok) for mode in (1,2,3)},
                                        relative_z_spans=np.quantile([r['relative_z_span'] for r in ok],[0,.5,1]).tolist() if ok else [])
    (HERE/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')

if __name__=='__main__':
    main()
