"""Combine two nontrivial length-histogram changes exactly, without treated outcomes."""
from pathlib import Path
import sys
import numpy as np
from scipy import sparse
from scipy.sparse.csgraph import shortest_path
from scipy.sparse.linalg import eigsh

HERE=Path(__file__).resolve().parent
Q=HERE.parents[1]/'Q'
sys.path.insert(0,str(Q/'cut-matching-r2'))
from compare import cuts_from_modes, Context
sys.path.insert(0,str(HERE.parent/'A3/revision'))
from recheck import adjacency, side, direct
from evidence import BASE, LAB, dump, finish, hashes, sha

BANDS=('short','middle','far')
CAP=50000


def bank(edges):
    u,v=edges.T
    degree=np.bincount(edges.ravel()).astype(float)
    adj=sparse.csr_matrix((np.ones(len(u)),(u,v)),shape=(174,174))
    D=sparse.diags(degree)
    vals=eigsh(D-adj-adj.T,M=D,k=2,sigma=-1e-6,v0=np.cos(np.arange(174)+.2),return_eigenvectors=False)
    return cuts_from_modes(edges,float(max(vals)))


def blocks(ctx,edges,h,r,band,index):
    mask=ctx.eligible[band]
    pairs=np.column_stack(np.where(np.triu(mask,1)))
    rng=np.random.default_rng([0x4e394351,h,r,index])
    choices=pairs[rng.integers(len(pairs),size=(CAP,2))].reshape(-1,4)
    unique=(np.diff(np.sort(edges[choices].reshape(-1,8),axis=1),axis=1)>0).all(axis=1)
    ix=np.flatnonzero(unique)
    a,b,c,d=choices[unique].T
    # Interleave the two alternate pairings in the original proposal order.
    endpoints=np.stack([np.column_stack([a,b,c,d]),np.column_stack([a,b,d,c])],axis=1).reshape(-1,4)
    i,j,k,l=endpoints.T
    ok=mask[i,k]&mask[j,l]
    ids=(2*ix[:,None]+np.arange(2)).ravel()[ok]
    slots=endpoints[ok]
    u,v=edges.T
    def lengths(perm):
        return ctx.distance[u[slots],v[slots[:,perm]]]
    base=lengths([1,0,3,2])
    crossed=lengths([2,3,0,1])
    delta=np.zeros((len(slots),int(ctx.distance.max())+1),dtype=np.int8)
    rows=np.arange(len(slots))[:,None]
    np.add.at(delta,(rows,crossed),1)
    np.add.at(delta,(rows,base),-1)
    first=delta[np.arange(len(slots)),np.argmax(delta!=0,axis=1)]
    signs=np.sign(first)
    keep=signs!=0
    d=delta[keep]*signs[keep,None]
    return (dict(draws=CAP,distinct=int(unique.sum()),in_band=len(slots),nonzero=int(keep.sum())),
            ids[keep],slots[keep],signs[keep],[row.tobytes() for row in d])


def witness(ctx,edges,tags,cut,records,orders):
    original=adjacency(ctx.edges)
    distance=shortest_path(sparse.csr_matrix([[int(y in original[x]) for y in range(174)]
                      for x in range(174)]),directed=False,unweighted=True,method='D')
    changed=sorted(i for pair in orders[0][1] for i in pair)
    assert len(set(changed))==8 and len(set(edges[changed].ravel()))==16
    def crossing(graph):
        return sum(int(cut[x]!=cut[y]) for x,y in graph)
    outcomes=[]
    for z,order in orders:
        e=ctx.edges.copy()
        for i,j in order:
            (a,b),(c,d)=e[i],e[j]
            e[i],e[j]=(a,d),(c,b)
            links=adjacency(e)
            assert len(side(links,0))==174
            assert list(map(len,links))==list(map(len,original))
        assert [i for i in range(len(e)) if e[i]!=ctx.edges[i]]==changed
        assert [x for x,y in e]==[x for x,y in ctx.edges]
        assert sorted(y for x,y in e)==sorted(y for x,y in ctx.edges)
        assert direct(e)==z
        lengths=sorted(int(distance[e[i]]) for i in changed)
        outcomes.append(dict(z=z,crossing=crossing(e),lengths=lengths,switches=order))
    low,high=sorted(outcomes,key=lambda x:x['crossing'])
    assert high['crossing']>low['crossing'] and low['lengths']==high['lengths']
    return dict(cut=np.flatnonzero(cut).tolist(),original_crossing=crossing(ctx.edges),
                slots=changed,unchanged_tags=tags[changed].tolist(),source=records,
                low=low,high=high,relative_z_span=abs(low['z']-high['z'])/ctx.initial)


