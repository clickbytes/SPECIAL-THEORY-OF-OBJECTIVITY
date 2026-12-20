"""Small direct exact-rational and dense FP64 checks of Q's scalar inertia code."""
from collections import Counter
import itertools
from math import gcd
from pathlib import Path
import tempfile
import sys
import json
import numpy as np

HERE = Path(__file__).resolve().parent
Q = HERE.parents[1]/'Q/spectral-reduction'
sys.path.insert(0,str(Q))
from benchmark import Reducer


def expand(slots,bits):
    edges = [(0,1)]
    history = [np.array(edges)]
    for i,(p,y) in enumerate(zip(slots,bits,strict=True)):
        u,v = edges[p]
        edges[p] = edges[-1]
        edges.pop()
        x,z,w,t = range(2+4*i,6+4*i)
        edges.extend([(u,x),(x,z),(z,t),(x,w),(w,t),(t,v)] if y
                     else [(u,x),(x,v),(x,z),(z,w),(w,t),(t,z)])
        history.append(np.array(edges))
    return history


def matrices(edges):
    a = np.zeros((int(edges.max())+1,)*2,dtype=int)
    i,j = edges.T
    a[i,j] = a[j,i] = 1
    d = a.sum(axis=0)
    spectrum = np.linalg.eigvalsh(np.eye(len(d))-a/np.sqrt(d[:,None]*d))
    return a,d,spectrum


def exact(a,d,threshold):
    # Positive scaling preserves inertia. All updates use arbitrary precision integers.
    p,q = float(threshold).as_integer_ratio()
    b = [[(q-p)*int(d[i]) if i==j else -q*int(x)
          for j,x in enumerate(row)] for i,row in enumerate(a)]
    negative = 0
    while b:
        n = len(b)
        pivot = next((i for i in range(n) if b[i][i]),None)
        if pivot is None:
            pair = next(((i,j) for i in range(n) for j in range(i) if b[i][j]),None)
            if pair is None:
                return negative,n
            # e_i becomes e_i+e_j, producing a nonzero diagonal entry.
            i,j = pair
            b[i] = [x+y for x,y in zip(b[i],b[j])]
            for row in b:
                row[i] += row[j]
            pivot = i
        t = b[pivot][pivot]
        negative += int(t<0)
        sign = -1 if t<0 else 1
        z = [i for i in range(n) if i!=pivot]
        b = [[abs(t)*b[i][j]-sign*b[i][pivot]*b[pivot][j] for j in z] for i in z]
        common = gcd(*(x for row in b for x in row))
        if common>1:
            b = [[x//common for x in row] for row in b]
    return negative,0


def main(factory=Reducer):
    categories = Counter()
    grid = Counter()
    errors = []
    singular = []
    max_delta = 0.
    probes = []
    with tempfile.TemporaryDirectory() as tmp:
        reducer = factory(Q/'elimination.cpp',tmp)
        for bits in itertools.product((0,1),repeat=3):
            for j,k in itertools.product(range(6),range(11)):
                slots = (0,j,k)
                s = np.array(slots,np.int32)
                b = np.array(bits,np.uint8)
                history = expand(slots,bits)
                a,d,spectrum = matrices(history[-1])
                categories['graphs'] += 1
                categories['mixed'] += int(len(set(bits))==2)
                for threshold in np.arange(17)/8:
                    count,zero = exact(a,d,threshold)
                    assert count==int(np.sum(spectrum<threshold-1e-10))
                    assert zero==int(np.sum(abs(spectrum-threshold)<1e-10))
                    categories['thresholds'] += 1
                    categories['singular'] += int(zero>0)
                    categories['repeated'] += int(zero>1)
                    for cutoff in (0,1,2):
                        observed,pivot = reducer.count(s,b,cutoff,history[cutoff],threshold)
                        state = ('singular' if zero else 'regular')+'_'+('held' if observed is None else 'answered')
                        grid[state] += 1
                        if observed is not None and observed!=count:
                            errors.append(dict(bits=bits,slots=slots,cutoff=cutoff,threshold=threshold,
                                               expected=count,obtained=observed,nullity=zero,pivot=pivot))
                        if zero and observed is not None:
                            singular.append([bits,slots,cutoff,threshold,zero,observed])
                # Test strict endpoint counts for archived-style nonzero cutoff brackets.
                result = reducer.gap(s,b,1,history[1])
                assert exact(a,d,result['lower'])==(1,0)
                above,null = exact(a,d,result['upper'])
                assert above>=2 and not null
                rel = abs(result['gap']/spectrum[1]-1)
                max_delta = max(max_delta,float(rel))
                assert rel<1e-7
        # Rationally check representable values adjacent to singular and interior poles.
        for bits in [(0,),(1,),(0,1),(1,0),(1,0,1),(0,1,0)]:
            s = np.array([0]*len(bits),np.int32)
            b = np.array(bits,np.uint8)
            history = expand(s,b)
            a,d,spectrum = matrices(history[-1])
            inside = np.linalg.eigvalsh(np.eye(len(d)-2)-a[2:,2:]/np.sqrt(d[2:,None]*d[None,2:]))
            matched = Counter()
            bad = []
            for t in np.unique(np.r_[spectrum,inside,.5,1.,1.5]):
                for threshold in [np.nextafter(t,0.),t,np.nextafter(t,2.)]:
                    if not 0<threshold<2:
                        continue
                    expect,zero = exact(a,d,threshold)
                    obtained,pivot = reducer.count(s,b,0,history[0],threshold)
                    if obtained is None:
                        matched['ambiguous'] += 1
                    elif obtained==expect:
                        matched['correct'] += 1
                    else:
                        matched['wrong'] += 1
                        bad.append(dict(threshold=float(threshold),expect=expect,
                                        obtained=obtained,pivot=pivot,nullity=zero))
            probes.append(dict(bits=bits,slots=s.tolist(),counts=matched,mismatches=bad))
    print(json.dumps(dict(cases=categories,grid=grid,errors=errors,answered_singular=singular,
                          max_gap_delta=max_delta,near_poles=probes),indent=2))


if __name__=='__main__':
    main()
