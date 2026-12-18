"""Sitewise saddle correction for regular but nontransitive block graph."""
import json
import numpy as np
from scipy.optimize import brentq, root


def laplacian(n):
    A=np.ones((9,9),dtype=complex)-np.eye(9,dtype=complex)
    A[0,1]=A[1,0]=0
    q=2*np.pi*np.arange(n)/n
    mats=np.broadcast_to(A,(n,9,9)).copy()
    mats[:,1,0]=np.exp(1j*q);mats[:,0,1]=np.exp(-1j*q)
    return 8*np.eye(9)-mats


def fields(L,mu):
    Q=L+np.diag(np.repeat(mu,[2,7]))
    eig,vec=np.linalg.eigh(Q)
    # diagonal elements of inverse via spectral decomposition
    diag=np.mean(np.sum(abs(vec)**2/eig[:,None,:],axis=-1),axis=0)
    return eig,diag


def calc(n):
    L=laplacian(n)
    spec=np.linalg.eigvalsh(L).ravel()
    spec=np.maximum(spec,0.)
    out=[]
    for b in [.05,.1,.14]:
        m2=brentq(lambda x:float(np.mean(1/(spec+x)))-b,1e-8,400.)
        e0,d0=fields(L,[m2,m2])
        f0=.5*(float(np.mean(np.log(e0)))-b*m2)
        def eq(z):
            eig,diag=fields(L,np.exp(z))
            return np.array([diag[0]-b,diag[2]-b])
        sol=root(eq,np.log([m2,m2]),tol=1e-11)
        # Solver may report stalled progress at machine epsilon; residual is criterion.
        mus=np.exp(sol.x)
        eig,diag=fields(L,mus)
        f=.5*(float(np.mean(np.log(eig)))-b*float(np.dot([2,7],mus))/9)
        out.append(dict(beta=b,mu_uniform=m2,mu_local=mus.tolist(),f_uniform=f0,f_local=f,
                        uniform_local_residual=float(np.max(abs(d0-b))),local_residual=float(np.max(abs(diag-b))),
                        minimum_eigenvalue=float(eig.min()),solver_report=sol.message))
    return out


def run():
    return dict(schema=1,coarse=calc(512),refined=calc(2048))


if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,indent=2,allow_nan=False))
