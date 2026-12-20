"""Enumerate feasible binary local neighborhoods and maximal couplings exactly."""
from fractions import Fraction as F
from itertools import product


def test_all():
    values=set()
    for x,n in product((0,1),range(5)):
        for k in range(n+1):
            y=F(k,n) if n else F(x)
            p=F(1,2)*x+F(1,2)*(F(1,4)*(1-x)+F(3,4)*y)
            assert p==F(1+3*x,8)+F(3,8)*y
            values.add(p)
    for p,q in product(values,repeat=2):
        hit=min(1,q/p)
        miss=max(0,(q-p)/(1-p))
        assert p*hit+(1-p)*miss==q
        assert p*(1-hit)+(1-p)*miss==abs(p-q)
    return len(values)


if __name__=='__main__':
    print(test_all())
