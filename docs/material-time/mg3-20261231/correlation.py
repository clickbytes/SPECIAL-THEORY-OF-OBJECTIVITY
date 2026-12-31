"""Exploratory exact crossover audit from one-dimensional sign strings."""
from sympy import symbols, Poly, Rational as R, factor
r=symbols('r')
def variance(txt):
    s=[1 if c=='+' else -1 for c in txt]
    n=len(s)
    return 4*R(1,n*n)*(n+2*sum(r**k*sum(a*b for a,b in zip(s,s[k:])) for k in range(1,n)))
p=Poly(variance('-+-++-++----+++-')-variance('--++++-+-+----+-+-++++--'),r)
print(factor(p.as_expr()))
print('16 minus 24 at 0, ±1',p(0),p(1),p(-1))
print('root isolation')
for (a,b),m in p.intervals(eps=R(1,10**14)):
    if a>=-1 and b<=1:
        print(a,b,m,float((a+b)/2))
