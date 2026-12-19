import sys,time,ctypes
from pathlib import Path
import numpy as np
from scipy.sparse import eye,diags
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
import run,extend
extend.configure()
gs=run.core.gs
from scipy.linalg import eigh_tridiagonal
def load_kernel():
    func=ctypes.CDLL(str(here/'fused.so')).advance
    pd=np.ctypeslib.ndpointer(dtype=np.float64, flags='C_CONTIGUOUS')
    pi=np.ctypeslib.ndpointer(dtype=np.int32, flags='C_CONTIGUOUS')
    func.argtypes=[ctypes.c_int,pi,pi,pd,pd,pd,pd,pd,pd,pd,ctypes.c_int,ctypes.c_int]
    func.restype=None
    return func

class Probe:
    def __init__(self,L,u,z):
        self.func=load_kernel()
        z=z-u*np.dot(u,z);self.w2=float(np.dot(z,z));self.q=z/np.sqrt(self.w2)
        self.old=np.zeros_like(z);self.v=np.empty_like(z)
        self.alpha=np.zeros(1024);self.beta=np.zeros(1024)
        self.u=u;self.L=L;self.done=0
    def advance(self,order):
        self.func(len(self.u),self.L.indptr,self.L.indices,self.L.data,self.u,self.q,self.old,self.v,self.alpha,self.beta,self.done,order)
        self.done=order
    def extract(self,order):
        beta=self.beta[:order]
        stop=np.flatnonzero(beta<1e-14)
        m=int(stop[0])+1 if len(stop) else order
        vals,vec=eigh_tridiagonal(self.alpha[:m],self.beta[:m-1])
        assert vals.min()>=-1e-9
        vals=np.maximum(vals,0.)
        weights=vec[0,:]**2*self.w2/len(self.u)
        decay=np.exp(-gs.T[:,None]*vals)
        return np.array([1/len(self.u)+decay@weights,decay@(weights*vals)])
if __name__=='__main__':
    data=np.load(extend.DATA/run.label(5,75,101,'lineage')/'g7-base.npz')
    n=int(data['n']);A,d=run.core.adjacency(data['edges'],n)
    L=(eye(n)-diags(1/np.sqrt(d))@A@diags(1/np.sqrt(d))).tocsr()
    u=np.sqrt(d/d.sum());z=2*run.core.rng(run.model_number(5,75),101,207).integers(0,2,size=n,dtype=np.int8).astype(float)-1
    gs.ORDERS=(256,512)
    t=time.monotonic();orig=np.array(gs.quadrature(L,u,z,n)[0]);print("old",time.monotonic()-t,flush=True)
    t=time.monotonic();p=Probe(L,u,z);p.advance(512);new=np.array([p.extract(order) for order in gs.ORDERS]);print("fused",time.monotonic()-t,flush=True)
    print("error",np.max(abs(orig-new),axis=(0,2)),np.max(abs(orig-new)/np.maximum(abs(orig),1e-20),axis=(0,2)),flush=True)
