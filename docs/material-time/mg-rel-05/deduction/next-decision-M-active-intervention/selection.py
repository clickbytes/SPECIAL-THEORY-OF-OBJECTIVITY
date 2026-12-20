"""Five-block active intervention, matched tag/length/degree multisets."""
from pathlib import Path
import copy
import itertools
import numpy as np
from scipy.sparse.csgraph import connected_components,dijkstra
from selection_single import base,PAIRS,score_local
HERE=Path(__file__).resolve().parent

def connected_edit(g,block,perm):
    changed=g.edges.copy()
    for j,k in enumerate(perm):
        if j<k:
            i,l=map(int,(block[j],block[k]))
            (a,b),(c,d)=changed[i],changed[l]
            changed[i],changed[l]=(a,d),(c,b)
            if len({tuple(sorted(x)) for x in changed})!=len(changed):
                return None
            if connected_components(base.matched.parent.matrix(changed,len(g.incident)),directed=False,return_labels=False)!=1:
                return None
    return changed

def select(base_graph,seed,attempts=20000,blocks_n=5):
    """Choose positive N12 contrast increments without seeing later trajectories."""
    edges=np.asarray(base_graph.edges,dtype=int)
    u,v=edges.T
    tags=np.asarray(base_graph.tags,dtype=int)
    n=len(base_graph.incident)
    distance=dijkstra(base.matched.parent.matrix(base_graph.edges,n),directed=False,unweighted=True).astype(int)
    degree=np.array([len(s) for s in base_graph.incident],dtype=int)
    graphs={k:copy.deepcopy(base_graph) for k in ('local','far')}
    used=set()
    info=[]
    for stage in range(blocks_n):
        allowed=np.array(sorted(set(range(len(edges)))-used))
        rng=np.random.default_rng([*seed,stage])
        samples=allowed[rng.integers(len(allowed),size=(attempts,4))]
        vertices=np.sort(edges[samples].reshape(attempts,8),axis=1)
        samples=np.unique(np.sort(samples[np.all(np.diff(vertices,axis=1)>0,axis=1)],axis=1),axis=0)
        lengths=np.stack([distance[u[samples],v[samples[:,perm]]] for perm in PAIRS],axis=1)
        k=np.stack([degree[u[samples]]+degree[v[samples[:,perm]]]-2 for perm in PAIRS],axis=1)
        codes=np.sort(lengths+1000*tags[samples][:,None,:]+100000*k,axis=2)
        legal=np.min(lengths,axis=2)>=2
        old={}
        counts={}
        for name,g in graphs.items():
            assert all(g.edges[i]==tuple(edges[i]) for i in allowed)
            counts[name]=np.array([sum(1-g.tags[i] for i in s) for s in g.incident],dtype=int)
            old[name]=np.array([base.contribution(g,i) for i in range(len(edges))],dtype=int)
        candidates=[]
        matched=0
        for a,b in itertools.combinations(range(3),2):
            ok=np.flatnonzero(legal[:,a]&legal[:,b]&np.all(codes[:,a]==codes[:,b],axis=1))
            matched+=len(ok)
            for j in ok:
                block=samples[j]
                for low,high in ((a,b),(b,a)):
                    sl=score_local(graphs['local'],block,PAIRS[low],counts['local'],degree,old['local'])
                    sh=score_local(graphs['far'],block,PAIRS[high],counts['far'],degree,old['far'])
                    candidates.append((sh-sl,tuple(int(i) for i in block),low,high,sl,sh))
        candidates.sort(key=lambda t:(-t[0],t[1],t[2],t[3]))
        winner=None
        checked=0
        for score,block,lo,hi,sl,sh in candidates:
            checked+=1
            if score<=0:
                break
            el=connected_edit(graphs['local'],block,PAIRS[lo])
            eh=connected_edit(graphs['far'],block,PAIRS[hi])
            if el is not None and eh is not None:
                winner=(score,block,lo,hi,sl,sh,el,eh)
                break
        if winner is None:
            return None,dict(stages=info,failed_stage=stage,matched=matched,checked=checked)
        score,block,lo,hi,sl,sh,el,eh=winner
        for name,edge,local_score in [('local',el,sl),('far',eh,sh)]:
            graph=graphs[name]
            graph.edges=edge
            graph.reindex(n)
            assert np.array_equal(degree,[len(x) for x in graph.incident])
            assert graph.tags==base_graph.tags
            assert base.neighbor_sum(graph)-old[name].sum()==local_score
        def signature(g):
            return sorted((int(tags[i]),int(distance[edges[i,0],g.edges[i][1]]),
                           int(degree[edges[i,0]]+degree[g.edges[i][1]]-2)) for i in block)
        assert signature(graphs['local'])==signature(graphs['far'])
        used.update(block)
        info.append(dict(stage=stage,attempts=attempts,unique_vertex_disjoint=len(samples),matched=matched,checked=checked,
                         increment=score,slots=block,low_pair=lo,high_pair=hi,low_delta=sl,high_delta=sh,signature=signature(graphs['local'])))
    for g in graphs.values():
        assert {i for i in range(len(edges)) if g.edges[i]!=tuple(edges[i])}==used
    span=base.neighbor_sum(graphs['far'])-base.neighbor_sum(graphs['local'])
    assert span==sum(r['increment'] for r in info)>0
    return graphs,dict(stages=info,span=span,slots=sorted(used))
