"""Global dimension-neutral diagnostic, not microscopic dynamics."""
import json, math
import numpy as np

def parts(b,d):
    q,r=divmod(b,d)
    return [2**(q+1)]*r+[2**q]*(d-r)

def analyze(b,lens=None,hypercube=False):
    ts=2.**(np.arange(-8,201)/8)
    if hypercube:
        k=b;a=np.exp(-2*ts/b); ds=4*ts*a/(1+a)
        logreturn=b*(np.log1p(a)-math.log(2))
    else:
        k=2*len(lens);ds=np.zeros(len(ts));logreturn=np.zeros(len(ts))
        for L in lens:
            lam=4*np.sin(np.pi*np.arange(L)/L)**2/k
            for i,t in enumerate(ts):
                w=np.exp(-t*lam);ds[i]+=2*t*(lam@w)/w.sum();logreturn[i]+=math.log(w.mean())
    slope=np.gradient(np.log(np.maximum(ds,1e-300)),np.log(ts))
    qualifies=(ds>=.8)&(abs(slope)<=.15)&(logreturn>=math.log(10)-b*math.log(2))
    runs=[];start=None
    for i,yes in enumerate(qualifies.tolist()+[False]):
        if yes and start is None:start=i
        elif not yes and start is not None:
            runs.append((start,i-1));start=None
    if runs:
        lo,hi=max(runs,key=lambda r:r[1]-r[0]);span=(hi-lo)/8;med=float(np.median(ds[lo:hi+1]))
        plateau=dict(start=float(ts[lo]),end=float(ts[hi]),octaves=span,median_ds=med,pass_2octaves=span>=2)
    else:plateau=dict(start=None,end=None,octaves=0,median_ds=None,pass_2octaves=False)
    return dict(b=b,N=2**b,k=k,lens=lens,hypercube=hypercube,plateau=plateau,ts=ts.tolist(),ds=ds.tolist(),logreturn=logreturn.tolist(),slope=slope.tolist())

def run():
    rows=[]
    for b in [12,16,20]:
        for d in [1,2,3,4]:rows.append(dict(model=f"extended{d}",**analyze(b,parts(b,d))))
        rows.append(dict(model="hypercube",**analyze(b,hypercube=True)))
        for d in [1,2,3]:
            rows.append(dict(model=f"compact_to_{d}",**analyze(b,parts(b-3*(4-d),d)+[8]*(4-d))))
    return dict(schema=1,rows=rows)

if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,separators=(',',':'),allow_nan=False))
