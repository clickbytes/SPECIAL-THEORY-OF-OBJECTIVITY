"""Small symbolic checks of expected terminal and folded call counts."""
from fractions import Fraction as F
import itertools
from math import prod
from pathlib import Path
import sys
import mpmath as mp
sys.path.insert(0,str(Path(__file__).resolve().parent))
import project


def test_singleton_saving():
    # A virtual slot is a sequence of child indices. Only slots descended
    # exclusively through leads 0 and 1 belong to the terminal tree.
    for depth in (1,2,3,4):
        m=[7+5*i for i in range(depth)]
        totals=[0]*4
        for seq in itertools.product(*(range(v) for v in m)):
            slots=[(j,) for j in range(7)]
            counts={}
            for i in seq:
                key=slots[i]
                slots[i]=slots[-1]
                slots.pop()
                slots.extend(key+(j,) for j in range(6))
                for n in range(1,len(key)+1):
                    counts[key[:n]]=counts.get(key[:n],0)+1
            L=sum(s[0]==0 and max(s[1:],default=0)<=1 for s in slots)
            C=sum(s[0]==0 and max(s[1:],default=0)<=1 and count==1 for s,count in counts.items())
            def cost(s):
                if counts.get(s,0)<2:
                    return 1,0
                a,b=cost(s+(0,))
                c,d=cost(s+(1,))
                return 1+a+c,1+b+d
            calls,draws=cost((0,))
            assert calls==2*L-1-2*C and draws==L-1-C
            totals=[x+y for x,y in zip(totals,(L,C,calls,draws))]
        a,f=[prod(F(v+j,v) for v in m) for j in (1,-6)]
        singleton=(a-f)/7
        assert [F(total,prod(m)) for total in totals]==[a,singleton,2*a-1-2*singleton,a-1-singleton]


def test_gamma_ratios():
    with mp.workdps(55):
        for g in range(9,13):
            m=6**g
            for j in (-6,1,11):
                assert mp.almosteq(project.product(j,m+5)/project.product(j,m),
                                   mp.mpf(m+j)/m,rel_eps=mp.mpf('1e-49'))
