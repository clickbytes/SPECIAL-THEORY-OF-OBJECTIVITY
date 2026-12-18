"""Non-lazy curvature and compact-dimension counterexamples."""
import itertools
import json
import numpy as np
from scipy.optimize import linear_sum_assignment


def assignment(cost):
    i,j=linear_sum_assignment(np.asarray(cost))
    return 1-float(np.asarray(cost)[i,j].mean())


def torus_geometry(lengths):
    d=len(lengths)
    lens=np.array(lengths)
    steps=np.concatenate([np.eye(d,dtype=int),-np.eye(d,dtype=int)])
    x=np.zeros(d,dtype=int);y=steps[0]
    def neigh(v):
        return [tuple((v+s)%lens) for s in steps]
    def dist(a,b):
        x=abs(np.array(a)-np.array(b))
        return int(np.minimum(x,lens-x).sum())
    a=neigh(x);b=neigh(y)
    cost=[[dist(u,v) for v in b] for u in a]
    counts=[len((set(neigh(u))&set(neigh(v)))-{tuple(x)}) for u,v in itertools.combinations(a,2)]
    # radius two induced ball: BFS using periodic graph
    ball={tuple(x)}|set(a)
    for u in a: ball.update(neigh(u))
    edges=sum(v in ball for u in ball for v in neigh(u))//2
    return dict(curvature=assignment(cost),square_pairs=[counts.count(0),counts.count(1),sum(c>1 for c in counts)],
                max_completions=max(counts),ball2_nodes=len(ball),ball2_edges=edges)


def dimensions(lengths):
    spec=[4*np.sin(np.pi*np.arange(L)/L)**2 for L in lengths]
    rows=[]
    for t in [.1,1,3,10,30,100,300,1000]:
        heats=[np.exp(-t*l) for l in spec]
        ds=sum(2*t*np.sum(l*w)/np.sum(w) for l,w in zip(spec,heats))
        rows.append(dict(t=t,spectral_dimension=float(ds)))
    return rows


def run():
    tori=[]
    for k in [4,3,2,1]:
        lens=[1024]*k+[6]*(4-k)
        tori.append(dict(lengths=lens,extended=k,**torus_geometry(lens),dimensions=dimensions(lens)))
    # Neighbor measures at x and y in complete bipartite graph: all across partitions distance 1.
    # In tree, y->x and y->y-other cost 1, x-other->x cost 1, x-other->y-other cost 3.
    tree=np.ones((8,8),dtype=int);tree[1:,1:]=3
    return dict(schema=1,tori=tori,
                bipartite=dict(curvature=assignment(np.ones((8,8))),square_pairs=[0,0,28],max_completions=7),
                tree=dict(curvature=assignment(tree),square_pairs=[28,0,0],max_completions=0))


if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,indent=2,allow_nan=False))
