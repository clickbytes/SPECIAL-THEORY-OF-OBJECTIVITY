"""MG III R03H. Hidden reflection relating two consecutive triads."""
from itertools import permutations, product

import sympy as sp

from doublet_replay import I, X, W, K, R, reconstruct, scale

P = sp.Matrix([[0,1,0],[0,0,1],[1,0,0]])
v = sp.Matrix([1,2,3])
O = I-v*v.T/7


def reflections():
    result=[]
    for offset in range(3):
        candidates=[]
        for signs in product([-1,1],repeat=3):
            J=O*(P**offset)*sp.diag(*signs)
            if J==J.T and J*J==I and J.trace()==1:
                assert (J-I).rank()==1
                for i in range(3):
                    assert J*R[i]*J==R[3+(i+offset)%3]
                    assert J*K[i]*J==K[3+(i+offset)%3]
                candidates.append((signs,J))
        assert len(candidates)==1
        signs,J=candidates[0]
        print("offset",offset,"signs",signs,"7J",7*J)
        result.append(J)
    return result


def two_halves(word):
    for start in range(6):
        w=word[start:]+word[:start]
        if set(w[:3])!={0,1,2}:
            continue
        delta={(j-3-i)%3 for i,j in zip(w[:3],w[3:])}
        if len(delta)==1:
            return w,delta.pop()
    return None


def half(w, lam):
    T=sp.eye(6)
    for i in w:
        comp=R[i]/4900
        T=sp.BlockMatrix([[I-lam*comp,comp],[-lam*I,I]]).as_explicit()*T
    return T


def check():
    Js=reflections()
    omega=sp.diag(I,I)
    omega[:3,:3]=sp.zeros(3)
    omega[3:,3:]=sp.zeros(3)
    omega[:3,3:]=I
    omega[3:,:3]=-I
    count=0
    for word in permutations(range(6)):
        if word[0]!=0 or word[1]>word[-1]:
            continue
        pair=two_halves(word)
        if pair is None:
            continue
        w,offset=pair
        count+=1
        J=sp.diag(Js[offset],Js[offset])
        # Exact transfer identity at a rational physical squared frequency.
        lam=sp.Rational(3,7)
        A=half(w[:3],lam)
        B=half(w[3:],lam)
        U=J*A
        assert B==J*A*J and B*A==U*U
        assert U.T*omega*U==omega
        tau=A.trace()/3
        assert U.trace()==tau
        # The remaining two reciprocal pairs have opposite traces.
        # Their common full-cell trace is obtained from tr(U^2).
        simple=tau*tau-2
        paired=((U*U).trace()-simple)/2
        D=reconstruct(word)
        G=sp.gcd(D,D.diff(X))
        F=D.exquo(G*G)
        assert G.degree(X)==F.degree(X)==6
        assert G.degree(W)==F.degree(W)==1
        assert F.eval(X,scale*lam).eval(W,simple)==0
        assert G.eval(X,scale*lam).eval(W,paired)==0
        print("".join(map(str,word)),"as","".join(map(str,w)),"offset",offset)
    assert count==9
    print("PASS nine two-triad classes and transfer versus full determinant")


if __name__=="__main__":
    check()
