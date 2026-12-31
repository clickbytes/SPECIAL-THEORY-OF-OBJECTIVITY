"""MG III n=18 first order-four witness, follow-up using exact cut positions."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import prod
from sympy import factor, symbols
from mpmath import mp
from bands_replay import WORDS, twisted

def formal(word, degree):
    n=len(word)
    terms=Counter()
    for cut in combinations(range(n), degree):
        lengths=[r-l for l,r in zip(cut,cut[1:]+(cut[0]+n,))]
        terms[tuple(sorted(word[i] for i in cut))]+=prod(lengths)
    return terms

def coefficient(terms, variables):
    return sum(weight*prod(variables[int(i)] for i in key)
               for key,weight in terms.items())

def run():
    a,b,c = WORDS[-1]
    if b!=a[9:]+a[:9] or c!=c[:9]*2:
        raise ArithmeticError("expected rotation and period")
    vars=symbols("x y z")
    values=(Q(1),Q(1,4),Q(1,25))
    for k in range(1,5):
        row_a,row_c = formal(a,k), formal(c,k)
        poly=factor((-1)**k*(coefficient(row_c,vars)-coefficient(row_a,vars)))
        delta=(-1)**k*(coefficient(row_c,values)-coefficient(row_a,values))
        print("degree",k,"C-A",poly,"numerical rational",delta)
        if k<4 and delta or k==4 and not delta:
            raise ArithmeticError(k)
    denom=coefficient(formal(a,1),values)
    expected=delta/(2*denom**4)
    print("linear magnitude",denom,"relative speed asymptote per radian^6",expected)
    mp.dps=100
    target=mp.mpf(expected.numerator)/expected.denominator
    previous=mp.inf
    for theta in map(mp.mpf,("1","0.1","0.01","0.001","0.0001")):
        eig=[mp.eighe(twisted([(1,4,25)[int(x)] for x in word],theta),
                      eigvals_only=True)[0] for word in (a,c)]
        rel=mp.sqrt(eig[1]/eig[0])-1
        error=abs(rel/theta**6/target-1)
        print("theta",mp.nstr(theta,5),"C/A-1",mp.nstr(rel,17),
              "relative asymptotic error",mp.nstr(error,8))
        if error>=previous:
            raise ArithmeticError(error)
        previous=error

if __name__=="__main__":
    run()
