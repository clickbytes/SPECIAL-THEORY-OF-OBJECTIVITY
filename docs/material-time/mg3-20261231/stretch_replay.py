"""Exploratory exact stretch test for the first order-four witness."""
import sympy as sp

from bands_replay import WORDS
from tuned_replay import repeated_trace

x,y,z,m,u=sp.symbols("x y z m u")
R=sp.ZZ.poly_ring(x,y,z)


def trace(word, degree=5):
    """Truncated product in integer polynomials in the three compliances."""
    a,b,c,d=[[r]+[R.zero]*degree for r in (R.one,R.zero,R.zero,R.one)]
    for ch in word:
        r=R.gens[int(ch)]
        for k in reversed(range(1,degree+1)):
            c[k]-=a[k-1]
            d[k]-=b[k-1]
        for k in range(degree+1):
            a[k]+=r*c[k]
            b[k]+=r*d[k]
    return [A+D for A,D in zip(a,d)]


def difference(copies, stack=False):
    a,_,c=WORDS[-1]
    def make(word):
        return word*copies if stack else "".join(ch*copies for ch in word)
    av,cv=trace(make(a)),trace(make(c))
    return [R.to_sympy(C-A) for A,C in zip(av,cv)]


def reconstruct(rows,k):
    basis=[]
    for i in range(2*k+1):
        poly=sp.S.One*sp.prod(m-j for j in range(2*k+1) if i!=j)
        basis.append(sp.expand(poly/poly.subs(m,i)))
    return sp.expand(sum(row[k]*b for row,b in zip(rows,basis)))


def main():
    rows=[difference(j) for j in range(11)]
    base=rows[1]
    recovered=[reconstruct(rows,k) for k in range(6)]
    for k in range(5):
        assert sp.expand(recovered[k]-m**(2*k)*base[k])==0
        print("PASS order",k,sp.factor(recovered[k]))
    c5=sp.Poly(recovered[5],m)
    print("order 5 powers",c5.monoms())
    print("difference vs pure scaling",sp.factor(recovered[5]-m**10*base[5]))
    D=5*u**2+7*u+5
    tuned={x:1-12*(1+u)/D,y:1-12*u*(1+u)/D,z:1}
    on_conic=sp.factor(recovered[5].subs(tuned))
    print("on conic",on_conic)
    assert sp.cancel(on_conic-m**10*base[5].subs(tuned))==0
    q=5*x*x+7*x*y-5*x*z+5*y*y-5*y*z-7*z*z
    assert sp.rem(recovered[5]-m**10*base[5],q,x)==0
    other=difference(13)
    assert all(sp.expand(t.subs(m,13)-q)==0 for t,q in zip(recovered,other))
    tiled=difference(13,True)
    assert sp.expand(tiled[4]-13**2*base[4])==0
    print("PASS held out m=13 symbolic stretch, periodic tiling at degree four")
    for raw in [(1,sp.Rational(1,4),sp.Rational(1,25)),(sp.Rational(31,19),sp.Rational(23,95),1)]:
        def direct(word):
            return repeated_trace("".join(ch*13 for ch in word),5,raw)
        left,right=direct(WORDS[-1][0]),direct(WORDS[-1][2])
        for k in range(6):
            assert right[k]-left[k]==other[k].subs(dict(zip((x,y,z),raw)))
        print("PASS rational check",raw)


if __name__=="__main__":
    main()
