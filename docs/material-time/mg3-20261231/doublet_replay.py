"""MG III R03H. Exact repeated-root test via a rational cell twist."""
from itertools import permutations
from collections import Counter
from math import comb

import sympy as sp

from mixed_replay import N, SCALE, bonds, cumulative

X,W,V = sp.symbols("X W V")
I = sp.eye(3)
r = sp.Rational(43,100)
scale = 49
tetra = (0,2,1,3,5,4)
R = [bonds()[i] for i in tetra]   # positive shift means first digit moves to end
K = [scale*SCALE*b.inv() for b in R]
assert all(v.is_Integer for b in K for v in b)


def raw_charpoly(word, zeta):
    # Non-unit boundary multiplier used solely for polynomial reconstruction.
    L = sp.zeros(3*N)
    for i, index in enumerate(word):
        j = (i+1) % N
        p = slice(3*i, 3*i+3)
        q = slice(3*j, 3*j+3)
        phase = sp.Integer(zeta if j==0 else 1)
        L[p,p] += K[index]
        L[q,q] += K[index]
        L[p,q] -= phase*K[index]
        L[q,p] -= K[index]/phase
    return L.charpoly(X).as_expr()


def reconstruct(word):
    grid=[(sp.Integer(z)+sp.Rational(1,z), raw_charpoly(word,z)) for z in (1,-1,2,-2)]
    expr=0
    for w,f in grid:
        expr+=f*sp.prod((W-v)/(w-v) for v,_ in grid if v!=w)
    P=sp.Poly(expr, X,W, domain=sp.QQ)
    assert sp.expand(P.as_expr().subs(W,sp.Rational(10,3))-raw_charpoly(word,3))==0
    assert P.degree(W)<=3 and P.degree(X)==3*N
    return P


def near_zero(P):
    # X = mu*t + V*t^2, W=2-t. Extract coefficients through t^8.
    mu = scale/(N*N*r)
    local=[sp.S.Zero for _ in range(9)]
    for (i,j), coeff in P.terms():
        for p in range(i+1):
            for q in range(j+1):
                order=i+p+q
                if order<len(local):
                    local[order]+=coeff*comb(i,p)*mu**(i-p)*V**p*comb(j,q)*2**(j-q)*(-1)**q
    assert all(sp.expand(x)==0 for x in local[:6])
    return local[6:]


def splitting(P,H):
    q0,q1,q2=near_zero(P)
    predicted=scale*((N*N-1)*I/(12*r)-H/r**3)/N**4
    qpoly=sp.Poly(q0,V)
    assert qpoly.monic()==sp.Poly(predicted.charpoly(V).as_expr(),V,domain=sp.QQ)
    repeated=sp.gcd(qpoly,qpoly.diff())
    assert repeated.degree()==1
    v=-repeated.nth(0)/repeated.nth(1)
    A=sp.diff(q0,V,2).subs(V,v)/2
    B=q1.subs(V,v)
    assert A!=0
    if B!=0:
        assert -B/A>0
        return 5, -4*B/A
    C=sp.diff(q1,V).subs(V,v)
    D=q2.subs(V,v)
    margin=(C*C-4*A*D)/(A*A)
    assert margin>=0
    return 6 if margin>0 else 0, margin


def skew(word, H):
    lap=2*sp.eye(N)
    shift=sp.zeros(N)
    for i in range(N):
        shift[i,(i+1)%N]=1
    lap-=shift+shift.T
    const=sp.ones(N)/N
    g=(lap+const).inv()-const
    Y=sp.Matrix.vstack(*(R[i]/SCALE for i in word))
    assert Y.T*sp.kronecker_product(g,I)*Y/N==H
    asym=Y.T*sp.kronecker_product(g*(shift-shift.T)*g,I)*Y/N
    double=next(k for k,v in H.eigenvals().items() if v==2)
    B=sp.Matrix.hstack(*(H-double*I).nullspace())
    projected=B.T*asym*B
    assert projected+projected.T==sp.zeros(2)
    return 4*projected.det()/(B.T*B).det()


def main():
    stats=Counter()
    for word in permutations(range(N)):
        if word[0]!=0 or word[1]>word[-1]:
            continue
        H=cumulative([R[i] for i in word])/(N*SCALE)**2
        if H.charpoly().discriminant()!=0:
            continue
        P=reconstruct(word)
        gcd=sp.gcd(P,P.diff(X))
        order,margin=splitting(P,H)
        from_skew=(scale/(r**3*N**5))**2*skew(word,H)
        assert from_skew==(margin if order==5 else 0)
        label="".join(map(str,word))
        if order==0:
            assert gcd.degree(X)==6 and gcd.degree(W)==1
            q=P.exquo(gcd*gcd)
            assert q.degree(X)==6 and q.degree(W)==1
            for f in [gcd,q]:
                assert f.eval(X,0).eval(W,2)==0
                assert f.diff(X).eval(X,0).eval(W,2)==-43727168545200
                assert f.diff(W).as_expr()==-138412872010000
            assert gcd.diff(X).diff(X).eval(X,0)!=q.diff(X).diff(X).eval(X,0)
        else:
            assert gcd.as_expr()==1 and order==5
        stats[(gcd.degree(X),order)]+=1
        print(label,"gcd",gcd.as_expr(),"split",order,"squared gap coefficient",margin,flush=True)
    assert stats=={(6,0):9,(0,5):3}
    print("counts",dict(stats))


if __name__=="__main__":
    main()
