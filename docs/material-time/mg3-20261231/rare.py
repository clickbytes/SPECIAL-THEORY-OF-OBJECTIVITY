"""MG III finite census checks. Exact polynomial arithmetic in three link types."""
from itertools import combinations
from collections import Counter
import sympy as s
import pathlib

a,b,c,z=s.symbols("a b c z")
v=(a,b,c)


def coeffs(w,k):
    total=Counter()
    n=len(w)
    for indices in combinations(range(n),k):
        key=tuple(sorted(w[i] for i in indices))
        prod=1
        for i,j in zip(indices, indices[1:]+(indices[0]+n,)):
            prod*=j-i
        total[key]+=(-1)**k*prod
    return sum(value*s.prod(v[int(i)] for i in key) for key,value in total.items())


def expand(w):
    # Polynomials in z with coefficients in Z[a,b,c].
    R=s.ZZ.poly_ring(a,b,c,z)
    A,B,C,X=R.gens
    u,f,h,j=R.one,R.zero,R.zero,R.one
    for ch in w:
        r=[A,B,C][int(ch)]
        f=f-X*u
        j=j-X*h
        u=u+r*f
        h=h+r*j
    return R.to_sympy(u+j)


def read(path):
    out={}
    for line in pathlib.Path(path).read_text().splitlines():
        p=line.split()
        if p[0]=='n':
            n=int(p[1]);out[n]={'total':int(p[-1]),'words':int(p[3]),'orbits':int(p[5])}
        elif p[0] in ('coefficient','first','equal'):
            out[n][int(p[1])]=int(p[2])
        elif p[0]=='unrelated':
            out[n]['unrelated']=int(p[1])
    return out


def runs():
    scan=read("cells.txt")|read("extra.txt")
    assert scan==read("collision.txt")
    print("counts agree",list(scan))
    for n,r in scan.items():
        assert sum(v for k,v in r.items() if isinstance(k,int))==r['total']
    orbits=[x.split() for x in open("collision.txt") if x.startswith("orbit 4 ")]
    assert sum(int(x[2]) for x in orbits)==540
    for index,row in enumerate(orbits,1):
        w=row[-3:]
        assert all(sorted(t)==list('012') for t in zip(*w))
        p=[expand(x) for x in w]
        print("orbit",index,"weight",row[2])
        for k in range(1,5):
            direct=[coeffs(x,k) for x in w]
            assert direct==[t.coeff(z,k) for t in p]
            diffs=[s.factor(t-direct[0]) for t in direct[1:]]
            if k<=3:
                print("order",k,"differences",diffs)
            else:
                print("fourth order",diffs)
            assert (len({x.subs({a:100,b:25,c:4}) for x in direct})>1)==(k==4)
        print("equal pairs",[(i,j) for i,j in combinations(range(3),2) if p[i]==p[j]])
    sample=[x.split()[-3:] for x in open("extra.txt") if x.startswith("first 4")][0]
    p,q,r=[expand(x) for x in sample]
    assert p==q
    delta=s.expand(r-p)
    h=5*a*a+7*a*b-5*a*c+5*b*b-5*b*c-7*c*c
    assert s.expand(delta.coeff(z,4)-4*h**2)==0
    print("polynomial degree and multiplicity in z",s.degree(delta,z),
          min(k[0] for k in s.Poly(delta,z).monoms()))
    print("factor degrees and powers",[(s.degree(f,z),m) for f,m in s.factor_list(delta,z,a,b,c)[1]])
    for method in ["links","tile"]:
        for mult in [2,3]:
            rows=[w*mult if method=='tile' else ''.join(c*mult for c in w) for w in sample]
            # Exact integer evaluation for the specified resistance tuple.
            polys=[numeric(x) for x in rows]
            k=next(i for i in range(len(rows[0])+1) if len({x[i] for x in polys})>1)
            print(method,mult,"order",k,"delta",polys[2][k]-polys[0][k],"slope",polys[0][1])


def numeric(w):
    n=len(w)
    out=[0]*(n+1)
    for col in (0,1):
        f=[col]+[0]*n
        x=[1-col]+[0]*n
        for i in w:
            f=[f[0]]+[t-u for t,u in zip(f[1:],x)]
            x=[u+(100,25,4)[int(i)]*t for u,t in zip(x,f)]
        out=[p+q for p,q in zip(out,x if col==0 else f)]
    return out


if __name__=="__main__":
    runs()