def join(ctx,edges,tags,cut,prepared):
    _,ids,slots,signs,keys=prepared
    u,v=edges.T
    def crossings(perm):
        return np.sum(cut[u[slots]]!=cut[v[slots[:,perm]]],axis=1)
    change=signs*(crossings([2,3,0,1])-crossings([1,0,3,2]))
    seen={}
    stats=dict(joins=0,overlap=0,illegal=0,cap=False)
    def oriented(t):
        a,b,c,d=map(int,slots[t])
        arms=([(a,b),(c,d)],[(a,c),(b,d)])
        return arms if signs[t]>0 else arms[::-1]
    for j,key in enumerate(keys):
        bucket=seen.setdefault(key,{})
        for delta,earlier in bucket.items():
            if delta==change[j]:
                continue
            for i in earlier:
                if stats['joins']==CAP:
                    stats['cap']=True
                    return stats,None
                stats['joins']+=1
                if len(set(edges[slots[i]].ravel())|set(edges[slots[j]].ravel()))!=16:
                    stats['overlap']+=1
                    continue
                a,b=oriented(i)
                c,d=oriented(j)
                arms=[ctx.valid(a+d),ctx.valid(b+c)]
                if None in arms:
                    stats['illegal']+=1
                    continue
                records=[dict(proposal=int(ids[t]//2)+1,swap=int(ids[t]%2),sign=int(signs[t]),
                              canonical_cross_delta=int(change[t])) for t in (i,j)]
                return stats,witness(ctx,edges,tags,cut,records,arms)
        bucket.setdefault(change[j],[]).append(j)
    return stats,None


def main():
    frozen=HERE/'FREEZE.sha256'
    src={k:d for d,k in (line.split(None,1) for line in frozen.read_text().splitlines())}
    assert src==hashes([LAB/k for k in src])
    src.update(hashes([frozen]))
    rows=[]
    evidence=[]
    with np.load(BASE/'snapshots.npz',allow_pickle=False) as archive:
        for h in range(1,33):
            for r in range(2):
                prefix=f'h{h}_r{r}_g3_control_'
                edges=archive[prefix+'edges']
                tags=archive[prefix+'tags']
                cuts=bank(edges)
                ctx=Context(edges)
                for index,band in enumerate(BANDS):
                    prepared=blocks(ctx,edges,h,r,band,index)
                    row=dict(history=h,root=r,band=band,available=len(cuts),**prepared[0],
                             joins=0,overlap=0,illegal=0,cap_hits=0,legal=0,mode='',relative_z_span='')
                    diagnostics=[]
                    result=None
                    for mode,phi,cut in cuts:
                        stats,result=join(ctx,edges,tags,cut,prepared)
                        for k in ('joins','overlap','illegal'):
                            row[k]+=stats[k]
                        row['cap_hits']+=int(stats['cap'])
                        diagnostics.append(dict(mode=mode,phi=phi,**stats))
                        if result:
                            lo,hi=((2,4),(5,9),(10,173))[index]
                            assert all(lo<=x<=hi for x in result['low']['lengths'])
                            row.update(legal=1,mode=mode,relative_z_span=result['relative_z_span'])
                            break
                    rows.append(row)
                    evidence.append(dict(**row,edges_sha256=sha(edges.tobytes()),tags_sha256=sha(tags.tobytes()),
                                         attempts=diagnostics,witness=result))
            print(h,flush=True)
    assert len(rows)==192
    summary={}
    for band in BANDS:
        ok=[x for x in rows if x['band']==band and x['legal']]
        counts=[sum(x['history']==h for x in ok) for h in range(1,33)]
        summary[band]=dict(roots=len(ok),paired=counts.count(2),
            root_counts=[sum(x['root']==r for x in ok) for r in range(2)],
            mode_counts=[sum(x['mode']==i for x in ok) for i in (1,2,3)],
            Z_range_median=np.quantile([x['relative_z_span'] for x in ok],[0,.5,1]).tolist() if ok else [])
    dump(HERE/'eligibility.csv',rows)
    dump(HERE/'witnesses.json',evidence)
    dump(HERE/'summary.json',summary)
    finish(__file__,src,['eligibility.csv','witnesses.json','summary.json'],summary,
           'Full prefix BFS, Dijkstra distance equality, oriented endpoint, degree and exact deletion checks.',
           'Archive only. A capped search miss does not establish impossibility.',
           'Return to Q for review. No fresh intervention or response.',
           'Reuse 0x4e394351 h1..32 root 0..1 band 0..2')


if __name__=='__main__':
    main()
