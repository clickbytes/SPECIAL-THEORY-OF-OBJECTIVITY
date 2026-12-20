"""Post hoc check of all labeled bridge cuts in passive arms, independently of gap ordering."""
import csv
from pathlib import Path
import numpy as np
import sys
import json

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'A1'))
from evidence import dump, sha


def profile(edges):
    # DFS fundamental-cycle boundary counters identify exactly the bridge subtrees.
    n=int(edges.max())+1
    links=[[] for _ in range(n)]
    for i,(u,v) in enumerate(edges.tolist()):
        links[u].append((i,v))
        links[v].append((i,u))
    seen=[-1]*n
    seen[0]=0
    order=[0]
    parent=[None]*n
    boundary=[0]*n
    stack=[(0,iter(links[0]))]
    while stack:
        u,it=stack[-1]
        item=next(it,None)
        if item is None:
            stack.pop()
            continue
        i,v=item
        if seen[v]<0:
            parent[v]=(i,u)
            seen[v]=len(order)
            order.append(v)
            stack.append((v,iter(links[v])))
        elif parent[u]!=(i,v) and seen[v]<seen[u]:
            boundary[u]+=1
            boundary[v]-=1
    assert len(order)==n
    # Always take the side excluding vertex zero. Integer masks are exact.
    mask=[1<<i for i in range(n)]
    out={}
    for v in reversed(order[1:]):
        i,u=parent[v]
        if boundary[v]==0:
            out[i]=(min(u,v),max(u,v),mask[v])
        mask[u]|=mask[v]
        boundary[u]+=boundary[v]
    assert mask[0]==(1<<n)-1 and boundary[0]==0
    return out


def main():
    rows=[]
    training={x['key']:x for x in map(json.loads,(HERE/'training.jsonl').read_text().splitlines())}
    with np.load(HERE/'snapshots.npz',allow_pickle=False) as archive:
        for h in range(1,9):
            for r in range(2):
                for g in (3,4,5):
                    names=[f'h{h}_r{r}_g{g}_{band}_passive' for band in ('short','middle','far')]
                    data=[archive[k+'_edges'] for k in names]
                    cuts=[profile(edges) for edges in data]
                    assert all(len(c)==training[k]['B'] for k,c in zip(names,cuts))
                    equal=cuts[0]==cuts[1]==cuts[2]
                    same_masks=all(set(x[2] for x in c.values())==set(x[2] for x in cuts[0].values()) for c in cuts[1:])
                    gaps=[training[k]['gap'] for k in names]
                    rows.append(dict(history=h,root=r,g=g,equal_bridge_slots_edges_and_sides=int(equal),
                                     equal_partitions=int(same_masks),short_B=len(cuts[0]),middle_B=len(cuts[1]),
                                     far_B=len(cuts[2]),middle_over_short=gaps[1]/gaps[0],
                                     far_over_middle=gaps[2]/gaps[1],far_over_short=gaps[2]/gaps[0]))
    dump(HERE/'profiles.csv',rows)
    for g in (3,4,5):
        print(g,[(x['history'],x['root'],x['equal_bridge_slots_edges_and_sides']) for x in rows if x['g']==g and x['equal_partitions']])


if __name__=='__main__':
    main()
