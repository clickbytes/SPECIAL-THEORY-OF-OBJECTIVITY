"""Reproducible deterministic controls for bridge-free graph gap powers."""
from pathlib import Path
import json
import sys
import numpy as np
from scipy import sparse
from scipy.sparse.csgraph import connected_components
from scipy.sparse.linalg import eigsh

HERE=Path(__file__).resolve().parent
LAB=HERE.parents[4]
sys.path.insert(0,str(LAB/'deduction/transport'))
from bridges import cut_volumes


def prism(m):
    n=m*m
    return np.array([((i+1)%n+b*n,i+b*n) for b in (0,1) for i in range(n)]+[(i,i+n) for i in range(n)],dtype=int)


def torus(m):
    def index(i,j,b):return b*m*m+(i%m)*m+j%m
    return np.array([(index(i,j,0),index(i+di,j+dj,1)) for i in range(m) for j in range(m) for di,dj in ((0,0),(1,0),(0,1))],dtype=int)


def formula(m,kind):
    if kind=='prism':
        return (2/3)*(1-np.cos(2*np.pi/m**2))
    return (4*(1-np.cos(2*np.pi/m)))/(3*(3+np.sqrt(5+4*np.cos(2*np.pi/m))))


def spectrum(m,kind):
    if kind=='prism':
        k=2*np.pi*np.arange(m*m)/(m*m)
        return np.sort(np.r_[1-(2*np.cos(k)+1)/3,1-(2*np.cos(k)-1)/3])
    k=2*np.pi*np.arange(m)/m
    v=abs(1+np.exp(1j*k[:,None])+np.exp(1j*k[None,:]))/3
    return np.sort(np.r_[(1-v).ravel(),(1+v).ravel()])


def check(m,kind):
    edges=prism(m) if kind=='prism' else torus(m)
    n=2*m*m
    assert len(edges)==3*m*m and len(set(tuple(sorted(e)) for e in edges))==len(edges)
    u,v=edges.T
    adjacency=sparse.csr_matrix((np.ones(2*len(edges)),(np.r_[u,v],np.r_[v,u])),shape=(n,n))
    assert np.all(np.diff(adjacency.indptr)==3) and connected_components(adjacency,return_labels=False)==1
    assert cut_volumes(edges)==[]
    L=sparse.eye(n)-adjacency/3.
    values,vecs=eigsh(L,k=4,sigma=-1e-7,which='LM',v0=np.sin(np.arange(n)+.1),tol=1e-12)
    residual=float(np.max(np.linalg.norm(L@vecs-vecs*values,axis=0)))
    expected=float(formula(m,kind))
    rel=float(abs(values[1]/expected-1))
    assert rel<1e-8 and residual<1e-10
    dense_error=None
    if m<=8:
        dense_error=float(np.max(abs(np.linalg.eigvalsh(L.toarray())-spectrum(m,kind))))
        assert dense_error<1e-10
    return dict(m=m,n=n,edges=len(edges),kind=kind,gap=float(values[1]),formula=expected,relative_error=rel,residual=residual,dense_error=dense_error)

if __name__=='__main__':
    rows=[check(m,k) for m in (3,4,8,16,32) for k in ('prism','hexagonal')]
    (HERE/'results.json').write_text(json.dumps(rows,indent=2,allow_nan=False)+'\n')
