"""MG III same-worldline clock versus dispersion audit."""
import sympy as s
import mpmath as mp
import json

v=s.symbols('v',real=True)
m,h,e=s.symbols('m h e',positive=True)
u=s.sqrt(1-v**2)
f=m*u+e*(1-u)**2
p=(m-2*e)*v/u+2*e*v
E=(m-2*e)/u+e*(2+v**2)
tested=[]


def verify(label,d):
    assert s.simplify(d)==0,(label,d)
    tested.append(label)


verify('p from stationary lag',p+f.diff(v))
verify('energy',E-f-v*p)
verify('positive inertia form',p.diff(v)-(m-2*e)/u**3-2*e)
verify('group speed',E.diff(v)-v*p.diff(v))
verify('rest energy',E.subs(v,0)-m)
verify('rest inertia',p.diff(v).subs(v,0)-m)
verify('rest momentum',p.subs(v,0))
verify('gap',f.subs(m,m+h)-f-h*u)
verify('even phase',f.subs(v,-v)-f)
verify('odd momentum',p.subs(v,-v)+p)
verify('limiting offset',s.limit(E-p,v,1,dir='-')-e)
verify('positive energy minus P',E-p-(m-2*e)*u/(1+v)-e*((1-v)**2+1))
verify('gap derivative fixed P',E.diff(m)-v*p.diff(m)-u)
verify('quartic lag offset',s.limit((f-m*u)/v**4,v,0)-e/4)
verify('cubic momentum offset',s.limit((p-m*v/u)/v**3,v,0)+e)
verify('nonlinear boundary diagnostic',(f-m*u).diff(v,2)-2*e*(u**-3-1))
rows=[]
for speed in (0,s.Rational(3,5),s.Rational(4,5)):
    params={m:3,e:s.Rational(1,4),v:speed}
    values=[s.cancel(z.subs(params)) for z in [u,f,p,E,E**2-p**2-m**2,p-m*v/u]]
    if speed:
        assert values[4]!=0 and values[5]!=0
    rows.append(list(map(str,values)))

# Independent momentum inversion by bisection. Use E=F+vP, not its expanded form.
mp.mp.dps=70
def energy(mass,P,epsilon):
    lo,hi=mp.mpf(-1),mp.mpf(1)
    def lag(x):
        t=mp.sqrt(1-x*x)
        return mass*t+epsilon*(1-t)**2
    for _ in range(210):
        mid=(lo+hi)/2
        if -mp.diff(lag,mid)<P:
            lo=mid
        else:
            hi=mid
    x=(lo+hi)/2
    assert abs(mp.diff(lag,x)+P)<mp.mpf('1e-49')
    return lag(x)+P*x,x


cases=[]
for P in map(mp.mpf,(-30,-3,-1,0,1,3,30)):
    a,x=energy(3,P,mp.mpf(1)/4)
    b,y=energy(4,P,mp.mpf(1)/4)
    ref=mp.sqrt(16+P**2)-mp.sqrt(9+P**2)
    assert a>abs(P) and b>abs(P)
    if P:
        assert 0<b-a<ref
    else:
        assert abs(b-a-ref)<mp.mpf('1e-55')
    for mass in (3,4):
        assert abs(energy(mass,P,0)[0]-mp.sqrt(mass**2+P**2))<mp.mpf('1e-55')
    cases.append(dict(P=int(P),beta_ground=float(x),beta_excited=float(y),
                      gap=float(b-a),standard=float(ref)))
print(json.dumps(dict(verified=tested,exact_columns=['s','F','P','E','shell_error','momentum_error'],
                      exact=rows,fixed_P=cases),indent=2))
