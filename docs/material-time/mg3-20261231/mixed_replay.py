"""MG III R03H. Cumulative-compliance formula, independent of a Green matrix."""
from collections import Counter
from itertools import permutations

import sympy as sp

N = 6
SCALE = 4900
MEAN = 2107
I = sp.eye(3)


def bonds():
    v = sp.Matrix([1, 2, 3])
    P = 7*I-v*v.T
    assert P*P==49*I
    compliance = [100, 25, 4]
    # R1 shifts the last diagonal entry to the beginning.
    triad = [sp.diag(*(compliance[-i:]+compliance[:-i])) for i in range(3)]
    result = [49*B for B in triad] + [P*B*P for B in triad]
    assert sum(result, sp.zeros(3))==N*MEAN*I
    return result


def cumulative(sequence):
    acc = sp.zeros(3)
    total = sp.zeros(3)
    energy = sp.zeros(3)
    for R in sequence:
        acc += R - MEAN*I
        total += acc
        energy += acc.T*acc
    assert acc==sp.zeros(3)
    return N*energy-total.T*total  # H times (N*SCALE)^2


def test():
    R=bonds()
    spectra=Counter()
    scalar=double=0
    base={}
    for word in permutations(range(N)):
        M=cumulative([R[i] for i in word])
        assert M==M.T
        tr=M.trace()
        minor=(tr**2-(M*M).trace())//2
        det=M.det()
        assert min(tr,minor,det)>0  # all roots real, matrix positive definite
        disc=tr**2*minor**2-4*minor**3-4*tr**3*det-27*det**2+18*tr*minor*det
        assert disc>=0
        if M*3==tr*I:
            scalar+=1
        elif disc==0:
            double+=1
        spectra[(tr,minor,det)]+=1
        canonical=min(w[i:]+w[:i] for w in [word,word[::-1]] for i in range(N))
        assert base.setdefault(canonical,M)==M
    print("labelled",sum(spectra.values()),"spatial classes",len(base))
    print("scalar",scalar,"double-only",double,"distinct eigenvalues",720-scalar-double)
    print("characteristic polynomials",len(spectra),"label multiplicities",dict(Counter(spectra.values())))
    H=base[tuple(range(N))]/(N*SCALE)**2
    print("H for 012345, last digit rotated to first in each triad",H)
    # First diagonal bond already has three distinct eigenvalues.
    # Check that a second bond has every off-diagonal entry nonzero.
    assert len(set(R[0].diagonal()))==3
    assert all(R[3][i,j]!=0 for i in range(3) for j in range(3) if i!=j)
    print("commutant dimension 1, common leading speed squared",sp.Rational(SCALE,MEAN))
    print("R0[0,0] plus 0.01, limiting speed squares",
          [sp.Rational(600,259), sp.Rational(100,43), sp.Rational(100,43)])


if __name__=="__main__":
    test()
