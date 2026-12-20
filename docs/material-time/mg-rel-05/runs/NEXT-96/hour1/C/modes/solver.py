"""ARC-C3. Eight ordered nonzero modes plus one exterior guard."""
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import eigsh

RANKS = (1,2,4,8)


def aligned_basis(x,y):
    # tr(P_x P_y)/rank. A rotation within either span cannot change this.
    assert x.shape==y.shape
    return float(np.sum((x.T@y)**2)/x.shape[1])


def clear(values,residuals,k):
    return bool(values[k]-values[k-1] > max(1e-6*values[k],100*(residuals[k]+residuals[k-1])))


def spectrum(edges,n):
    i,j = edges.T
    adjacency = sparse.csr_matrix((np.ones(len(i)),(i,j)),shape=(n,n))
    adjacency = adjacency + adjacency.T
    assert adjacency.nnz==2*len(edges)
    degree = adjacency.getnnz(axis=1)
    w = np.sqrt(degree)
    d = sparse.diags(1/w)
    lap = sparse.eye(n)-d@adjacency@d
    starts = [np.linspace(.1,1,n)**2,np.cos(np.arange(n)*.73451)]
    runs = []
    for shift,v0 in zip((-1e-8,-1e-9),starts):
        vals,x = eigsh(lap,k=10,ncv=min(n,32),which='LM',sigma=shift,v0=v0,tol=1e-11)
        assert abs(vals[0])<1e-11 and vals[1]>0
        vals,x = vals[1:],x[:,1:]
        residuals = np.linalg.norm(lap@x-x*vals,axis=0)
        overlap = abs(w@x).max()/np.linalg.norm(w)
        orth = abs(x.T@x-np.eye(9)).max()
        assert (residuals/vals).max()<1e-6 and overlap<1e-6 and orth<1e-8
        runs.append((vals,x,residuals,overlap,orth))
    v,x,e,_,_ = runs[0]
    v2,x2,e2,_,_ = runs[1]
    discrepancy = np.max(abs(v/v2-1))
    assert discrepancy<1e-7
    quality = {}
    for k in RANKS:
        if clear(v,e,k) and clear(v2,e2,k):
            quality[str(k)] = aligned_basis(x[:,:k],x2[:,:k])
            assert abs(quality[str(k)]-1)<1e-6
        else:
            quality[str(k)] = None
    return x[:,:8],dict(values=v.tolist(),second=v2.tolist(),relative_delta=float(discrepancy),
                         residuals=e.tolist(),second_residuals=e2.tolist(),
                         max_constant=float(max(r[3] for r in runs)),
                         max_gram=float(max(r[4] for r in runs)),overlap=quality)
