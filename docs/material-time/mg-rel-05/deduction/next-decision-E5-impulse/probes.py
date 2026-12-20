"""Sparse exact-source propagation and independent half-step return trace probes."""
import hashlib
import numpy as np
from scipy import sparse
from scipy.sparse.csgraph import shortest_path,connected_components

RADII=np.array([8,16,32,64,128,256])
TIMES=np.array([8,12,16,24,32,48,64,96,128,192,256,384,512])
SOURCES=32
NPROBES=128
STATIONARY_PROBES=64
NBOOT=2000


def sha(array):
    return hashlib.sha256(np.ascontiguousarray(array).tobytes()).hexdigest()


def operators(edges,n):
    raw=np.asarray(edges,dtype=np.int32)
    u,v=raw.T
    A=sparse.csr_matrix((np.ones(2*len(raw)),(np.r_[u,v],np.r_[v,u])),shape=(n,n))
    d=np.asarray(A.sum(axis=1)).ravel()
    assert A.nnz==2*len(raw) and d.min()>0 and connected_components(A,directed=False,return_labels=False)==1
    S=(sparse.diags(1/np.sqrt(d))@A@sparse.diags(1/np.sqrt(d))).tocsr()
    P=(A@sparse.diags(1/d)).tocsr()
    return A,d,S,P


def impulses(A,P,sources):
    n=A.shape[0]
    dist=shortest_path(A,directed=False,indices=sources,unweighted=True)
    assert np.isfinite(dist).all()
    dist2=dist*dist
    volumes=np.stack([np.sum(dist<=r,axis=1) for r in RADII],axis=1)
    X=np.zeros((n,len(sources)));X[sources,np.arange(len(sources))]=1.
    wanted={int(t):j for j,t in enumerate(TIMES)}
    ret=np.empty((len(sources),len(TIMES)));msd=np.empty_like(ret)
    mass_error=0.
    for t in range(1,int(TIMES[-1])+1):
        X=P@X
        if t in wanted:
            j=wanted[t]
            mass_error=max(mass_error,float(np.max(abs(X.sum(axis=0)-1))))
            assert np.min(X)>-1e-14
            ret[:,j]=X[sources,np.arange(len(sources))]
            msd[:,j]=np.einsum("ij,ji->i",dist2,X)
    assert mass_error<1e-10
    return volumes,ret,msd,float(np.quantile(dist,.9)),mass_error,sha(dist)


