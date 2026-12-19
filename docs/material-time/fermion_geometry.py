"""Frozen fixed-family spinless hopping screen; no ensemble-selection claim."""
import hashlib
import itertools
import json
import math
from pathlib import Path
import platform

import numpy as np
import scipy
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import shortest_path
from scipy.special import expit

BETAS = [0, .01, .025, .05, .1, .25, .5, 1, 2, 4, 8]
SEEDS = [21, 22, 23]


def canonical_edges(edges):
    return sorted({tuple(sorted(edge)) for edge in edges})


def honeycomb(x, y):
    half = x * y
    def index(a, b):
        return (a % x) * y + b % y
    return canonical_edges((index(a, b), half + index(a + da, b + db))
                           for a in range(x) for b in range(y)
                           for da, db in [(0, 0), (-1, 0), (0, -1)])


def block_ring(n):
    blocks = n // 18
    half = n // 2
    edges = [(9 * k + i, half + 9 * k + (i + s) % 9)
             for k in range(blocks) for i in range(9) for s in [0, 1, 3]
             if i != 0 or s != 0]
    edges.extend((9 * k, half + 9 * ((k + 1) % blocks)) for k in range(blocks))
    return canonical_edges(edges)


def neighbors(n, edges):
    adj = [set() for _ in range(n)]
    for i, j in edges:
        adj[i].add(j)
        adj[j].add(i)
    return adj


def connected(adj):
    seen = {0}
    todo = [0]
    while todo:
        node = todo.pop()
        for new in adj[node] - seen:
            seen.add(new)
            todo.append(new)
    return len(seen) == len(adj)


def validate_cubic(n, edges):
    half = n // 2
    if len(edges) != 3 * half or len(set(edges)) != len(edges):
        return False
    if any(not (0 <= i < half <= j < n) for i, j in edges):
        return False
    adj = neighbors(n, edges)
    if any(len(ns) != 3 for ns in adj) or not connected(adj):
        return False
    pairs = set()
    for i in range(half):
        for pair in itertools.combinations(sorted(adj[i]), 2):
            if pair in pairs:
                return False
            pairs.add(pair)
    return True


def random_cubic(n, seed):
    half = n // 2
    left = np.repeat(np.arange(half), 3)
    right = np.repeat(np.arange(half, n), 3)
    rng = np.random.default_rng(seed)
    for trial in range(1, 10001):
        edges = sorted(zip(map(int, left), map(int, rng.permutation(right))))
        if validate_cubic(n, edges):
            return edges, trial
    raise RuntimeError(f'No valid random cubic graph for N={n}, seed={seed}')


def six_cycles(adj):
    # The smallest vertex fixes the start. Reversed walks count the same cycle twice.
    count = 0
    def traverse(start, path):
        if len(path) == 6:
            return int(start in adj[path[-1]])
        return sum(traverse(start, path + [node]) for node in sorted(adj[path[-1]])
                   if node > start and node not in path)
    for start in range(len(adj)):
        count += traverse(start, [start])
    assert count % 2 == 0
    return count // 2


def canonical_trace(energies, beta):
    half = len(energies) // 2
    coefficients = np.full(half + 1, -np.inf)
    coefficients[0] = 0.0
    for energy in energies:
        coefficients[1:] = np.logaddexp(coefficients[1:], coefficients[:-1] - beta * energy)
    return float(coefficients[-1])


