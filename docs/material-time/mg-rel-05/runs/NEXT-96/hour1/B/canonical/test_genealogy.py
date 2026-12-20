"""Exhaustive mixed histories and independent exact probability enumeration."""
from fractions import Fraction as F
from collections import Counter
import itertools
from math import factorial,prod
import sys
import numpy as np
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import genealogy as g
sys.path.insert(0,str(g.B/'B3'))
from independent import solve,expand

SHORT=[(0,1),(1,2),(2,0),(3,4),(4,5),(5,3),(0,3)]
LONG=SHORT.copy()
LONG[2],LONG[5]=(2,3),(5,0)
PAIR=g.prepare(SHORT,LONG)


def forward(slots,tags):
    result=[]
    for base in (SHORT,LONG):
        edges=base.copy()
        n=6
        for i,y in zip(slots,tags):
            a,b=edges[i]
            edges[i]=edges[-1]
            edges.pop()
            edges.extend(expand(a,b,n,y))
            n+=4
        result.append(solve(edges,n))
    return tuple(b-a for a,b in zip(*result))


def relabel(slots,tags):
    perm=list(range(7))
    out=[]
    for i,y in zip(slots,tags):
        j=perm[i]
        out.append(j)
        last=len(perm)-1
        perm[i]=perm[-1]
        perm.pop()
        perm=[j if q==last else q for q in perm]
        perm.extend(last+k for k in ((0,2,3,4,5,1) if y else range(6)))
        assert sorted(perm)==list(range(last+6))
    return tuple(out)


def words():
    return itertools.product(range(7),range(12),range(17))


def test_permutations():
    reference={s:forward(s,[0]*3) for s in words()}
    for tags in itertools.product((0,1),repeat=3):
        mapped=set()
        for seq in words():
            virtual=relabel(seq,tags)
            assert reference[virtual]==forward(seq,tags)
            mapped.add(virtual)
        assert len(mapped)==len(reference)
    assert sum(forward(s,[0,0])[0]!=forward(s,[1,1])[0]
               for s in itertools.product(range(7),range(12)))==2


def allocations(n,weights):
    # Direct urn path sum for comparison with the closed formula.
    law=Counter()
    for path in itertools.product(range(len(weights)),repeat=n):
        counts=[0]*len(weights)
        p=F(1)
        for t,i in enumerate(path):
            p*=F(weights[i]+5*counts[i],sum(weights)+5*t)
            counts[i]+=1
        law[tuple(counts)]+=p
    for c,p in law.items():
        formula=F(factorial(n),prod(map(factorial,c)))
        formula*=F(prod(w+5*j for w,k in zip(weights,c) for j in range(k)),
                   prod(sum(weights)+5*j for j in range(n)))
        assert p==formula
        yield c,p


def possibilities(n):
    if n==0:
        yield (1,0,0),F(1)
        return
    for (l,r,_),p in allocations(n-1,(1,1,4)):
        for a,x in possibilities(l):
            for b,y in possibilities(r):
                yield g.join(n,a,b,r),p*x*y


def test_exact_law():
    expected=Counter(forward(s,[0]*3) for s in words())
    assert PAIR[1]==[6]
    actual=Counter()
    for counts,p in allocations(3,(1,)*7):
        for node,q in possibilities(counts[6]):
            actual[g.contrast(PAIR,counts,{6:node},22)]+=p*q
    assert actual=={k:F(v,7*12*17) for k,v in expected.items()}
    mb=sum(b*p for (b,s),p in actual.items())
    ms=sum(s*p for (b,s),p in actual.items())
    vb=sum((b-mb)**2*p for (b,s),p in actual.items())
    a,c,z=[prod(F(m+j,m) for m in (7,12,17)) for j in (1,2,11)]
    assert mb==-a and vb==2*c-a*a-a
    assert ms==-(7*7+15)*z-45*mb


def test_initial():
    for g0 in (0,1,2):
        assert g.terminal(g0,lambda n:(0,0,n))==((2,10*g0,100*g0*g0) if g0 else (1,0,0))
