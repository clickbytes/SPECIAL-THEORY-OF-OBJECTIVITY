"""Independent exact finite-graph calibration of scaling estimators."""
from pathlib import Path
import json
import numpy as np

HERE=Path(__file__).resolve().parent
RADII=2**np.arange(3,10)
TIMES=2.**np.arange(3,13)


def slope(x,y,mask):
    x=np.asarray(x);y=np.asarray(y);mask=np.asarray(mask)&(y>0)&np.isfinite(y)
    if np.count_nonzero(mask)<4:return None
    a,b=np.polyfit(np.log(x[mask]),np.log(y[mask]),1)
    return dict(exponent=float(a),intercept=float(b),points=int(mask.sum()),window=x[mask].tolist(),
                rmse=float(np.sqrt(np.mean((np.log(y[mask])-a*np.log(x[mask])-b)**2))))


def torus(side, dimension):
    axis=np.arange(side);distance=np.minimum(axis,side-axis)
    if dimension==1:
        d=distance;eigen=1-np.cos(2*np.pi*axis/side)
    else:
        d=distance[:,None]+distance[None,:];eigen=1-(np.cos(2*np.pi*axis/side)[:,None]+np.cos(2*np.pi*axis/side)[None,:])/2
    volume=np.array([(d<=r).sum() for r in RADII]);heat=np.array([np.exp(-t*eigen).mean() for t in TIMES]);msd=[]
    for t in TIMES:
        kernel=np.fft.ifftn(np.exp(-t*eigen)).real
        assert np.min(kernel)>-1e-12 and abs(kernel.sum()-1)<1e-12
        msd.append(float(np.sum(kernel*d**2)))
    msd=np.array(msd);n=side**dimension
    mask=(TIMES<=side**2/100)&(heat>=10/n)
    h=slope(RADII,volume,(RADII<side/4)&(volume<=n/10))
    ds=slope(TIMES,heat,mask);dw=slope(TIMES,msd,mask)
    measured={'dH':h['exponent'] if h else None,'ds':-2*ds['exponent'] if ds else None,'dw':2/dw['exponent'] if dw else None}
    target={'dH':dimension,'ds':dimension,'dw':2}
    return dict(side=side,dimension=dimension,n=n,radii=RADII.tolist(),volume=volume.tolist(),times=TIMES.tolist(),heat=heat.tolist(),msd=msd.tolist(),fits=dict(dH=h,ds=ds,dw=dw),measured=measured,target=target,within_5_percent={k: v is not None and abs(v/target[k]-1)<=.05 for k,v in measured.items()})


def binary_tree(depth):
    radii=np.arange(1,depth+1);volume=2**(radii+1)-1
    power=np.polyfit(np.log(radii[:-2]),np.log(volume[:-2]),1);exponential=np.polyfit(radii[:-2],np.log(volume[:-2]),1)
    test=radii[-2:];truth=np.log(volume[-2:])
    return dict(depth=depth,radii=radii.tolist(),volume=volume.tolist(),power_holdout_rmse=float(np.sqrt(np.mean((np.polyval(power,np.log(test))-truth)**2))),exponential_holdout_rmse=float(np.sqrt(np.mean((np.polyval(exponential,test)-truth)**2))),known='root ball grows exponentially before depth truncation')


def main():
    result=dict(known=[torus(4096,1),torus(256,2),torus(512,2)],branching=binary_tree(16),note='Calibration uses exact circular Fourier eigenvalues and normalized heat kernel. This is a finite reference. Additional estimator validation is required on measured graphs.')
    (HERE/'calibration.json').write_text(json.dumps(result,indent=2)+'\n')
    for v in result['known']:print(v['dimension'],v['side'],v['measured'],v['within_5_percent'])
    print(result['branching'])


if __name__=='__main__':main()
