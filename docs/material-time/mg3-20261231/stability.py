"""MG III R05C deterministic envelopes and two-dimensional nonradial example."""
import json
from mpmath import mp
mp.dps=70
m=mp.mpf(3)
R=mp.mpf(3)
precision=mp.mpf('1e-6')
delta=precision*2
norm=lambda p: mp.sqrt(sum(x*x for x in p))
shell=lambda m,p: mp.sqrt(m*m+sum(x*x for x in p))
sub=lambda p,q: tuple(a-b for a,b in zip(p,q))


def minimum(A,b,d):
    # J(k+1)-J(k)=d-A(1-b)b^k is increasing.
    k=max(0,int(mp.ceil(mp.log(d/(A*(1-b)))/mp.log(b))))
    f=lambda j:A*b**j+d*j
    assert (not k or f(k-1)>=f(k)) and f(k+1)>=f(k)
    return [k,float(f(k))]


def limits(dm):
    M=m+dm
    a=m/M
    rho=(mp.hypot(m,R)+m)/(mp.hypot(M,R)+M)
    q=1/(1+dm*mp.mpf('.1'))
    g=mp.hypot(m,R)-m
    assert 0<a<=rho<1
    return dict(gap=float(dm),upper=minimum(R,a,delta),
                lower=minimum(g,rho,delta),
                lower_curved=minimum(R**2/(2*m),q**2,delta))


def state(u,p,e):
    # F = u sqrt(1-|v|²) + e v_y². Evaluate E by two independent scalar solves.
    # Stationary dual: v_x=p_x/w, v_y=p_y/(w-2e), w=u/s.
    lo,hi=u,u+norm(p)+2*e+1
    for _ in range(210):
        w=(lo+hi)/2
        test=(p[0]/w)**2+(p[1]/(w-2*e))**2+(u/w)**2-1
        if test>0:
            lo=w
        else:
            hi=w
    v=(p[0]/w,p[1]/(w-2*e))
    s=mp.sqrt(1-norm(v)**2)
    E=u*s+e*v[1]**2+sum(a*b for a,b in zip(v,p))
    # Primal auxiliary displacement t: sup_t S_u(P+t e_y)-t²/(4e).
    t=mp.mpf(0)
    for _ in range(160):
        q=(p[0],p[1]+t)
        t=2*e*q[1]/shell(u,q)
    independent=shell(u,(p[0],p[1]+t))-t*t/(4*e)
    assert abs(E-independent)<mp.mpf('1e-52')
    return E,v,s


def run():
    report=[limits(mp.mpf(d)) for d in ('1','.1','.01','.001')]
    data=[]
    for e in [mp.mpf('.2'),precision]:
        for nums in [(0,0),(3,0),(0,3),(1,2),(-2,1),('1.8','2.4')]:
            p=tuple(map(mp.mpf,nums))
            light,_,_=state(m,p,e)
            heavy,v,s=state(m+1,p,e)
            # P-Q = Δ v/s. Reconstruct a primal allocation at common velocity.
            q=sub(p,tuple(x/s for x in v))
            lq,vq,_=state(m,q,e)
            assert norm(sub(v,vq))<mp.mpf("1e-52")
            assert abs(heavy-lq-shell(1,sub(p,q)))<mp.mpf("1e-52")
            assert norm(q)<=norm(p)+mp.mpf("1e-52")
            hm=light-shell(m,p)
            hM=heavy-shell(m+1,p)
            err=hM-hm
            if nums[1]==0:
                assert max(abs(hm),abs(hM))<mp.mpf('1e-52')
            else:
                assert hm>0 and abs(err)>mp.mpf('1e-40')
            assert abs(err)<=e
            if e==precision:
                assert -report[0]['lower'][1]<=hm<=report[0]['upper'][1]
            data.append(dict(e=float(e),P=list(map(float,p)),light=float(hm),
                             heavy=float(hM),gap_error=float(err)))
    print(json.dumps(dict(bounds=report,examples=data),indent=2))


if __name__=="__main__":
    run()
