"""ARC-C2 independent Python TD continuation kernel and two-shift audit."""
from pathlib import Path
import sys
import time
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import eigsh
from scipy.sparse.csgraph import connected_components

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'archived'))
from returns import matrix,evaluate,draw,BASE

NS = 0x4e394346
ARMS = ('control','local_passive','far_passive')


def archived(z,h,r,g):
    key = f'h{h}_r{r}_g{g}_'
    edges = [list(map(tuple,z[key+arm+'_edges'].tolist())) for arm in ARMS]
    tags = z[key+'control_tags']
    for arm in ARMS[1:]:
        np.testing.assert_array_equal(z[key+arm+'_tags'],tags)
    return edges,tags.tolist()


def expand(edges,tags,slots,inherit,innovate,neighbor):
    untreated = edges[0]
    stars = [set() for _ in range(174)]
    for i,(u,v) in enumerate(untreated):
        stars[u].add(i)
        stars[v].add(i)
    births = []
    for i,p,q,z in zip(slots,inherit,innovate,neighbor,strict=True):
        i = int(i)
        u,v = untreated[i]
        stars[u].remove(i)
        stars[v].remove(i)
        y = tags[i]
        if p>=.5:
            if q<.25:
                y = 1-y
            else:
                neighbors = sorted(stars[u]|stars[v],key=untreated.__getitem__)
                y = tags[neighbors[int(z*len(neighbors))]]
        births.append(y)
        last = len(untreated)-1
        if i!=last:
            for vertex in untreated[last]:
                stars[vertex].remove(last)
                stars[vertex].add(i)
        a,b,c,d = range(len(stars),len(stars)+4)
        stars.extend(set() for _ in range(4))
        for graph in edges:
            x,w = graph[i]
            graph[i] = graph[last]
            if y:
                graph[last:] = [(x,a),(a,b),(b,d),(a,c),(c,d),(d,w)]
            else:
                graph[last:] = [(x,a),(a,w),(a,b),(b,c),(c,d),(d,b)]
        tags[i] = tags[last]
        tags[last:] = [y]*6
        for child in range(last,last+6):
            for vertex in untreated[child]:
                stars[vertex].add(child)
    return np.array(edges,dtype='<i4'),np.array(tags,dtype=np.uint8),np.array(births,dtype=np.uint8)


def gaps(s):
    lap = sparse.eye(s.shape[0])-s
    rows = []
    degree = s.getnnz(axis=1)
    assert connected_components(s,return_labels=False,directed=False)==1
    for shift in (-1e-8,-1e-9):
        x,v = eigsh(lap,k=3,sigma=shift,which='LM',v0=np.linspace(.1,1,s.shape[0])**2,tol=1e-11)
        residual = np.linalg.norm(lap@v[:,1]-x[1]*v[:,1])
        overlap = abs(np.sqrt(degree)@v[:,1])/np.sqrt(degree.sum())
        assert abs(x[0])<1e-11 and x[1]>0 and residual<1e-6*x[1] and overlap<1e-6
        rows.append((float(x[1]),float(residual),float(overlap)))
    assert abs(rows[0][0]/rows[1][0]-1)<1e-7
    return rows
