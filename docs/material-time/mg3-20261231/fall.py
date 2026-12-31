"""MG III R05E. Chart units c=1. SymPy plus direct numerical action differences."""
import json
import math
from scipy.integrate import quad
import sympy as sp

x,v,m,M=sp.symbols('x v m M',real=True)
b=sp.Function('b')(x)
A=sp.Function('A')(x,v)
s=sp.sqrt(1-v*v)
w=sp.diff(A,v,2)
D=sp.diff(A,x)-v*sp.diff(A,v,x)
g=sp.diff(b,x)/b
L=-m*b*s-A
num=sp.diff(L,x)-v*sp.diff(L,v,x)
den=sp.diff(L,v,2)
assert sp.simplify(num+m*sp.diff(b,x)/s+D)==0
assert sp.simplify(den-m*b/s**3+w)==0
residual=sp.simplify(num+g*s**2*den)
assert sp.simplify(residual+D+g*s**2*w)==0
cross=num*den.subs(m,M)-num.subs(m,M)*den
assert sp.simplify(cross-(M-m)*b*residual/s**3)==0
H=sp.Function('H')
W=H(b/s)/b**2
assert sp.simplify(-v*sp.diff(W,x)+g*sp.diff(s*s*W,v))==0
# Total derivative of chi adds chi_x*v to A.
B=sp.Function('chi')(x).diff(x)*v
assert sp.simplify(B.diff(x)-v*B.diff(x,v))==0 and B.diff(v,2)==0


def bump(energy):
    d=(energy-2)*(4-energy)
    return math.exp(1-1/d) if d>0 else 0.


def action_shift(x,v):
    # b=x in [1,2]. Integrate on actual support, without using the PDE.
    lo=math.sqrt(max(0.,1-(x/2)**2))
    hi=min(abs(v),math.sqrt(1-(x/4)**2))
    if hi<=lo:
        return 0.
    return .25*quad(lambda t:(abs(v)-t)*bump(x/math.sqrt(1-t*t)),
                    lo,hi,epsabs=2e-15,epsrel=2e-13,limit=250)[0]/x**2


def acceleration(x,v,mass,term,h):
    def lag(i,j):
        return -mass*(x+i*h)*math.sqrt(1-(v+j*h)**2)-term(x+i*h,v+j*h)
    weights={-2:1,-1:-8,1:8,2:-1}
    dx=sum(c*lag(i,0) for i,c in weights.items())/(12*h)
    dxv=sum(c*d*lag(i,j) for i,c in weights.items() for j,d in weights.items())/(144*h*h)
    dvv=(-lag(0,2)+16*lag(0,1)-30*lag(0,0)+16*lag(0,-1)-lag(0,-2))/(12*h*h)
    assert dvv>0
    return (dx-v*dxv)/dvv


def run():
    data=[]
    for name,fn in [('field',action_shift),('independent',lambda x,v:v**4/20)]:
        for loc in (1.2,1.5,1.8):
            for vel in (0.,.25,.7,.85,-.85,.94):
                vals=[acceleration(loc,vel,u,fn,.0001) for u in (3.,4.)]
                expected=[-(1-vel**2)/(loc-(0 if name=='field' else
                                  .6*vel**2*(1-vel**2)**1.5/u)) for u in (3.,4.)]
                err=max(abs(p-q) for p,q in zip(vals,expected))
                assert err<1e-6,(name,loc,vel,err)
                if name=='independent' and vel!=0:
                    assert abs(vals[0]-vals[1])>1e-5
                data.append(dict(law=name,x=loc,v=vel,lag_change=fn(loc,vel),
                                 accelerations=vals,absolute_error=err))
    assert max(r['lag_change'] for r in data if r['law']=='field')>.0001
    print(json.dumps(dict(max_error=max(t['absolute_error'] for t in data),rows=data),indent=2))


if __name__=='__main__':
    run()
