"""Exact bounded-component cut profiles on a complete finite graph catalogue."""
import functools
import hashlib
import json
import math
from pathlib import Path

import numpy as np

from relational_exact import enumerate_graphs, metrics
from coherent_selection import neighbors

BASE = Path(__file__).parent


def connected_blocks(graph, R):
    n = len(graph)
    levels = {1 << i for i in range(n)}
    all_masks = set(levels)
    for _ in range(1, R):
        following = set()
        for block in levels:
            boundary = 0
            for i in neighbors(block):
                boundary |= graph[i]
            for i in neighbors(boundary & ~block):
                following.add(block | (1 << i))
        levels = following
        all_masks.update(levels)
    by_vertex = [[] for _ in graph]
    for mask in sorted(all_masks):
        internal = sum((graph[i] & mask).bit_count() for i in neighbors(mask)) // 2
        for i in neighbors(mask):
            by_vertex[i].append((mask, internal))
    return by_vertex


def exact_cut(graph, R):
    n = len(graph)
    m = sum(x.bit_count() for x in graph) // 2
    if R == n:
        return 0
    if R == 1:
        return m
    blocks = connected_blocks(graph, R)

    @functools.lru_cache(None)
    def retain(mask):
        if not mask:
            return 0
        pivot = (mask & -mask).bit_length() - 1
        return max(internal + retain(mask ^ block) for block, internal in blocks[pivot] if block & mask == block)

    return m - retain((1 << n) - 1)


def brute_cut(graph, R):
    """Independent unrestricted set-partition recursion for n<=8."""
    n = len(graph)
    best = 0
    groups = []
    def visit(i):
        nonlocal best
        if i == n:
            count = sum(sum((graph[v] & block).bit_count() for v in neighbors(block)) // 2 for block in groups)
            best = max(best, count)
            return
        for j, mask in enumerate(groups):
            if mask.bit_count() < R:
                groups[j] |= 1 << i
                visit(i + 1)
                groups[j] = mask
        groups.append(1 << i)
        visit(i + 1)
        groups.pop()
    visit(0)
    return sum(x.bit_count() for x in graph) // 2 - best


def weighted_correlation(x, y, w):
    if np.ptp(x) == 0 or np.ptp(y) == 0:
        return None
    dx, dy = x - w @ x, y - w @ y
    denominator = math.sqrt((w @ (dx**2)) * (w @ (dy**2)))
    return float(w @ (dx * dy) / denominator) if denominator > 1e-14 else None


def run():
    path = BASE / 'coherent-size-results.json'
    data = json.loads(path.read_text())
    validated = 0
    for graph in enumerate_graphs(6, 3):
        if metrics(graph, 3) is None:
            continue
        for R in (2, 4, 6):
            assert exact_cut(graph, R) == brute_cut(graph, R)
            validated += 1
    output = []
    for block in data['rows']:
        n = block['n']
        graphs = block['graph_classes']
        cuts = np.array([[exact_cut(tuple(g['graph']), R) for R in (2, 4, 6)] for g in graphs], dtype=int)
        assert np.all(cuts[:, :-1] >= cuts[:, 1:])
        assert np.all(cuts[:, 0] >= 3*n//2 - n//2)
        for i, g in enumerate(graphs):
            assert all(math.ceil(n/R)-1 <= cuts[i,j] <= 3*n//2 for j,R in enumerate((2,4,6)))
            assert exact_cut(tuple(g['graph']), 1) == 3*n//2 and exact_cut(tuple(g['graph']), n) == 0
            if n == 8:
                for j, R in enumerate((2, 4, 6)):
                    assert cuts[i, j] == brute_cut(tuple(g['graph']), R)
                    validated += 1
        weights = np.array([g['labeled_count'] for g in graphs],dtype=float)
        weights /= weights.sum()
        variables = {a:np.array([g[a] for g in graphs]) for a in ('F','distance','conductance','move_degree')}
        correlations = {str(R):{a:weighted_correlation(cuts[:,j], v, weights) for a,v in variables.items()} for j,R in enumerate((2,4,6))}
        records=[]
        for row in block['records']:
            models={'classical':row['classical'], **row['models']}
            summary={}
            for model, result in models.items():
                p=np.array(result['graph_probability'])
                profiles=[]
                for j,R in enumerate((2,4,6)):
                    c=cuts[:,j]
                    histogram=np.bincount(c,weights=p,minlength=3*n//2+1)
                    profiles.append(dict(R=R,mean_cut_fraction=float(p@c/n),histogram=histogram.tolist(),
                                         probabilities={str(alpha):float(p[c<=math.floor(alpha*n)].sum()) for alpha in (.25,.4,.49)}))
                summary[model]=profiles
            records.append(dict(b=row['b'],models=summary))
        output.append(dict(n=n,graph_classes=len(graphs),cuts=cuts.tolist(),correlations=correlations,records=records))
    return dict(schema=1,source_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),independent_partition_checks=validated,rows=output)


if __name__ == '__main__':
    print(json.dumps(run(),sort_keys=True,separators=(',',':'),allow_nan=False))
