"""Small deterministic checks only. No campaign observations or RNG."""
from collections import Counter
from fractions import Fraction
from itertools import product
import json
import math
from pathlib import Path
import sys

import numpy as np
from scipy.sparse.csgraph import shortest_path

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[2]))
from relational_growth_grammar import GADGETS, insert, sync


def cuts(edges, n):
    """Delete each edge individually and measure the smaller component."""
    links = [set() for _ in range(n)]
    for u,v in edges:
        links[u].add(v)
        links[v].add(u)
    out = []
    for u,v in edges:
        seen = {u}
        queue = [u]
        for x in queue:
            for y in links[x]:
                if y not in seen and {x,y}!={u,v}:
                    seen.add(y)
                    queue.append(y)
        out.append(0 if v in seen else min(len(seen),n-len(seen)))
    return out


def replace(edges, n, index, tag):
    shortened = list(edges)
    old = shortened[index]
    shortened[index] = shortened[-1]
    shortened.pop()
    patch, new_n = insert(old, GADGETS[tag][0], n)
    return shortened+patch,new_n


def check_counts():
    # Exhaust every ordered TD substitution of depth three starting from K2.
    level = [([(0,1)],2)]
    checks = Counter()
    for _ in range(3):
        following = []
        for edges,n in level:
            before = cuts(edges,n)
            for i,tag in product(range(len(edges)),'TD'):
                grown, nn = replace(edges,n,i,tag)
                following.append((grown,nn))
                actual = cuts(grown,nn)
                # Independent edge deletion compared with inherited bridge marks.
                old = before.copy()
                old[i] = old[-1]
                old.pop()
                assert all(a>=b and bool(a)==bool(b) for a,b in zip(actual,old))
                b = int(before[i]>0)
                inherited = [b,b,1,0,0,0] if tag=='T' else [b,0,0,0,0,b]
                assert list(map(bool,actual[-6:]))==inherited
                assert actual[-6]>=before[i]
                assert actual[-5 if tag=='T' else -1]>=before[i]
                if tag=='T':
                    assert actual[-4]==3
                assert sum(map(bool,actual)) == sum(map(bool,before))+b+int(tag=='T')
                checks[f'{tag}_parent_bridge_{b}']+=1
        level = following
    return dict(checks)


def example():
    out = {}
    for j in (6,8):
        edges,n = [(0,1)],2
        for slot in (0,3,j):
            edges,n = replace(edges,n,slot,'T')
        out[str(j)] = dict(edges=edges, sizes=cuts(edges,n))
    assert out['6']['sizes']==[1,1,3,0,0,0,0,3,0,0,0,0,3,0,0,0]
    assert out['8']['sizes']==[1,1,3,0,0,0,0,7,0,0,0,0,3,0,0,0]
    return out


def homogeneous(word):
    edges,n = [(0,1)],2
    for bit in word:
        edges,n = sync(edges,n,GADGETS[bit][0])
    t,d = word.count('T'),word.count('D')
    length = 2**t*4**d
    resistance = 2**t*3**d
    assert n==2+4*((6**len(word)-1)//5)
    a = np.zeros((n,n))
    for u,v in edges:
        a[u,v]=a[v,u]=1
    degree = a.sum(axis=1)
    assert Counter(degree)=={1:2,2:(n-2)//2,3:(n-2)//2}
    dist = shortest_path(a,directed=False,unweighted=True)
    assert dist[0,1]==length and length<=dist.max()<=10*length
    lap = np.diag(degree)-a
    ids = np.arange(n)!=1
    current = np.zeros(n-1)
    current[0]=1
    solved = np.linalg.solve(lap[ids][:,ids],current)[0]
    assert abs(solved/resistance-1)<1e-10
    normalized = lap/np.sqrt(np.outer(degree,degree))
    gap = np.linalg.eigvalsh(normalized)[1]
    scaled = gap*len(edges)*resistance
    assert 1/72 <= scaled <= 144
    return dict(word=word,n=n,m=len(edges),length=length,resistance=resistance,
                diameter=int(dist.max()),gap=float(gap),scaled_gap=float(scaled))


def paired():
    ex = example()
    a,b = [x['edges'] for x in ex.values()]
    # The equal-count example also has identical bridge masks. Permute slots
    # only in this algebraic control so both disagreement colors are present.
    b = b[2:]+b[:2]
    def colors(u,v,n):
        return Counter((int(i>0)-int(j>0)) for i,j in zip(cuts(u,n),cuts(v,n)))
    start = colors(a,b,14)
    assert start[1]==start[-1]>0
    pair_counts = Counter()
    for i,tag in product(range(len(a)),'TD'):
        x,n = replace(a,14,i,tag)
        y,_ = replace(b,14,i,tag)
        after = colors(x,y,n)
        da = after[1]-start[1]
        db = after[-1]-start[-1]
        pair_counts[da-db]+=1
        assert (da,db) in ((1,0),(0,1),(0,0))
    assert all(pair_counts[k]==2*start[k] for k in (-1,0,1))
    ratio = Fraction(1)
    values = {}
    for m in range(216,7776,5):
        ratio *= Fraction(m+1,m+5)
        if m+5 in (1296,7776):
            values[m+5] = float(ratio)
    return dict(disagreement={str(k):v for k,v in sorted(start.items())},
                signed_increment_frequencies={str(k):v for k,v in sorted(pair_counts.items())},
                expected_relative_fraction=values)


if __name__=='__main__':
    result = dict(ordered_checks=check_counts(),cut_example=example(),
                  paired=paired(),synchronous=[homogeneous(''.join(bits))
                    for g in range(1,5) for bits in product('TD',repeat=g)])
    print(json.dumps(result,indent=2,allow_nan=False))
