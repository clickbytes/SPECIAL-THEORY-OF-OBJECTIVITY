"""Small exact-length matched head-switch library and deterministic delta selection."""
from pathlib import Path
import copy
import itertools
import sys
import numpy as np
from scipy.sparse.csgraph import connected_components,dijkstra
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'next-decision-M-active-pilot'))
import experiment as base
PAIRS=np.array([[1,0,3,2],[2,3,0,1],[3,2,1,0]])

def graph_from(edges,tags,birth_count=43):
    g=base.rec.Growth(0)
    g.edges=[tuple(map(int,e)) for e in edges]
    g.tags=list(map(int,tags))
    g.births=[0]*birth_count  # only length used by the continuation, real starts retain births
    g.reindex(max(max(e) for e in edges)+1)
    return g

def score_local(g,block,perm,counts,degree,old):
    edges=g.edges
    tags=1-np.asarray(g.tags,dtype=int)
    block=list(map(int,block))
    h={i:edges[block[perm[j]]][1] for j,i in enumerate(block)}
    affected=set()
    changed={}
    for i in block:
        u,v=edges[i]
        affected.update(g.incident[u])
        affected.update(g.incident[v])
        changed[v]=changed.get(v,0)-int(tags[i])
        changed[h[i]]=changed.get(h[i],0)+int(tags[i])
    delta=0
    for i in affected:
        u,v=edges[i]
        v=h.get(i,v)
        k=degree[u]+degree[v]-2
        total=12*(counts[u]+changed.get(u,0)+counts[v]+changed.get(v,0)-2*tags[i])
        assert k>0 and total%k==0
        delta+=total//k-old[i]
    return int(delta)

def connected_edit(g,block,perm):
    changed=g.edges.copy()
    for j,k in enumerate(perm):
        if j<k:
            i,l=map(int,(block[j],block[k]))
            (a,b),(c,d)=changed[i],changed[l]
            changed[i],changed[l]=(a,d),(c,b)
            if connected_components(base.matched.parent.matrix(changed,len(g.incident)),directed=False,return_labels=False)!=1:
                return None
    return changed

def select(g,seed,attempts=20000,match_degree=True):
    """Match sorted (slot tag, inserted length) multisets; maximize signed N12 span."""
    edges=np.asarray(g.edges,dtype=int)
    u,v=edges.T
    tags=np.asarray(g.tags,dtype=int)
    n=len(g.incident)
    distance=dijkstra(base.matched.parent.matrix(g.edges,n),directed=False,unweighted=True).astype(int)
    rng=np.random.default_rng(seed)
    blocks=rng.integers(len(edges),size=(attempts,4))
    # Eight distinct vertices implies four distinct slots.
    vertices=np.sort(edges[blocks].reshape(attempts,8),axis=1)
    blocks=blocks[np.all(np.diff(vertices,axis=1)>0,axis=1)]
    blocks=np.unique(np.sort(blocks,axis=1),axis=0)
    lengths=np.stack([distance[u[blocks],v[blocks[:,perm]]] for perm in PAIRS],axis=1)
    degree0=np.array([len(s) for s in g.incident],dtype=int)
    k=np.stack([degree0[u[blocks]]+degree0[v[blocks[:,perm]]]-2 for perm in PAIRS],axis=1)
    codes=np.sort(lengths+1000*tags[blocks][:,None,:]+(100000*k if match_degree else 0),axis=2)
    legal=np.min(lengths,axis=2)>=2
    degree=np.array([len(s) for s in g.incident],dtype=int)
    counts=np.array([sum(1-g.tags[i] for i in s) for s in g.incident],dtype=int)
    old=np.array([base.contribution(g,i) for i in range(len(edges))],dtype=int)
    best=None
    matched=0
    connected=0
    for a,b in itertools.combinations(range(3),2):
        ok=np.flatnonzero(legal[:,a]&legal[:,b]&np.all(codes[:,a]==codes[:,b],axis=1))
        matched+=len(ok)
        for j in ok:
            block=blocks[j]
            sa=score_local(g,block,PAIRS[a],counts,degree,old)
            sb=score_local(g,block,PAIRS[b],counts,degree,old)
            ea=connected_edit(g,block,PAIRS[a])
            eb=connected_edit(g,block,PAIRS[b])
            if ea is None or eb is None:
                continue
            connected+=1
            if (best is None or abs(sa-sb)>best[0]):
                low,high=((a,ea,sa),(b,eb,sb)) if sa<=sb else ((b,eb,sb),(a,ea,sa))
                best=(abs(sa-sb),block.tolist(),low,high)
    info=dict(attempts=attempts,unique_vertex_disjoint=len(blocks),matched=int(matched),connected=connected)
    if best is None:
        return None,info
    span,block,low,high=best
    graphs={}
    for name,(pair,edge,score) in [('local',low),('far',high)]:
        graph=copy.deepcopy(g)
        graph.edges=edge
        graph.reindex(n)
        assert np.array_equal(degree,[len(x) for x in graph.incident])
        assert np.array_equal(tags,graph.tags)
        assert {i for i in range(len(edges)) if tuple(edges[i])!=graph.edges[i]}==set(block)
        assert base.neighbor_sum(graph)-old.sum()==score
        graphs[name]=graph
    info.update(span=span,slots=block,low_pair=low[0],high_pair=high[0],low_delta=low[2],high_delta=high[2],
                tag_length_multiset=sorted((int(tags[i]),int(distance[edges[i,0],graphs['local'].edges[i][1]])) for i in block))
    assert info['tag_length_multiset']==sorted((int(tags[i]),int(distance[edges[i,0],graphs['far'].edges[i][1]])) for i in block)
    return graphs,info
