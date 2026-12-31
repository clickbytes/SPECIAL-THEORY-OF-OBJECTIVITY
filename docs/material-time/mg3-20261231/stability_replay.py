"""MG III R05C. Decimal check of envelope minima and directional witness."""
from decimal import Decimal as D, localcontext
import json
from pathlib import Path
import sys


def minimize(A,b,d):
    k=0
    term=A
    while term*(1-b)>d:
        term*=b
        k+=1
    return k,term+k*d


def excess(a,x,y,eps):
    # Solve E_a(P) = sup_t [S_a(P + t e_y) - t^2/(4 eps)] by bracketing
    # the derivative on [-2 eps, 2 eps]. Its sign is strictly decreasing.
    shell=lambda t:(a*a+x*x+(y+t)**2).sqrt()
    if not y:
        return D(0)
    lo,hi=-2*eps,2*eps
    for _ in range(220):
        t=(lo+hi)/2
        if (y+t)/shell(t)>t/(2*eps):
            lo=t
        else:
            hi=t
    assert y*t>0
    assert a/shell(t)<a/shell(0)
    return shell(t)-t*t/(4*eps)-shell(0)


def verify(rows):
    m=R=D(3)
    eps=D("0.000001")
    g=(m*m+R*R).sqrt()-m
    for record in rows["bounds"]:
        gap=D(record["gap"])
        M=m+gap
        rho=((R*R+m*m).sqrt()+m)/((R*R+M*M).sqrt()+M)
        q=1/(1+gap/10)
        values=(("upper",R,m/M),("lower",g,rho),("lower_curved",R*R/(2*m),q*q))
        for key,A,b in values:
            n,limit=minimize(A,b,2*eps)
            expected=record[key]
            assert n==expected[0] and abs(limit-expected[1])<D("1e-16")
        print("PASS gap",gap,"three envelope minima by iteration")
    n=0
    for row in rows["examples"]:
        e=D(row["e"])
        x,y=map(D,row["P"])
        a=excess(m,x,y,e)
        b=excess(m+1,x,y,e)
        assert not y or 0<b<a<e
        for label,result in [("light",a),("heavy",b),("gap_error",b-a)]:
            assert abs(result-D(row[label]))<D("1e-16")
        n+=1
    print("PASS directional examples",n,"including strict negative gap off axis")


if __name__=="__main__":
    path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("stability.json")
    with localcontext() as context:
        context.prec=75
        verify(json.loads(path.read_text(),parse_float=D))
