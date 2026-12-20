"""Find equal distance-multiset swaps with unequal crossing effects."""
import csv
import hashlib
from pathlib import Path
import json
import sys
import numpy as np
from itertools import product

HERE=Path(__file__).resolve().parent
LAB=HERE.parents[4]
sys.path.insert(0,str(HERE.parent/'cheeger'))
from sweep import sweep
import importlib.util
spec=importlib.util.spec_from_file_location('matching_original',HERE.parents[1]/'A/A3/search.py')
matching=importlib.util.module_from_spec(spec);spec.loader.exec_module(matching)
Context=matching.Context


def trial(ctx,edges,cut,h,root,band,index):
    mask=ctx.eligible[band]
    pairs=np.column_stack(np.where(np.triu(mask,1)))
    result=dict(history=h,root=root,band=band,eligible_pairs=len(pairs),attempts=0,
                distinct=0,alternate_in_band=0,same_length=0,cross_difference=0,legal=0)
    if len(pairs)<2:
        return result,None
    rng=np.random.default_rng([0x4e394351,h,root,index])
    choices=pairs[rng.integers(len(pairs),size=(50000,2))].reshape(-1,4)
    if not len(choices):return result,None
    all_endpoints=edges[choices].reshape(-1,8)
    unique=(np.diff(np.sort(all_endpoints,axis=1),axis=1)>0).all(axis=1)
    result['distinct']=int(unique.sum())
    selected=choices[unique]
    source_idx=np.flatnonzero(unique)
    u,v=edges.T
    a,b,c,d=selected.T
    base_len=np.sort(np.column_stack([ctx.distance[u[a],v[b]],ctx.distance[u[b],v[a]],ctx.distance[u[c],v[d]],ctx.distance[u[d],v[c]]]),axis=1)
    def crossings(i,j):
        return (cut[u[i]]!=cut[v[j]]).astype(int)+(cut[u[j]]!=cut[v[i]]).astype(int)
    base_cross=crossings(a,b)+crossings(c,d)
    witness=None
    candidates=[]
    for swap in (0,1):
        x,y=(c,d) if swap==0 else (d,c)
        allowed=mask[a,x]&mask[b,y]
        lengths=np.sort(np.column_stack([ctx.distance[u[a],v[x]],ctx.distance[u[x],v[a]],ctx.distance[u[b],v[y]],ctx.distance[u[y],v[b]]]),axis=1)
        same=allowed&(lengths==base_len).all(axis=1)
        other_cross=crossings(a,x)+crossings(b,y)
        change=same&(other_cross!=base_cross)
        result['alternate_in_band']+=int(allowed.sum())
        result['same_length']+=int(same.sum())
        result['cross_difference']+=int(change.sum())
        candidates.extend((int(source_idx[j]),swap,int(j)) for j in np.flatnonzero(change))
    for proposal,swap,j in sorted(candidates):
        a,b,c,d=map(int,selected[j])
        x,y=(c,d) if swap==0 else (d,c)
        p0=[(a,b),(c,d)];p1=[(a,x),(b,y)]
        first=ctx.valid(p0); second=ctx.valid(p1)
        if first is None or second is None:continue
        z0,order0=first;z1,order1=second
        e0=np.asarray(ctx.try_order(order0));e1=np.asarray(ctx.try_order(order1))
        assert np.array_equal(np.bincount(e0.ravel()),np.bincount(e1.ravel()))
        slots0=np.flatnonzero(np.any(e0!=edges,axis=1));slots1=np.flatnonzero(np.any(e1!=edges,axis=1))
        assert sorted(slots0)==sorted(slots1)==sorted([a,b,c,d])
        assert sorted(ctx.distance[e0[slots0,0],e0[slots0,1]])==sorted(ctx.distance[e1[slots1,0],e1[slots1,1]])
        # Independent BFS, starting afresh after each switch.
        for order,target in ((order0,e0),(order1,e1)):
            check=edges.copy()
            for i,k in order:
                check[i,1],check[k,1]=check[k,1],check[i,1]
                adj=[set() for _ in range(174)]
                for s,t in check:
                    assert s!=t and t not in adj[s]
                    adj[s].add(t);adj[t].add(s)
                seen={0};todo=[0]
                while todo:
                    new=adj[todo.pop()]-seen
                    seen.update(new);todo.extend(new)
                assert len(seen)==174
            assert np.array_equal(check,target)
        def boundary(e):return int(np.count_nonzero(cut[e[:,0]]!=cut[e[:,1]]))
        c0,c1=boundary(e0),boundary(e1)
        assert c0!=c1
        if c0>c1:
            c0,c1=c1,c0;z0,z1=z1,z0;order0,order1=order1,order0
        result.update(attempts=proposal+1,legal=1,base_boundary=boundary(edges),low_boundary=c0,high_boundary=c1,
                      low_z=z0,high_z=z1,relative_z_span=abs(z0-z1)/max(1,ctx.initial))
        witness=dict(**result,slots=sorted([a,b,c,d]),lengths=base_len[j].tolist(),
                     cut_vertices=np.flatnonzero(cut).tolist(),low_switch_order=order0,high_switch_order=order1)
        break
    if witness is None:result['attempts']=len(choices)
    return result,witness


def main():
    directory=LAB/'recovery05'
    observations=json.loads((directory/'observations.json').read_text())
    lookup={(r['history'],r['root']):r for r in observations if r['g']==3 and r['arm']=='control'}
    rows,witnesses=[],[]
    with np.load(directory/'snapshots.npz',allow_pickle=False) as archive:
        for h,root in product(range(1,33),(0,1)):
            edges=archive[f'h{h}_r{root}_g3_control_edges']
            rec=lookup[h,root]
            assert hashlib.sha256(edges.tobytes()).hexdigest()==rec['edges_sha256']
            cut,info=sweep(edges,rec['gap'])
            if cut is None:
                rows.extend(dict(history=h,root=root,band=band,legal=0,status='degenerate') for band in ('short','middle','far'))
                continue
            ctx=Context(edges)
            for i,band in enumerate(('short','middle','far')):
                row,witness=trial(ctx,edges,cut,h,root,band,i)
                rows.append(row)
                if witness:witnesses.append(witness)
    with (HERE/'eligibility.csv').open('w',newline='') as f:
        keys=list(dict.fromkeys(k for r in rows for k in r))
        w=csv.DictWriter(f,fieldnames=keys,lineterminator='\n');w.writeheader();w.writerows(rows)
    (HERE/'witnesses.json').write_text(json.dumps(witnesses,indent=2)+'\n')
    summary={}
    for band in ('short','middle','far'):
        cells=[r for r in rows if r['band']==band]
        ok=[r for r in cells if r['legal']]
        counts={h:sum(r['history']==h for r in ok) for h in range(1,33)}
        summary[band]=dict(roots=len(ok),paired_histories=sum(c==2 for c in counts.values()),root_counts=[sum(r['root']==root for r in ok) for root in (0,1)],
                           relative_z_spans=[float(x) for x in np.quantile([r['relative_z_span'] for r in ok],[0,.5,1])] if ok else [],
                           crossing_changes=[r['high_boundary']-r['low_boundary'] for r in ok])
    (HERE/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')

if __name__=='__main__':
    main()