def trace(S,d,seed,batch=16):
    n=len(d);pi=d/d.sum()
    rng=np.random.default_rng(seed)
    signs=(2*rng.integers(0,2,size=(NPROBES,n),dtype=np.int8)-1)
    uniform=np.empty((NPROBES,len(TIMES)));stationary=np.empty((STATIONARY_PROBES,len(TIMES)))
    wanted={int(t//2):j for j,t in enumerate(TIMES)}
    for start in range(0,NPROBES,batch):
        stop=min(start+batch,NPROBES)
        z=signs[start:stop].T.astype(float)
        fields=z/np.sqrt(n)
        stationary_count=max(0,min(stop,STATIONARY_PROBES)-start)
        if stationary_count:
            fields=np.concatenate((fields,z[:,:stationary_count]*np.sqrt(pi)[:,None]),axis=1)
        fields=np.ascontiguousarray(fields)
        for t in range(1,int(TIMES[-1]//2)+1):
            fields=S@fields
            if t in wanted:
                j=wanted[t];norms=np.einsum("ij,ij->j",fields,fields)
                uniform[start:stop,j]=norms[:stop-start]
                if stationary_count:stationary[start:start+stationary_count,j]=norms[stop-start:]
    assert np.all(uniform>=0) and np.all(stationary>=0)
    return uniform,stationary,sha(signs)


def contiguous(mask):
    result=np.zeros(len(mask),dtype=bool)
    for i,ok in enumerate(mask):
        if not ok:break
        result[i]=True
    return result


def scalar_fit(x,y,mask,observable):
    if mask.sum()<4 or np.any(y[mask]<=0):
        return None
    slope=float(np.polyfit(np.log(x[mask]),np.log(y[mask]),1)[0])
    if observable=="ds":
        return -2*slope if slope<0 else None
    if slope<=0:return None
    return slope if observable=="dH" else 2/slope


def curve_summary(values,x,mask,observable,seed,exact=False,weights=None):
    if weights is not None:values=values*weights[:,None]
    mean=values.mean(axis=0)
    estimate=scalar_fit(x,mean,mask,observable)
    if exact:
        bootstrap=np.repeat(mean[None,:],1,axis=0)
    else:
        rng=np.random.default_rng(seed)
        ix=rng.integers(len(values),size=(NBOOT,len(values)))
        bootstrap=values[ix].mean(axis=1)
    fits=[scalar_fit(x,row,mask,observable) for row in bootstrap]
    valid=np.array([v for v in fits if v is not None])
    ci=(np.quantile(valid,[.025,.975]).tolist() if len(valid) else None)
    stderr=np.zeros(len(x)) if exact else values.std(axis=0,ddof=1)/np.sqrt(len(values))
    return dict(observable=observable,x=x.tolist(),curve=mean.tolist(),mask=mask.tolist(),estimate=estimate,
                status="COMPUTED_EXPLORATORY" if estimate is not None else "UNRESOLVED_FIXED_WINDOW",
                conditional_ci95=ci,valid_bootstrap=len(valid),replicates=len(bootstrap),source_or_probe_se=stderr.tolist(),
                raw=values.tolist())


def measure(edges,n,source_seed,trace_seed,bootstrap_seed):
    A,d,S,P=operators(edges,n)
    rng=np.random.default_rng(source_seed)
    exact=n<=256
    sources=np.arange(n) if exact else np.sort(rng.choice(n,SOURCES,replace=False))
    vol,src_return,msd,scale,mass_error,distance_hash=impulses(A,P,sources)
    weights=n*d[sources]/d.sum()
    if exact:
        uret=src_return;sret=src_return*weights[:,None];probe_hash=None
    else:
        uret,sret,probe_hash=trace(S,d,trace_seed)
    masks=(contiguous(vol.mean(axis=0)<=n/10),
           contiguous(uret.mean(axis=0)>=10/n),
           contiguous(msd.mean(axis=0)<=.1*scale**2))
    uniform={
        "dH":curve_summary(vol,RADII,masks[0],"dH",[bootstrap_seed,0],exact),
        "ds":curve_summary(uret,TIMES,masks[1],"ds",[bootstrap_seed,1],exact),
        "dw":curve_summary(msd,TIMES,masks[2],"dw",[bootstrap_seed,2],exact),
    }
    stationary={
        "ds":curve_summary(sret,TIMES,contiguous(sret.mean(axis=0)>=10/n),"ds",[bootstrap_seed,3],exact),
        "dw":curve_summary(msd,TIMES,contiguous((msd*weights[:,None]).mean(axis=0)<=.1*scale**2),"dw",[bootstrap_seed,4],exact,weights),
    }
    if not exact:
        uniform["ds"]["nested32_estimate"]=scalar_fit(TIMES,uret[:32].mean(axis=0),masks[1],"ds")
        stationary["ds"]["nested32_estimate"]=scalar_fit(TIMES,sret[:32].mean(axis=0),np.asarray(stationary["ds"]["mask"]), "ds")
    estimates=[uniform[k]["estimate"] for k in ("dH","ds","dw")]
    residual=estimates[1]-2*estimates[0]/estimates[2] if all(v is not None for v in estimates) else None
    return dict(n=n,M=len(edges),sources=sources.tolist(),distance_sha256=distance_hash,
                probe_sha256=probe_hash,distance_q90=scale,mass_error=mass_error,uniform=uniform,
                stationary=stationary,stationary_source_weight_mean=float(weights.mean()),
                exact_all_sources=exact,ds_minus_2dh_over_dw=residual,
                source_return_curve=src_return.mean(axis=0).tolist())
