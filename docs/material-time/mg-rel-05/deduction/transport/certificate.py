"""Exact rational count of eigenvalues below a specified normalized gap threshold."""
from fractions import Fraction
from heapq import heapify, heappop, heappush
from itertools import combinations
from pathlib import Path
import hashlib
import json
import numpy as np

HERE = Path(__file__).resolve().parent
LAB = HERE.parents[1]


def inertia(edges, numerator, denominator):
    """Eliminate denominator*(D-A)-numerator*D by scalar congruence."""
    n = 1+int(np.max(edges))
    adj = [dict() for _ in range(n)]
    for u,v in edges.tolist():
        assert u!=v and v not in adj[u]
        adj[u][v] = adj[v][u] = Fraction(-denominator)
    diag = [(denominator-numerator)*len(d) for d in adj]
    assert all(diag)
    heap = [(len(d),i) for i,d in enumerate(adj)]
    heapify(heap)
    below = 0
    width = 0
    for _ in range(n):
        while True:
            k,v = heappop(heap)
            if adj[v] is not None and len(adj[v])==k:
                break
        pivot = diag[v]
        if pivot==0:
            raise ArithmeticError('zero pivot, no certificate')
        below += int(pivot<0)
        width = max(width,k)
        for i,j in combinations(adj[v],2):
            val = adj[i].get(j,0) - adj[v][i]*adj[v][j]/pivot
            if val:
                adj[i][j] = adj[j][i] = val
            else:
                adj[i].pop(j,None)
                adj[j].pop(i,None)
        for i,x in adj[v].items():
            diag[i] -= x*x/pivot
            del adj[i][v]
            heappush(heap,(len(adj[i]),i))
        adj[v] = None
    return dict(below=below,above=n-below,zero=0,max_neighbors=width)


def check():
    out = {}
    base = LAB/'recovery05'
    obs = {(r['g'],r['arm']):r for r in json.loads((base/'observations.json').read_text())
           if r['history']==12 and r['root']==1}
    with np.load(base/'snapshots.npz',allow_pickle=False) as archive:
        for g,num,den in ((3,3,1000),(4,3414,10**7),(5,37,10**6)):
            for kind in ('local','far','local_passive','far_passive'):
                key = f'h12_r1_g{g}_{kind}'
                edges = archive[key+'_edges']
                sha = hashlib.sha256(edges.tobytes()).hexdigest()
                assert sha==obs[g,kind]['edges_sha256']
                proof = inertia(edges,num,den)
                assert proof['below'] == (1 if kind.startswith('local') else 2)
                out[key] = dict(threshold=[num,den],edges_sha256=sha,**proof)
                print(key,proof,flush=True)
    return out


if __name__ == '__main__':
    HERE.joinpath('certificate.json').write_text(json.dumps(check(),indent=2)+'\n')
