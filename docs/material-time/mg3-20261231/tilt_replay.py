"""MG III R03H. Exact dependence of the acoustic discriminant on v=(1,2,s)."""
from collections import Counter
from itertools import permutations
from functools import lru_cache
import sympy as sp

s = sp.Symbol("s", real=True)
n = 6
words = [w for w in permutations(range(n)) if w[0]==0 and w[1]<w[-1]]
assert len(words)==60


def diagonal(rows, scalar):
    return [scalar*sp.diag(*(rows[i:]+rows[:i])) for i in range(3)]


def scaled_bonds(value):
    """Integer numerator of compliance fluctuations, denominator 100*(5+s^2)^2."""
    D=5+value**2
    v=sp.Matrix([1,2,value])
    P=D*sp.eye(3)-2*v*v.T
    assert P*P==D**2*sp.eye(3)
    triad=diagonal([57,-18,-39],sp.S.One)
    return [D**2*r for r in triad] + [P*r*P for r in triad]


def matrix_rows(value):
    # For zero-sum deviations, G_ij = constant - d(n-d)/(2n).
    # All bond squares have equal total over ring positions.
    A=scaled_bonds(value)
    pairs={(i,j): A[i]*A[j]+A[j]*A[i] for i in range(n) for j in range(i+1,n)}
    table=[]
    for word in words:
        positions={w:i for i,w in enumerate(word)}
        H=sp.zeros(3)
        for (i,j),M in pairs.items():
            d=abs(positions[i]-positions[j])
            H-=d*(n-d)*M
        # H is the physical matrix times 2 n^2 [100(5+s²)^2]^2.
        table.append(H)
    return table


def discr(M):
    tr=M.trace()
    minor=(tr**2-(M*M).trace())/2
    det=M.det()
    return tr**2*minor**2-4*minor**3-4*tr**3*det-27*det**2+18*tr*minor*det


def interpolate(values):
    # Newton forward differences at consecutive integers 0,...,48.
    result=sp.S.Zero
    coeff=sp.S.One
    for i in range(len(values)):
        result+=coeff*values[0]
        values=[b-a for a,b in zip(values,values[1:])]
        coeff=sp.expand(coeff*(s-i)/(i+1))
    return sp.Poly(result,s,domain=sp.ZZ)


@lru_cache(maxsize=None)
def real_roots(expr):
    return sp.Poly(expr,s).intervals(eps=sp.Rational(1,10**12))


def nonscalar(indices):
    # The five traceless coordinates have degree <= 8 after scaling.
    tables=[matrix_rows(j) for j in range(9)]
    for i in indices:
        columns=[]
        for table in tables:
            H=table[i]
            columns.append((H[0,0]-H[1,1],H[0,0]-H[2,2],H[0,1],H[0,2],H[1,2]))
        g=sp.gcd_list([interpolate(list(values)).as_expr() for values in zip(*columns)])
        print("scalar-test gcd","".join(map(str,words[i])),sp.factor(g))
        assert not real_roots(g)


def compute():
    samples=[[discr(H) for H in matrix_rows(j)] for j in range(49)]
    nearby=sp.Rational(301,100)
    held=[discr(H) for H in matrix_rows(nearby)]
    old=[discr(H) for H in matrix_rows(3)]
    classes=Counter()
    exceptions=set()
    identical=[]
    for word,values,test,start in zip(words,zip(*samples),held,old):
        P=interpolate(list(values))
        assert P.eval(nearby)==test and P.eval(3)==start
        assert test>=0 and start>=0
        label="".join(map(str,word))
        if P.is_zero:
            print(label,"identical tie")
            identical.append(words.index(word))
            classes["identical"]+=1
            continue
        order=0
        for f,e in P.factor_list()[1]:
            if f.eval(3)==0:
                order=e
            if real_roots(f.as_expr()):
                exceptions.add(f.as_expr())
        classes[order]+=1
        if order:
            print(label,"discriminant order",order,"at s=3")
    print("counts",dict(classes))
    assert classes=={"identical":3,0:48,2:9}
    assert [words[i] for i in identical]==[tuple(map(int,w)) for w in ["012345","015342","021354"]]
    assert sum(x==0 for x in held)==3
    nonscalar(identical)
    print("301/100: exactly 3 repeated eigenvalue classes")
    print("real-root factors",len(exceptions))
    for f in sorted(exceptions,key=str):
        roots=real_roots(f)
        for (lo,hi), mult in roots:
            assert hi<sp.Rational(241,100) or lo>sp.Rational(303,100) or lo==hi==3
        print(f,[(str(l) if l==h else str(sp.N((l+h)/2,12))) for (l,h),_ in roots])


    print("PASS [2.41, 3.03] excluding s=3: only the three protected classes have a repeated H eigenvalue")

if __name__=="__main__":
    compute()
