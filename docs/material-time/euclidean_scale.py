"""Large-N dimensionless mass gap and isotropic Euclidean transfer controls."""
from __future__ import annotations
import json
import math
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import i0e


def heat(d,m,subtract=False):
    if d==2 and m==0:
        return math.inf
    def integrand(s):
        t=math.exp(s)
        factor=-math.expm1(-m*m*t) if subtract else math.exp(-m*m*t)
        return t*float(i0e(2*t))**d*factor
    # Finite logarithmic range leaves < 1e-10 tail for d >= 3, m=0.
    lo,hi=-35.,60.
    return quad(integrand,lo,hi,epsabs=1e-12,epsrel=1e-10,limit=300)[0]


def direct(d,m,n):
    q=4*np.sin(math.pi*np.arange(n)/n)**2
    v=q
    for _ in range(d-2):
        v=v[...,None]+q
    return float(sum(np.sum(1/(m*m+x+v)) for x in q)/n**d)


def gap_study():
    checked=[]
    for d in [2,3,4]:
        for m in [.3,1.]:
            val=heat(d,m)
            checked.append(dict(d=d,m=m,heat=val,grids=[
                dict(n=n,integral=direct(d,m,n),abs_error=abs(direct(d,m,n)-val)) for n in [16,32,64]]))
    roots=[]
    limits=[]
    for d in [2,3,4]:
        ms=[.5,.1,.03,.01,.003,.001]
        bc=heat(d,0) if d>2 else None
        rows=[]
        for m in ms:
            b=heat(d,m)
            sub=None if d==2 else heat(d,m,subtract=True)
            ratio=None if d==2 else sub/(m if d==3 else m*m*math.log(1/(m*m)))
            rows.append(dict(m=m,beta=b,critical_difference=sub,asymptotic_ratio=ratio))
        if d==2:
            for i,r in enumerate(rows):
                r["slope"]=None if i==0 else (r["beta"]-rows[i-1]["beta"])/math.log(rows[i-1]["m"]/r["m"])
        limits.append(dict(d=d,beta_c=bc,rows=rows))
        bs=[.3,.5,.8,1.,1.2] if d==2 else [bc*x for x in [.5,.9,.99,.999,.9999]]
        for b in bs:
            lm=brentq(lambda z:heat(d,math.exp(z))-b,-25.,5.,xtol=1e-12)
            m=math.exp(lm)
            eps=2*math.asinh(m/2)
            roots.append(dict(d=d,beta=b,beta_fraction=None if bc is None else b/bc,m=m,gap=eps,xi=1/eps,residual=heat(d,m)-b))
    return dict(integration=checked,limits=limits,roots=roots)


def transfer(m,q):
    lam=m*m+float(np.sum(4*np.sin(np.asarray(q)/2)**2))
    eps=2*math.asinh(math.sqrt(lam)/2)
    L=512
    a=1/(lam+4*np.sin(math.pi*np.arange(L)/L)**2)
    fft=np.fft.ifft(a).real
    def exact(n):
        return (math.exp(-eps*n)+math.exp(-eps*(L-n)))/(2*math.sinh(eps)*(-math.expm1(-eps*L)))
    errs=[abs(float(fft[n])-exact(n)) for n in [0,1,2,5,10]]
    t=np.arange(1,7)
    gram=np.exp(-eps*(t[:,None]+t[None,:]))
    gap=2*math.asinh(m/2)
    return dict(eps=eps,rest_gap=gap,xi=1/gap,speed_squared=gap/math.sinh(gap),
                mass_residual=eps**2-gap**2-float(np.dot(q,q)),
                max_fourier_error=max(errs),min_reflection_eigenvalue=float(np.linalg.eigvalsh(gram)[0]))


def transfer_study():
    rows=[]
    for m in [.03,.1,.3,1.]:
        for q in [0,.01,.1,.5]:
            for axis,v in [("axis",np.array([q,0,0])),("diagonal",np.ones(3)*q/math.sqrt(3))]:
                rows.append(dict(m=m,q=q,direction=axis,**transfer(m,v)))
    return rows


def run():
    return dict(schema=1,gap=gap_study(),transfer=transfer_study())


if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,indent=2,allow_nan=False))
