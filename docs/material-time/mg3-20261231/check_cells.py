"""Independent exact checks and direct finite-cell Bloch calculation."""
import itertools as it
import math
from pathlib import Path
from collections import Counter
import numpy as np
import sympy as sy

R = (100, 25, 4)
words = ['001122','122001','210210'], ['001120212','220012101','112201020']


def coeff(s, j, r=R):
    # Expansion by the positions where a transfer contributes the upper shear.
    n = len(s)
    terms = 0
    for ix in it.combinations(range(n), j):
        gaps = [b-a for a,b in zip(ix,ix[1:]+(ix[0]+n,))]
        terms += math.prod(gaps)*math.prod(r[int(s[a])] for a in ix)
    return (-1)**j*terms


def polynomial(s):
    return [2]+[coeff(s,j) for j in range(1,len(s)+1)]


def speed(s):
    return math.sqrt(100*len(s)/sum(R[int(v)] for v in s))


def direct(s, phase):
    n = len(s)
    edges = np.eye(n, dtype=complex) - np.roll(np.eye(n), -1, axis=0)
    edges[-1,0] = -np.exp(1j*phase)
    h = edges.conj().T @ np.diag([100/R[int(v)] for v in s]) @ edges
    e = np.linalg.eigvalsh(h)
    assert e[0] > 0
    return e


def classify(rows):
    for j in range(2,len(rows[0])):
        if len(set(p[j] for p in rows)) > 1:
            return j
    return 0


def small(n):
    perm = list(it.permutations("012"))
    c = Counter()
    for b in it.product(perm, repeat=n):
        w = [''.join(row) for row in zip(*b)]
        if all(all(s.count(a)==n//3 for a in '012') for s in w):
            c[classify([polynomial(s) for s in w])] += 1
    return c


def counts():
    for path in ('cells.txt','extra.txt'):
        data = Path(path).read_text().splitlines()
        assert data
        for line in data:
            t = line.split()
            if t[0]=='n':
                n, count = int(t[1]), int(t[-1])
                m = n//3
                assert count == math.factorial(n)*sum(math.comb(m,k)**3 for k in range(m+1))//math.factorial(m)**3
                seen = {}
            elif t[0]=='unrelated':
                assert sum(seen.values()) == count
                if n<=6:
                    assert small(n)==seen
                    print('full enumeration', n, seen)
                if int(t[1])==0:
                    continue
                assert len(t)==5
                t = ['equal','0',*t[1:]]
            if t[0] in ('equal','first'):
                if int(t[1]) not in seen:
                    seen[int(t[1])] = int(t[2])
                w=t[-3:]
                assert all(sorted(x)==list('012') for x in zip(*w))
                assert all(abs(speed(s)-10/math.sqrt(43))<1e-14 for s in w)
                # Independent matrix trace over integer evaluation points.
                vals = []
                for s in w:
                    f = [2]
                    for z in range(1,n+1):
                        a,b,c,d=1,0,0,1
                        for l in s:
                            c,d=c-z*a,d-z*b
                            a,b=a+R[int(l)]*c,b+R[int(l)]*d
                        f.append(a+d)
                    vals.append(f)
                j=int(t[1])
                if j==0:
                    assert vals[0]==vals[1]==vals[2]
                else:
                    for k in range(1,j+1):
                        assert (len({coeff(s,k) for s in w})>1)==(k==j)


def main():
    counts()
    a,b,c = sy.symbols("a b c")
    for w in words:
        print("cell", w)
        pp = [polynomial(s) for s in w]
        print("traces",pp)
        j = classify(pp)
        print("first split", j)
        for k in (2,3):
            terms = [coeff(s,k,(a,b,c)) for s in w]
            print("differences", k, [sy.factor(x-terms[0]) for x in terms[1:]])
        for s in w:
            assert polynomial(s[::-1])==polynomial(s[1:]+s[0])==polynomial(s)
            assert abs(speed(s+s)-speed(s))<1.e-14
            assert np.polynomial.polynomial.polymul(polynomial(s),polynomial(s)).shape[0]==2*len(s)+1
            r = [0]*(2*len(s)+1)
            for x,v in enumerate(polynomial(s)):
                for y,u in enumerate(polynomial(s)):
                    r[x+y]+=u*v
            r[0]-=2
            # Verify T(2n)=T(n)^2-2 at enough points for an identity.
            for z in range(2*len(s)+1):
                mat=sy.eye(2)
                for l in s+s:
                    h=R[int(l)]
                    mat=sy.Matrix([[1-h*z,h],[-z,1]])*mat
                assert mat.trace()==sum(v*z**x for x,v in enumerate(r))
        for phase in (.1, 1.):
            e = [direct(s,phase) for s in w]
            residual=max(abs(np.polynomial.polynomial.polyval(es[0]/100,p)-2*np.cos(phase)) for p,es in zip(pp,e))
            assert residual < 1e-8
            print("phase",phase, "omega", [float(np.sqrt(v[0])) for v in e], "residual",float(residual))
            print("all-band max difference in omega^2 vs A", [float(np.max(abs(v-e[0]))) for v in e])
        changed=[w[1][0]+w[0][1:],w[0][0]+w[1][1:],w[2]]
        print("one link exchanged", [speed(s) for s in changed])
        assert len(set(speed(s) for s in changed))==3
        alt = [coeff(s,2,(81,9,1)) for s in w]
        print("altered resistance 81,9,1",alt)
    assert [speed(v*6) for v in "012"]==[1,2,5]


if __name__=="__main__":
    main()
