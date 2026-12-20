"""Independent finite exact impulse and trace controls."""
import json
from pathlib import Path
import numpy as np
from scipy.linalg import eigh
from probes import operators,impulses,trace,measure,TIMES,RADII,scalar_fit

HERE=Path(__file__).resolve().parent


def cycle(n):return np.array([(i,(i+1)%n) for i in range(n)])
def torus(side):
    return np.array([(i*side+j,i*side+(j+1)%side) for i in range(side) for j in range(side)]+
                    [(i*side+j,((i+1)%side)*side+j) for i in range(side) for j in range(side)])
def tree(depth):
    n=2**(depth+1)-1
    return np.array([(i,j) for i in range(n) for j in (2*i+1,2*i+2) if j<n])


def small():
    rows=[]
    for name,edges in (("cycle64",cycle(64)),("torus8",torus(8)),("tree6",tree(6))):
        n=int(edges.max())+1
        A,d,S,P=operators(edges,n)
        vol,ret,msd,scale,mass,_=impulses(A,P,np.arange(n))
        vals,vec=eigh(S.toarray())
        expected=(vec*vec)@np.array([vals**t for t in TIMES]).T
        assert np.allclose(ret,expected,rtol=1e-11,atol=1e-12)
        z=np.random.default_rng(42).choice([-1.,1.],size=n)
        error=0.
        for t in TIMES:
            h=z.copy();v=z.copy()
            for _ in range(t//2):h=S@h
            for _ in range(t):v=S@v
            error=max(error,abs(h@h-z@v)/n)
        assert error<1e-12
        rows.append(dict(graph=name,max_diag_error=float(abs(ret-expected).max()),half_step_error=float(error),mass_error=mass))
    return rows


def larger():
    rows=[]
    for i,(name,edges) in enumerate((("cycle4096",cycle(4096)),("torus64",torus(64)),("tree10",tree(10)))):
        n=int(edges.max())+1
        result=measure(edges,n,[0x45354447,1000+i,0],[0x45354447,1000+i,1],1000+i)
        A,d,S,P=operators(edges,n)
        if name.startswith("cycle"):
            vals=np.cos(2*np.pi*np.arange(n)/n)
            reference=np.array([np.mean(vals**t) for t in TIMES])
            expected_stationary=reference
            orbit=np.array([0]);weight=np.array([1.])
        elif name.startswith("torus"):
            side=int(np.sqrt(n));one=np.cos(2*np.pi*np.arange(side)/side)
            vals=(one[:,None]+one[None,:])/2
            reference=np.array([np.mean(vals**t) for t in TIMES]);expected_stationary=reference
            orbit=np.array([0]);weight=np.array([1.])
        else:
            orbit=2**np.arange(11)-1
            weight=2.**np.arange(11);weight/=weight.sum()
            _,ret,_,_,_,_=impulses(A,P,orbit)
            reference=weight@ret
            p=weight*d[orbit];p/=p.sum();expected_stationary=p@ret
        volumes,ret,msd,_,_,_=impulses(A,P,orbit)
        checks={}
        for name2,exact,summary in (("dH",weight@volumes,result["uniform"]["dH"]),
                                    ("dw",weight@msd,result["uniform"]["dw"]),
                                    ("ds",reference,result["uniform"]["ds"]),
                                    ("stationary_ds",expected_stationary,result["stationary"]["ds"])):
            mask=np.asarray(summary["mask"]);mean=np.asarray(summary["curve"])
            obs=summary["observable"]
            target=scalar_fit(np.asarray(summary["x"]),exact,mask,obs)
            est=summary["estimate"]
            checks[name2]=dict(exact_curve=exact.tolist(),estimated_curve=mean.tolist(),mask=mask.tolist(),
                               exact_finite_slope=target,estimate=est,
                               relative_exponent_error=abs(est/target-1) if est is not None and target not in (None,0) else None,
                               relative_curve_rmse=float(np.sqrt(np.mean((mean[mask]-exact[mask])**2))/np.sqrt(np.mean(exact[mask]**2))) if mask.any() else None)
        rows.append(dict(graph=name,n=n,checks=checks,mass_error=result["mass_error"]))
    return rows


if __name__=="__main__":
    result=dict(small=small(),larger=larger())
    (HERE/"calibration.json").write_text(json.dumps(result,indent=2,sort_keys=True,allow_nan=False)+"\n")
    print("calibration complete",flush=True)
