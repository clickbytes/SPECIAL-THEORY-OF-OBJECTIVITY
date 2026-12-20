"""Independent finite references. No imports from the trace estimator."""
import numpy as np
from scipy import sparse

TIMES = np.array([8,12,16,24,32,48,64,96,128,192,256,384,512])


def torus(side):
    n = side**2
    edges = np.array([(i, j) for i in range(n) for j in
                      ((i+side)%n, i//side*side+(i+1)%side)])
    c = np.cos(2*np.pi*np.arange(side)/side)
    spectrum = (c[:, None]+c[None, :])/2
    curve = np.array([(spectrum**int(t)).mean() for t in TIMES])
    return n, edges, curve, curve


def tree(levels):
    n = 2**levels-1
    edges = np.array([((i-1)//2, i) for i in range(1, n)])
    u, v = edges.T
    adjacency = sparse.csr_matrix((np.ones(2*len(edges)),(np.r_[u,v],np.r_[v,u])),shape=(n,n))
    degree = adjacency.sum(axis=1).A1
    # All vertices at a fixed depth are equivalent. Propagate a single
    # source per depth with a column-stochastic random walk.
    count = 2**np.arange(levels)
    reps = count-1
    p = np.zeros((n,levels))
    p[reps,np.arange(levels)] = 1
    step = adjacency @ sparse.diags(1/degree)
    values = []
    for t in range(1, int(TIMES[-1])+1):
        p = step @ p
        if t in TIMES:
            values.append(p[reps,np.arange(levels)])
    diag = np.asarray(values)
    return n, edges, diag@count/n, diag@(count*degree[reps])/degree.sum()
