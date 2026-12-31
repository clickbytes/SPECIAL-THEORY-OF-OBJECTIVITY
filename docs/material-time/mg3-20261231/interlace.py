"""Interlaced exact two-gap example. Derivative inversion ignores construction labels."""
import numpy as np
from scipy.interpolate import BPoly
from scipy.optimize import brentq
import json

alpha=1e-6

def run(N):
    h=1/N
    i=np.arange(N+1)
    j=np.arange((16*N-3)//6+1)+.5
    p=i*h
    w=j*h
    b=w/np.hypot(w,2.)
    assert w[-1]<=8/3 and w[-1]+h>8/3
    assert np.diff(np.r_[0,b,.8]).max()<=h
    def val(x):
        return alpha*h*h*np.log1p(np.minimum(x,N)**2)
    counts=[]
    errors=[]
    for a in (1,2):
        knots=np.r_[p,a*w/2]
        y=np.r_[val(i),val(j)]
        order=knots.argsort()
        x=knots[order]
        y=y[order]
        dx=np.diff(x)
        assert dx.min()>=.249999*h
        curv=max(6*abs(np.diff(y))/dx**2)
        assert curv<.000289 and a*a/(a*a+x[-1]**2)**1.5>.04
        counts.append([len(x),float(curv)])
        spline=BPoly.from_derivatives(x,[[t,0.,0.] for t in y])
        assert max(abs(spline(p)-val(i)))<1e-19
        ds=spline.derivative()
        for sign in (-1,1):
            def vel(t):
                return t/np.hypot(a,t)+(sign*ds(t) if t<x[-1] else 0.)
            q=np.array([brentq(lambda z:vel(z)-v,0.,4.,xtol=1e-15) for v in b])
            assert max(abs(q-a*w/2))<8e-15
            g=np.hypot(a,q)+sign*spline(np.minimum(q,x[-1]))-b*q
            errors.append(float(max(abs(g-a*np.sqrt(1-b*b)-sign*val(j)))))
    assert max(errors)<2e-15
    return dict(N=N,positive_speeds=len(b),nodes_and_curvature=counts,
                worst=max(errors),half=float(val(N//2)),
                ratio=float(val(N//2)/(2*alpha*h*h*np.log(N))))

print(json.dumps([run(n) for n in (10,32,100,256,1000,2048)],indent=2))
