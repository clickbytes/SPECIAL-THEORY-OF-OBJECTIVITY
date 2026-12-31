"""Exploratory R03F: probe the order-four cancellation via a rational conic."""
import sympy as sp
from mpmath import mp

from bands_replay import WORDS, twisted
from low_replay import formal, coefficient


def repeated_trace(word, degree, raw):
    # Polynomial matrices of compliance shears. Retain all terms up to degree.
    A,B,C,D = [sp.S.One], [sp.S.Zero], [sp.S.Zero], [sp.S.One]
    for ch in word:
        r=raw[int(ch)]
        size=min(degree+1, len(A)+1)
        for vec in (A,B,C,D):
            if len(vec)<size:
                vec.append(sp.S.Zero)
        for j in reversed(range(1,size)):
            C[j]-=A[j-1]
            D[j]-=B[j-1]
        for j in range(size):
            A[j]+=r*C[j]
            B[j]+=r*D[j]
    return [A[j]+D[j] for j in range(len(A))]


def certify_domain(x, y, z, u, conic, delta4, delta5):
    """Polynomial identities backing the domain proof in TUNED.md."""
    D=5*u**2+7*u+5
    assert sp.discriminant(D,u)==-51
    assert sp.discriminant(u**2-u+1,u)==-3
    assert sp.expand(delta4-4*(5*x*x+7*x*y-5*x*z+5*y*y-5*y*z-7*z*z)**2)==0
    assert sp.expand(delta4.subs({x:1,z:1})-4*(y-1)**2*(5*y+7)**2)==0
    assert sp.cancel(conic[x]*D-(5*u*u-5*u-7))==0
    assert sp.cancel(conic[y]*D-(-7*u*u-5*u+5))==0
    left=(-5-sp.sqrt(165))/14
    right=(5-sp.sqrt(165))/10
    other_left=(-5+sp.sqrt(165))/14
    other_right=(5+sp.sqrt(165))/10
    assert sp.expand(-7*(u-left)*(u-other_left)-(-7*u*u-5*u+5))==0
    assert sp.expand(5*(u-right)*(u-other_right)-(5*u*u-5*u-7))==0
    assert left < -1 < right < 0 < other_left < 1 < other_right
    formula=2985984*u**2*(u-1)**2*(u+1)**2*(u**2-u+1)/D**5
    assert sp.cancel(delta5.subs(conic)-formula)==0
    assert conic[x].subs(u,-1)==conic[y].subs(u,-1)==1
    print("PASS conic, vertical line, positivity interval and degree-five identity")


def probe():
    A,B,C = WORDS[-1]
    x,y,z,u = sp.symbols("x y z u", real=True)
    t = -12*(1+u)/(5+7*u+5*u*u)
    conic = {x: 1+t,y: 1+u*t,z: sp.S.One}
    raw = tuple(sp.cancel(conic[v].subs(u,-sp.Rational(6,5))) for v in (x,y,z))
    print("sample compliance",raw)
    assert min(raw)>0 and len(set(raw))==3
    assert A[9:]+A[:9]==B and all(tuple(w.count(k) for k in "012")==(6,6,6) for w in (A,B,C))
    X=repeated_trace(A,8,raw)
    Y=repeated_trace(C,8,raw)
    deltas=[]
    for k in range(1,6):
        delta=(-1)**k*(coefficient(formal(C,k),(x,y,z))-coefficient(formal(A,k),(x,y,z)))
        deltas.append(delta)
        generic=sp.factor(delta.subs(conic))
        sample=sp.cancel(delta.subs(dict(zip((x,y,z),raw))))
        assert sample==Y[k]-X[k]
        print(k,"rational sample diff",sample,"on conic",generic)
    assert all(v==0 for v in deltas[:3])
    certify_domain(x,y,z,u,conic,*deltas[3:])
    assert Y[5]-X[5]==sp.Rational(1183632113664,309512375)
    return k,raw,Y[k]-X[k],-X[1]


def wave(k,raw,diff,slope):
    assert diff and slope>0
    mp.dps=100
    def to_mp(value):
        return mp.mpf(int(value.p))/int(value.q)
    expected=to_mp(diff/(2*slope**k))
    print("expected relative phase-speed power",2*k-2,"leading coefficient",mp.nstr(expected,19))
    a,_,c=WORDS[-1]
    previous=mp.inf
    for theta in map(mp.mpf,("0.1","0.01")):
        vals=[mp.eighe(twisted([1/to_mp(raw[int(i)]) for i in w],theta),
                       eigvals_only=True)[0] for w in (a,c)]
        ratio=mp.sqrt(vals[1]/vals[0])-1
        error=abs(ratio/theta**(2*k-2)/expected-1)
        print("theta",mp.nstr(theta,5),"speed ratio minus one",mp.nstr(ratio,17),
              "relative asymptotic error",mp.nstr(error,9))
        assert error<previous
        previous=error
    assert previous<mp.mpf("0.0001")


if __name__=="__main__":
    wave(*probe())
