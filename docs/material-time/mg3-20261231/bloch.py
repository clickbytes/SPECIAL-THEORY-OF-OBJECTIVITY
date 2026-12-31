"""MG III R03E. python bloch.py L > wave-L.jsonl"""
import sys
import json
from itertools import product
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import eigsh
from plane import fields, solve

dirs=np.array([[1.,0.],[0.,1.],[1.,1.],[1.,-1.]])
dirs/=np.linalg.norm(dirs,axis=1)[:,None]
angles=(.125,.5,1.5)


def operator(k,twist):
    n=k.shape[-1]
    sites=np.arange(n*n).reshape(n,n)
    i=np.tile(sites.ravel(),2)
    j=np.concatenate([np.roll(sites,-1,axis=a).ravel() for a in range(2)])
    phases=np.ones((2,n,n),complex)
    phases[0,-1,:]=np.exp(1j*twist[0])
    phases[1,:,-1]=np.exp(1j*twist[1])
    v=k.ravel()
    return sparse.coo_matrix((np.concatenate([v,v,-v*phases.ravel(),-v*phases.ravel().conj()]),
              (np.concatenate([i,j,i,j]),np.concatenate([i,j,j,i]))),shape=(n*n,n*n)).tocsc()


def eig(k,twist,dense=False):
    h=operator(k,twist)
    v0=np.random.default_rng(42).standard_normal(h.shape[0])
    w,u=eigsh(h,k=2,sigma=0.,which='LM',v0=v0,ncv=16,tol=1.e-10)
    take=w.argsort()
    w,u=w[take],u[:,take]
    residual=max(np.linalg.norm(h@u-u*w,axis=0)/np.linalg.norm(u,axis=0))
    assert residual<1e-8 and w[0]>0 and w[1]-w[0]>2*residual,(w,residual)
    if dense:
        direct=np.linalg.eigvalsh(h.toarray())
        assert np.allclose(direct[:2],w,atol=1e-10,rtol=1e-8)
    return w[0],w[1]-w[0],residual


def run(n,rep):
    ks=fields(n,rep)
    tensors=[solve(k)[0] for k in ks]
    out=[]
    for phase,(d,axis) in product(angles,enumerate(dirs)):
        speeds=[]
        for sector,(k,a) in enumerate(zip(ks,tensors)):
            w,g,r=eig(k,axis*phase,n==12 and rep==24 and phase==.5)
            v=np.sqrt(w)*n/phase
            speeds.append(v)
            out.append([phase,d,sector,v,v/np.sqrt(axis@a@axis)-1,g,r])
        if rep==-2:
            assert np.ptp(speeds)/np.mean(speeds)<1e-7,speeds
    return dict(n=n,rep=rep,rows=out)


if __name__=="__main__":
    n=int(sys.argv[1])
    for axis in dirs:
        w,_,_=eig(np.ones((2,n,n))*7,axis*.5)
        assert abs(w/(28*np.sum(np.sin(.25*axis/n)**2))-1)<1e-7
    for rep in [-2,-1,*range(24,32)]:
        print(json.dumps(run(n,rep),separators=(',',':'),default=float),flush=True)
