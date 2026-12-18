"""Exact Ising traces on equal-degree finite graph fixtures; no geometry inferred."""
import json, math
import numpy as np
from scipy.special import logsumexp
from scipy.sparse.csgraph import shortest_path
def canon(edges):return sorted({tuple(sorted(x)) for x in edges})
def circulant(n,offsets):return canon((i,(i+j)%n) for i in range(n) for j in offsets)
def torus(n):
    l=n//4
    return canon([(i*l+j,((i+1)%4)*l+j) for i in range(4) for j in range(l)]+[(i*l+j,i*l+(j+1)%l) for i in range(4) for j in range(l)])
def graph(n,e):
    A=np.zeros((n,n),dtype=int)
    for i,j in e:A[i,j]=A[j,i]=1
    return A
def random_bip(n,seed):
    rng=np.random.default_rng(seed);h=n//2
    for _ in range(100000):
        e=canon((i,h+int(j)) for p in [rng.permutation(h) for _ in range(4)] for i,j in enumerate(p))
        if len(e)==2*n and np.isfinite(shortest_path(graph(n,e),directed=False,unweighted=True)).all():return e
    raise RuntimeError('no valid graph')
def fixtures(n):
    x=[('circulant_1_2',circulant(n,[1,2])),('circulant_1_3',circulant(n,[1,3])),('torus',torus(n))]
    x.extend((f'bipartite_{s}',random_bip(n,s)) for s in [21,22])
    if n==16:
        x.append(('hypercube',canon((i,i^(1<<j)) for i in range(16) for j in range(4))))
        e=set((i,j) for a in [0,8] for i in range(a,a+4) for j in range(a+4,a+8))
        e.remove((0,4));e.remove((8,12));e|={(0,12),(4,8)}
        x.append(('joined_bicliques',sorted(e)))
    return x
def analyze(n,name,e):
    A=graph(n,e);d=A.sum(axis=1);assert all(d==4)
    distances=shortest_path(A,directed=False,unweighted=True)
    assert np.isfinite(distances).all()
    shared=A@A;tri=int(np.trace(shared@A)//6)
    cn=shared[np.triu_indices(n,1)]
    W=sum(math.comb(int(k),2) for k in d)
    Q=(sum(2 if x==2 else -x if x>=3 else 0 for x in cn)-6*tri)/W
    color=np.array(distances[0],dtype=int)%2;bip=all(color[i]!=color[j] for i,j in e)
    nums=np.arange(1<<n,dtype=np.uint32);cut=np.zeros(len(nums),dtype=np.int8)
    for i,j in e:cut+=(((nums>>i)^(nums>>j))&1).astype(np.int8)
    m=len(e);hist=np.bincount(cut,minlength=m+1)
    assert np.array_equal(cut,cut[::-1])
    support=np.flatnonzero(hist)
    E=m-2*support
    rows=[]
    for K in [-2,-1,-.5,0,.5,1,2]:
        logZ=float(logsumexp(np.log(hist[support])+K*E))
        rows.append(dict(K=K,logZ=logZ,loop=logZ-n*math.log(2)-m*math.log(math.cosh(K))))
    return dict(n=n,name=name,edges=e,Q=float(Q),triangles=tri,distance=float(distances.sum()/n/(n-1)),
                laplacian_gap=float(np.linalg.eigvalsh(4*np.eye(n)-A)[1]),bipartite=bool(bip),
                histogram=list(map(int,hist)),spinflip=True,rows=rows)
def run():
    rows=[analyze(n,name,e) for n in [12,16,20] for name,e in fixtures(n)]
    return dict(schema=1,rows=rows)
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,separators=(',',':'),allow_nan=False))
