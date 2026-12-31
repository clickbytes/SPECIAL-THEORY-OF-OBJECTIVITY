"""MG III periodic tensor checks. Run with OPENBLAS_NUM_THREADS=1."""
import itertools as it
import json
import sys
import numpy as np
from scipy import fft, sparse
from scipy.sparse.linalg import LinearOperator, cg, spsolve
import sympy as sy

K = np.array([1.,4.,25.])


def fields(n, rep):
    # Shape [sector, axis, x, y]. Store the base of each forward edge.
    if rep < 0:
        x,y=np.indices((n,n))
        flip=y%2 if rep==-1 else 0
        s=np.stack((x,x+1+flip,x+2-flip))%3
        return np.repeat(K[s][:,None],2,axis=1)
    rng=np.random.default_rng([20261231,n,rep])
    p=np.asarray(list(it.permutations(K)))
    arr=np.tile(p,(n*n//6,1))
    return np.array([rng.permutation(arr) for _ in range(2)]).reshape(2,n,n,3).transpose(3,0,1,2).copy()


def incidence(nx,ny):
    ind=np.arange(nx*ny).reshape(nx,ny)
    b=np.tile(ind.ravel(),2)
    a=np.concatenate([np.roll(ind,-1,axis=i).ravel() for i in range(2)])
    return (sparse.eye(nx*ny,format='csr')[a]-sparse.eye(nx*ny,format='csr')[b])[:,1:]


def independent(k, exact=False):
    edges=incidence(*k.shape[1:])
    m=k.shape[1]*k.shape[2]
    g=np.repeat(np.eye(2),m,axis=0)
    if exact:
        b=sy.Matrix(edges.toarray().astype(int))
        c=sy.diag(*map(int,k.ravel()))
        g=sy.Matrix(g.astype(int))
        h=g-b*(b.T*c*b).inv()*b.T*c*g
        return h.T*c*h/m
    c=sparse.diags(k.ravel())
    h=g-edges@spsolve((edges.T@c@edges).tocsc(),edges.T@(c@g))
    return (h.T@(c@h))/m


def gradient(u):
    return np.array([np.roll(u,-1,axis=i)-u for i in range(2)])


def adj(f):
    return (np.roll(f[0],1,axis=0)-f[0])+(np.roll(f[1],1,axis=1)-f[1])


def solve(k):
    n=k.shape[-1]
    # Invert the uniform torus Laplacian off the constant mode.
    t=(2*np.sin(np.pi*np.arange(n)/n))**2
    den=t[:,None]+t[None,:n//2+1]
    den[0,0]=1.
    inv=1/den
    inv[0,0]=0.
    def pre(x):
        return fft.irfft2(fft.rfft2(x.reshape(n,n))*inv,s=(n,n)).ravel()
    def apply(x):
        return adj(k*gradient(x.reshape(n,n))).ravel()
    op=LinearOperator((n*n,n*n),matvec=apply,dtype=float)
    pc=LinearOperator(op.shape,matvec=pre,dtype=float)
    res=0.
    h=[]
    for v in np.eye(2):
        g=v[:,None,None]
        rhs=-adj(k*g).ravel()
        if np.linalg.norm(rhs)==0:
            u=np.zeros_like(rhs)
        else:
            u,info=cg(op,rhs,rtol=1.e-11,atol=0.,maxiter=500,M=pc)
            assert info==0,info
            res=max(res,float(np.linalg.norm(apply(u)-rhs)/np.linalg.norm(rhs)))
        h.append(g+gradient(u.reshape(n,n)))
    h=np.array(h)
    flux=(h*k).mean(axis=(-2,-1))
    energy=(h*k).reshape(2,-1)@h.reshape(2,-1).T/(n*n)
    err=float(np.max(abs(energy-flux)))
    assert res<=1.e-8 and err<=1.e-7,(err,res)
    assert np.all(energy.diagonal()+1.e-7>=1/np.mean(1/k,axis=(1,2)))
    assert np.all(energy.diagonal()-1.e-7<=np.mean(k,axis=(1,2)))
    return energy,res,err


def control():
    ref={}
    for rep in [-2,-1]:
        mini=fields(6,rep)[:,:,:3,:2]
        vals=[independent(k,True) for k in mini]
        assert vals[0]==sy.diag(sy.Rational(100,43),10)
        if rep==-2:
            assert vals[0]==vals[1]==vals[2]
        print('exact',rep,[list(x) for x in vals],file=sys.stderr)
        ref[rep]=np.array([np.array(x,dtype=float) for x in vals])
    assert np.allclose(solve(np.ones((2,12,12))*7)[0],7*np.eye(2))
    for k in fields(12,0):
        assert np.max(abs(independent(k)-solve(k)[0]))<1.e-7
    return ref


def record(n,rep,ref):
    ks=fields(n,rep)
    for k in ks:
        for axis in k:
            assert np.all(np.unique(axis,return_counts=True)[1]==n*n//3)
    out=[solve(k) for k in ks]
    a=np.array([v[0] for v in out])
    if rep<0:
        assert np.max(abs(a-ref[rep]))<=1.e-7
    norm=np.mean(np.trace(a,axis1=1,axis2=2))/2
    d=max(np.linalg.norm(i-j) for i,j in it.combinations(a,2))/norm
    anis=max(np.linalg.norm(i-np.trace(i)*np.eye(2)/2) for i in a)/norm
    return dict(n=n,rep=rep,D=float(d),A=float(anis),tensors=a.tolist(),
                residual=max(v[1] for v in out),energy_error=max(v[2] for v in out))


if __name__=='__main__':
    ref=control()
    for n in map(int,sys.argv[1:]):
        for rep in range(-2,24):
            print(json.dumps(record(n,rep,ref),separators=(',',':')),flush=True)