def matter(energies):
    n = len(energies)
    moments = {f'm{j}': float(np.sum(energies ** j)) for j in [2, 4, 6]}
    rows = []
    for beta in BETAS:
        gc = float(np.logaddexp(0, -beta * energies).sum())
        can = canonical_trace(energies, beta)
        occupation = float(expit(-beta * energies).sum())
        row = dict(beta=beta, logZ_GC=gc, logZ_canonical=can,
                   gc_per_vertex=gc / n, canonical_per_vertex=can / n,
                   mean_particles_GC=occupation)
        if beta <= .1:
            approximation = (n * math.log(2) + beta**2 * moments['m2']/8
                             - beta**4 * moments['m4']/192 + beta**6 * moments['m6']/2880)
            row['high_T_remainder_per_vertex'] = (gc - approximation) / n
        rows.append(row)
    assert abs(rows[0]['logZ_GC'] - n * math.log(2)) <= 1e-8
    assert abs(rows[0]['logZ_canonical'] - math.log(math.comb(n, n//2))) <= 1e-8
    return dict(moments=moments, ground_energy_half_filling=float(np.sort(energies)[:n//2].sum()), rows=rows)


def geometry(n, adj, eigenvalues, eigenvectors, degree):
    adjacency = np.zeros((n, n), dtype=np.int8)
    for i, ns in enumerate(adj):
        adjacency[i, list(ns)] = 1
    distances = shortest_path(csr_matrix(adjacency), directed=False, unweighted=True)
    assert np.isfinite(distances).all()
    # eigh(A) ascending; Laplacian λ=1−a/k ascending after reversing.
    lap = np.maximum(0, 1-eigenvalues[::-1]/degree)
    vectors = eigenvectors[:, ::-1]
    gap = lap[1]
    mask = np.abs(lap-gap) <= 1e-8
    rank = int(mask.sum())
    participation = float(np.sum((np.sum(vectors[:, mask]**2, axis=1)/rank)**2))
    fiedler = vectors[:, 1]
    sweep_values = []
    for direction in (1, -1):
        order = np.argsort(direction*fiedler, kind='stable')
        visited = set()
        cut = 0
        for i, vertex in enumerate(order[:-1], start=1):
            vertex = int(vertex)
            cut += degree-2*len(adj[vertex] & visited)
            visited.add(vertex)
            sweep_values.append(cut/(degree*min(i, n-i)))
    x = np.arange(-4, 16.001, .125)
    t = 2**x
    heat = np.exp(-t[:, None]*lap)
    returns = heat.mean(axis=1)
    ds = 2*t*(heat@lap)/heat.sum(axis=1)
    slope = np.gradient(np.log(np.maximum(ds, np.finfo(float).tiny)), np.log(t))
    valid = (ds >= .8) & (np.abs(slope) <= .15) & (returns >= 10/n)
    intervals = np.split(np.flatnonzero(valid), np.flatnonzero(np.diff(np.flatnonzero(valid)) > 1)+1)
    best = max(intervals, key=len)
    median = float(np.median(ds[best])) if len(best) else None
    plateau = float(x[best[-1]]-x[best[0]]) if len(best) else 0.
    diameter = int(distances.max())
    return dict(diameter=diameter, mean_distance=float(distances.sum()/n/(n-1)),
                mean_ball_volumes={str(r): float((distances<=r).sum(axis=1).mean())
                                   for r in [1,2,4,8,16,32,64] if r<=diameter},
                normalized_laplacian_gap=float(gap), spectral_sweep_conductance=float(min(sweep_values)),
                lowest_positive_eigenspace_rank=rank, projector_IPR=participation,
                plateau_octaves=plateau, plateau_median_dimension=median,
                plateau_pass=plateau>=2)


def analyze(n, name, edges, degree, trials=None):
    adj = neighbors(n, edges)
    matrix = np.zeros((n,n), dtype=float)
    for i,j in edges:
        matrix[i,j] = matrix[j,i] = 1
    values, vectors = np.linalg.eigh(matrix)
    assert abs(values.sum()) <= 1e-8
    assert np.max(np.abs(matrix@vectors - vectors*values)) <= 1e-8
    result = matter(-values)
    cycles = six_cycles(adj)
    if degree == 3:
        assert validate_cubic(n, edges)
        assert abs(result['moments']['m2']-3*n) <= 1e-6
        assert abs(result['moments']['m4']-15*n) <= 1e-6
        assert abs(result['moments']['m6']-(87*n+12*cycles)) <= 1e-6
        assert all(abs(row['mean_particles_GC']-n/2)<=1e-8 for row in result['rows'])
    return dict(n=n, name=name, degree=degree, random_trials=trials, edges=edges,
                c6=cycles, adjacency_spectrum=list(map(float,values)),
                geometry=geometry(n,adj,values,vectors,degree), matter=result)


def cospectral():
    coords = list(itertools.product(range(4), repeat=2))
    index = {x:i for i,x in enumerate(coords)}
    rook = canonical_edges((i,j) for i,(a,b) in enumerate(coords) for j,(c,d) in enumerate(coords)
                           if i!=j and (a==c or b==d))
    shrikhande = canonical_edges((i,index[((a+da)%4,(b+db)%4)])
                                for i,(a,b) in enumerate(coords) for da,db in
                                [(1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1)])
    rows = [analyze(16,'rook',rook,6),analyze(16,'shrikhande',shrikhande,6)]
    for row in rows:
        adj = neighbors(16,row['edges'])
        row['triangles'] = sum(1 for tri in itertools.combinations(range(16),3)
                            if all(j in adj[i] for i,j in itertools.combinations(tri,2)))
        row['max_clique'] = max(k for k in range(1,17)
                                if any(all(j in adj[i] for i,j in itertools.combinations(group,2))
                                       for group in itertools.combinations(range(16),k)))
    errors = dict(spectrum=float(np.max(np.abs(np.array(rows[0]['adjacency_spectrum'])-rows[1]['adjacency_spectrum']))))
    for key in ['logZ_GC','logZ_canonical']:
        errors[key]=max(abs(a[key]-b[key]) for a,b in zip(rows[0]['matter']['rows'],rows[1]['matter']['rows']))
    assert max(errors.values())<=1e-8
    assert rows[0]['max_clique']!=rows[1]['max_clique']
    return dict(fixtures=rows,max_errors=errors)


def run():
    all_rows=[]
    summaries=[]
    for l in [6,12,18]:
        n=2*l*l
        fixtures=[('extended',honeycomb(l,l),None),('compact_axis',honeycomb(3,l*l//3),None),
                  ('block_ring',block_ring(n),None)]
        fixtures.extend((f'random_{seed}',*random_cubic(n,seed)) for seed in SEEDS)
        rows=[analyze(n,name,edges,3,trials) for name,edges,trials in fixtures]
        ref=rows[0]['matter']['rows']
        for row in rows:
            for point,reference in zip(row['matter']['rows'],ref):
                point['delta_GC_per_vertex']=point['gc_per_vertex']-reference['gc_per_vertex']
                point['delta_canonical_per_vertex']=point['canonical_per_vertex']-reference['canonical_per_vertex']
        randoms=rows[3:]
        stats=[]
        for j,beta in enumerate(BETAS):
            stat={'beta':beta}
            for key in ['delta_GC_per_vertex','delta_canonical_per_vertex']:
                sample=[r['matter']['rows'][j][key] for r in randoms]
                stat[key]=dict(min=min(sample),max=max(sample),mean=float(np.mean(sample)))
            stats.append(stat)
        summaries.append(dict(n=n, random_delta_stats=stats))
        all_rows.extend(rows)
    required=[.5,1,2,4]
    comparisons=[(row['name'],row['n'],p['beta'],key,p[key]) for row in all_rows if row['name']!='extended'
                 for p in row['matter']['rows'] if p['beta'] in required
                 for key in ['delta_GC_per_vertex','delta_canonical_per_vertex']]
    wins=sum(c[-1]<-1e-8 for c in comparisons)
    return dict(schema=1, protocol_sha256=hashlib.sha256(Path(__file__).with_name('fermion-geometry-protocol.md').read_bytes()).hexdigest(),
                versions=dict(python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__),
                cubic_fixtures=all_rows,random_summaries=summaries,cospectral=cospectral(),
                directional_screen=dict(extended_wins=wins,total=len(comparisons),pass_gate=wins==len(comparisons),
                                        failed_comparisons=[c for c in comparisons if c[-1]>=-1e-8]))


if __name__ == '__main__':
    print(json.dumps(run(),sort_keys=True,separators=(',',':'),allow_nan=False))
