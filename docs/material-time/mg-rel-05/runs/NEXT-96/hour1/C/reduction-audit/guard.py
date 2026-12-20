"""Experimental v2, fail closed near tiny pivots, separate from Q's original."""
import ctypes
from pathlib import Path
import numpy as np
from scipy.linalg import eigvalsh
from scipy import sparse
from scipy.sparse.csgraph import connected_components
from small import Reducer,Q

MIN_PIVOT = 1e-12


def checked(slots,births,cutoff,original,threshold):
    # Validate lengths, range and contiguity before crossing the raw pointer interface.
    slots,births,edges = map(np.asarray,(slots,births,original))
    if (slots.ndim!=1 or births.ndim!=1 or len(slots)!=len(births)
        or type(cutoff) is not int or not 0<=cutoff<=len(slots)<=1_000_000
        or edges.shape!=(1+5*cutoff,2) or cutoff>512
        or not np.isfinite(threshold) or not 0<=threshold<=2):
        raise ValueError('Invalid event counts, scratch cutoff or threshold')
    if (slots.dtype.kind not in 'iu' or births.dtype.kind not in 'iu'
        or edges.dtype.kind not in 'iu' or np.any(slots<0)
        or np.any(slots>5*np.arange(len(slots))) or np.any(births>1) or np.any(births<0)):
        raise ValueError('Invalid slot, tag or dtype')
    n = 2+4*cutoff
    u,v = edges.T
    if np.min(edges)<0 or np.max(edges)>=n or np.any(u==v):
        raise ValueError('Out-of-range vertex or self-loop')
    adjacency = sparse.csr_matrix((np.ones(len(u)),(u,v)),shape=(n,n))
    adjacency = adjacency + adjacency.T
    if adjacency.nnz!=2*len(edges) or connected_components(adjacency,directed=False,return_labels=False)!=1:
        raise ValueError('Cutoff must be simple and connected')
    return np.ascontiguousarray(slots,dtype=np.int32), np.ascontiguousarray(births,dtype=np.uint8), edges


class GuardedReducer(Reducer):
    def __init__(self,path,temp):
        source = Path(path).read_text()
        prior = 'scaled<128*std::numeric_limits<long double>::epsilon()'
        if source.count(prior)!=1 or Path(path).resolve()!=(Q/'elimination.cpp').resolve():
            raise ValueError('Unrecognized source')
        patched = Path(temp)/'guarded.cpp'
        patched.write_text(source.replace(prior,
            'scaled<=std::max(1.0e-12L,128*std::numeric_limits<long double>::epsilon())'))
        super().__init__(patched,temp)
        self.guard_reasons = {'pivot':0,'reduced':0}

    def gap(self,slots,births,cutoff,original):
        s,b,e = checked(slots,births,cutoff,original,0.)
        answer = super().gap(s,b,cutoff,e)
        if self.count(s,b,cutoff,e,answer['lower'])[0]!=1:
            raise ArithmeticError('Unresolved lower endpoint')
        high = self.count(s,b,cutoff,e,answer['upper'])[0]
        if high is None or high<2:
            raise ArithmeticError('Unresolved upper endpoint')
        return answer

    def count(self,slots,births,cutoff,original,threshold):
        s,b,e = checked(slots,births,cutoff,original,threshold)
        out = np.empty((len(e),3),dtype=np.float64)
        pivot = ctypes.c_double()
        negative = self.fn(s.ctypes.data,b.ctypes.data,len(b),cutoff,float(threshold),
                           out.ctypes.data,ctypes.byref(pivot))
        p = pivot.value
        if negative==-1:
            self.guard_reasons['pivot'] += 1
            return None,p
        if negative<0 or not np.isfinite(out).all() or not np.isfinite(p):
            raise ArithmeticError('Invalid Schur output')
        if p<=MIN_PIVOT:
            self.guard_reasons['pivot'] += 1
            return None,p
        n = 2+4*cutoff
        m = np.zeros((n,n))
        u,v = e.T
        for a,z,contribution in ((u,u,out[:,0]),(v,v,out[:,2]),(u,v,out[:,1]),(v,u,out[:,1])):
            np.add.at(m,(a,z),contribution)
        vals = eigvalsh(m)
        # Heuristic sensitivity floor for roundoff amplification, not a rigorous bound.
        relative = max(16*n*np.finfo(float).eps,128*np.finfo(np.longdouble).eps/p)
        if np.min(abs(vals))<=relative*np.max(abs(vals)):
            self.guard_reasons['reduced'] += 1
            return None,p
        return negative+int((vals<0).sum()),p
