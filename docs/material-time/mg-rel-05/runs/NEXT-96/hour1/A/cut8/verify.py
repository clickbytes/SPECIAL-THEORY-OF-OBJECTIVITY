"""Reconstruct every eight-slot witness from proposal labels and untreated BFS lengths."""
from pathlib import Path
from collections import Counter
import json
import numpy as np

HERE=Path(__file__).resolve().parent
LAB=HERE.parents[4]


def bfs(edges):
    links=[set() for _ in range(174)]
    for x,y in edges:
        assert x!=y and y not in links[x]
        links[x].add(y)
        links[y].add(x)
    dist=np.full((174,174),-1,dtype=int)
    for x in range(174):
        queue=[x]
        dist[x,x]=0
        for y in queue:
            for z in links[y]:
                if dist[x,z]<0:
                    dist[x,z]=dist[x,y]+1
                    queue.append(z)
        assert len(queue)==174
    return dist


def replay(row,edges,tags,distance):
    index=('short','middle','far').index(row['band'])
    lo,hi=((2,4),(5,9),(10,173))[index]
    old=edges.tolist()
    candidate=[(i,j) for i,(a,b) in enumerate(old) for j,(c,d) in enumerate(old)
               if i<j and len({a,b,c,d})==4 and lo<=distance[a,d]<=hi and lo<=distance[c,b]<=hi]
    random=np.random.Generator(np.random.PCG64([0x4e394351,row['history'],row['root'],index]))
    draws=random.integers(len(candidate),size=(50000,2))
    w=row['witness']
    pairings=[]
    changes=[]
    for source in w['source']:
        i,j=draws[source['proposal']-1]
        a,b=candidate[i]
        c,d=candidate[j]
        if source['swap']:
            c,d=d,c
        original=[(a,b),(c,d)]
        alternate=[(a,c),(b,d)]
        pairings.append((original,alternate) if source['sign']==1 else (alternate,original))
        def hist(pairs):
            count=Counter()
            for u,v in pairs:
                count[distance[old[u][0],old[v][1]]]+=1
                count[distance[old[v][0],old[u][1]]]+=1
            return count
        first,second=map(hist,pairings[-1])
        second.subtract(first)
        changes.append({k:v for k,v in second.items() if v})
    assert changes[0] and changes[0]==changes[1]
    (a,b),(c,d)=pairings
    expected=[a+d,b+c]
    cut=set(w['cut'])
    # Independently solve the small untreated generalized problem and sweep mode 1.
    from scipy.linalg import eigh
    A=np.zeros((174,174))
    for x,y in old:
        A[x,y]=A[y,x]=1
    d=A.sum(axis=1)
    D=np.diag(d)
    vals,vecs=eigh(D-A,D,subset_by_index=(0,2))
    assert row['mode']==1 and vals[2]>vals[1]>0
    f=vecs[:,1]
    order=np.argsort(f)
    recorded=sum((a in cut)!=(b in cut) for a,b in old)
    assert recorded==w['original_crossing']
    assert cut in (set(order[:len(cut)]),set(order[-len(cut):]))
    score=recorded/min(d[list(cut)].sum(),d.sum()-d[list(cut)].sum())
    rank=np.argsort(order)
    for k in range(1,len(f)):
        if f[order[k]]-f[order[k-1]]<=np.ptp(f)*1e-12:
            continue
        crossings=np.count_nonzero((rank[edges[:,0]]<k)!=(rank[edges[:,1]]<k))
        assert crossings/min(d[order[:k]].sum(),d[order[k:]].sum())>=score-1e-12
    arms=[w['low'],w['high']]
    assert arms[0]['crossing']<arms[1]['crossing']
    assert tags[w['slots']].tolist()==w['unchanged_tags']
    assert len(set(edges[w['slots']].ravel()))==16
    for arm in arms:
        order=list(map(tuple,arm['switches']))
        assert order in expected or order[::-1] in expected
        final=old.copy()
        for i,j in order:
            (a,b),(c,d)=final[i],final[j]
            final[i],final[j]=[a,d],[c,b]
            links=[set() for _ in range(174)]
            for x,y in final:
                assert x!=y and y not in links[x]
                links[x].add(y)
                links[y].add(x)
            seen={0}
            stack=[0]
            while stack:
                fresh=links[stack.pop()]-seen
                stack.extend(fresh)
                seen.update(fresh)
            assert len(seen)==174
        changed=[i for i in range(len(old)) if old[i]!=final[i]]
        assert changed==w['slots']
        assert sum((a in cut)!=(b in cut) for a,b in final)==arm['crossing']
        assert sorted(distance[tuple(final[i])] for i in changed)==arm['lengths']==arms[0]['lengths']


if __name__=='__main__':
    rows=json.loads((HERE/'witnesses.json').read_text())
    checked=0
    with np.load(LAB/'recovery05/snapshots.npz',allow_pickle=False) as archive:
        for i in range(0,len(rows),3):
            group=rows[i:i+3]
            prefix=f"h{group[0]['history']}_r{group[0]['root']}_g3_control_"
            edges=archive[prefix+'edges']
            tags=archive[prefix+'tags']
            dist=bfs(edges.tolist())
            for row in group:
                if row['legal']:
                    replay(row,edges,tags,dist)
                    checked+=1
    print(len(rows),checked)
