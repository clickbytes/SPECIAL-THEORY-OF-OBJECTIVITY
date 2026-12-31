"""Finite two-gap contraction test. No fitting. Units of MESH.md."""
from math import sqrt, ceil
from decimal import Decimal as Dec, localcontext
import numpy as np
import json

def schedule(h,D):
    # Decimal input independent of binary threshold rounding
    with localcontext() as ctx:
        ctx.prec=75
        h=Dec(h)
        D=Dec(D)
        t=h*h+D
        rho=(Dec(2).sqrt()+1)/(Dec(5).sqrt()+2)
        n=ceil(t.ln()/rho.ln())
        e=t+(n+1)*(D+(Dec(40)/3)*h)
        L=2*e.sqrt()
        R=Dec('.6')
        target=4000*(h+D.sqrt())
        valid=R+L<=1
        series=[]
        while valid and L>target:
            u=D+8*h*L
            drop=3*(3*L+h)+2*u.sqrt()
            nextL=Dec('.8')*L+2*u.sqrt()
            assert nextL<Dec('.9')*L
            if R-drop<Dec('.5'):
                valid=False
                break
            series.append([float(L),float(R),float(drop)])
            R-=drop
            L=nextL
        # The last gap comparison also consumes an interior margin.
        R-=3*(3*L+h)
        valid=valid and R>=Dec('.5')
        E=t+(n+1)*(D+8*h*L)
        return dict(h=float(h),D=float(D),n=n,first=float(e),
                    steps=len(series),radius=float(R) if valid else None,
                    slope=float(L) if valid else None,
                    improved=float(E) if valid else None)

def stress():
    rng=np.random.default_rng(814610)
    out=[]
    norm=lambda z:np.linalg.norm(z,axis=1,keepdims=True)
    for d in (1,2,3,7):
        a=rng.normal(size=(100000,d))
        Q=.6*rng.random((len(a),1))*a/norm(a)
        v=Q/np.sqrt(1+norm(Q)**2)
        w=rng.normal(size=Q.shape)
        b=v+w/norm(w)*10**rng.uniform(-8,-.25,size=(len(a),1))
        ok=(norm(b)<1).ravel()
        b,v,Q=b[ok],v[ok],Q[ok]
        P=Q+b/np.sqrt(1-norm(b)**2)
        ok=((norm(P)<=.6)&((Q*b).sum(axis=1,keepdims=True)>=0)).ravel()
        ratio=(norm(b-P/np.sqrt(4+norm(P)**2))/norm(b-v))[ok]
        assert ratio.max()<.8
        out.append([d,len(ratio),float(ratio.max())])
    # Global .8 is not valid on unbounded radii.
    Q=30.
    b=.5
    P=Q+b/sqrt(1-b*b)
    ratio=abs(b-P/sqrt(4+P*P))/abs(b-Q/sqrt(1+Q*Q))
    assert ratio>.99
    return dict(local=out,outside=ratio)

print(json.dumps(dict(runs=[schedule('1e-'+str(n),D) for D in ('0','1e-14')
                            for n in (3,5,7,9,10,12,16,24,40)],
                      stress=stress()),indent=2))
