"""Exact permutation-invariant graph/qubit ground-state selection screen."""
import itertools
import json
import math
from collections import Counter

import numpy as np
from scipy.sparse import coo_matrix, diags
from scipy.sparse.csgraph import connected_components
from scipy.sparse.linalg import eigsh
from scipy.special import logsumexp

from relational_exact import enumerate_graphs, metrics


def neighbors(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def relabel_graph(graph, permutation):
    result = [0] * len(graph)
    for i, mask in enumerate(graph):
        result[permutation[i]] = sum(1 << permutation[j] for j in neighbors(mask))
    return tuple(result)


def pull_spin(spin, permutation):
    return sum(((spin >> j) & 1) << i for i, j in enumerate(permutation))


def graph_orbits(n):
    remaining = {g for g in enumerate_graphs(n, 3) if metrics(g, 3) is not None}
    reps, sizes, maps, automorphisms = [], [], {}, []
    permutations = list(itertools.permutations(range(n)))
    while remaining:
        rep = min(remaining)
        index = len(reps)
        images = {}
        autos = []
        for p in permutations:
            image = relabel_graph(rep, p)
            images.setdefault(image, p)
            if image == rep:
                autos.append(p)
        assert set(images) <= remaining
        assert len(images) * len(autos) == math.factorial(n)
        remaining.difference_update(images)
        maps.update({g: (index, p) for g, p in images.items()})
        reps.append(rep)
        sizes.append(len(images))
        automorphisms.append(autos)
    return reps, sizes, maps, automorphisms


def moves(graph):
    """Oriented paths come in reversal pairs; use weight 1/2 per path."""
    hits = Counter()
    for b, mask in enumerate(graph):
        for c in neighbors(mask):
            for a in neighbors(graph[b] & ~(1 << c)):
                for d in neighbors(graph[c] & ~(1 << b)):
                    if a == d or graph[a] & (1 << c) or graph[b] & (1 << d):
                        continue
                    changed = list(graph)
                    for i, j in ((a, b), (c, d), (a, c), (b, d)):
                        changed[i] ^= 1 << j
                        changed[j] ^= 1 << i
                    hits[tuple(changed)] += 1
    assert all(count % 2 == 0 for count in hits.values())
    return {g: count // 2 for g, count in hits.items()}


def graph_info(graph, size):
    n = len(graph)
    q, _, diameter, distance = metrics(graph, 3)
    conductance = min(
        sum((graph[i] & ~mask).bit_count() for i in neighbors(mask)) / (3 * mask.bit_count())
        for mask in range(1, 1 << n) if mask.bit_count() <= n // 2
    )
    return dict(graph=list(graph), labeled_count=size, F=q / 3, diameter=diameter,
                distance=distance / math.comb(n, 2), conductance=conductance,
                move_degree=sum(moves(graph).values()))


def spin_energy(graph, spin):
    return sum(1 - 2 * (((spin >> i) ^ (spin >> j)) & 1)
               for i, mask in enumerate(graph) for j in neighbors(mask) if i < j)


def orbit_basis(data, joint):
    reps, sizes, maps, autos = data
    n = len(reps[0])
    state_pairs, mult, canonical = [], [], []
    for i, graph in enumerate(reps):
        count = 1 << n if joint else 1
        labels = [min(pull_spin(s, p) for p in autos[i]) for s in range(count)]
        counts = Counter(labels)
        local = {}
        for s, multiplicity in sorted(counts.items()):
            local[s] = len(state_pairs)
            state_pairs.append((i, s))
            mult.append(sizes[i] * multiplicity)
        canonical.append([local[s] for s in labels])
    mult = np.array(mult, dtype=float)
    assert mult.sum() == sum(sizes) * ((1 << n) if joint else 1)
    rows, cols, weights = [], [], []
    F, S, M2, graph_ids = [], [], [], []
    for source, (i, s) in enumerate(state_pairs):
        graph = reps[i]
        hits = Counter()
        for new, weight in moves(graph).items():
            j, p = maps[new]
            target = canonical[j][pull_spin(s, p)]
            hits[target] += weight
        if joint:
            for v in range(n):
                hits[canonical[i][s ^ (1 << v)]] += 1
        for target, weight in hits.items():
            rows.append(source)
            cols.append(target)
            weights.append(weight)
        graph_ids.append(i)
        F.append(metrics(graph, 3)[0] / 3)
        S.append(spin_energy(graph, s) if joint else 0)
        M2.append((1 - 2 * s.bit_count() / n) ** 2 if joint else 0)
    count = len(state_pairs)
    raw = coo_matrix((weights, (rows, cols)), shape=(count, count)).tocsr()
    flux = diags(mult) @ raw
    delta = flux - flux.T
    assert max(np.abs(delta.data), default=0) == 0
    adj = diags(np.sqrt(mult)) @ raw @ diags(1 / np.sqrt(mult))
    return adj.tocsr(), np.asarray(raw.sum(axis=1)).ravel(), mult, np.array(F), np.array(S), np.array(M2), np.array(graph_ids)


def ground(H, v0):
    size = H.shape[0]
    if size <= 512:
        values, vectors = np.linalg.eigh(H.toarray())
    else:
        start = np.random.default_rng(20261219).uniform(.5, 1.5, size=size) * v0
        values, vectors = eigsh(H, k=2, which='SA', v0=start, tol=1e-12, maxiter=30000)
    order = np.argsort(values)
    values, vectors = values[order], vectors[:, order]
    vector = vectors[:, 0]
    if vector.sum() < 0:
        vector = -vector
    residual = float(np.linalg.norm(H @ vector - values[0] * vector))
    asym = H - H.T
    symmetry = float(max(np.abs(asym.data), default=0))
    gap = float(values[1] - values[0]) if len(values) > 1 else None
    assert residual <= 1e-8 and symmetry <= 1e-11
    assert vector.min() >= -1e-9 and abs(vector @ vector - 1) <= 1e-10
    return vector**2, dict(energy=float(values[0]), quotient_gap=gap, residual=residual,
                           hermiticity=symmetry, min_amplitude=float(vector.min()))


def full_control(data, joint, b, K):
    reps, sizes, maps, autos = data
    graphs = sorted(maps)
    index = {g: i for i, g in enumerate(graphs)}
    n = len(graphs[0])
    ns = 1 << n if joint else 1
    rows, cols, weights, V = [], [], [], []
    for i, graph in enumerate(graphs):
        links = moves(graph)
        for s in range(ns):
            source = i * ns + s
            for new, weight in links.items():
                rows.append(source); cols.append(index[new] * ns + s); weights.append(weight)
            if joint:
                for bit in range(n):
                    rows.append(source); cols.append(i * ns + (s ^ (1 << bit))); weights.append(1)
            V.append(b * metrics(graph, 3)[0] / 3 + K * (spin_energy(graph, s) if joint else 0))
    A = coo_matrix((weights, (rows, cols)), shape=(len(V), len(V))).tocsr()
    D = np.asarray(A.sum(axis=1)).ravel()
    H = diags(D - V) - A
    values = np.linalg.eigvalsh(H.toarray())
    return dict(energy=float(values[0]), components=int(connected_components(A, directed=False)[0]), states=len(V))


def calculate(n, data, joint):
    A, D, mult, F, S, M2, ids = orbit_basis(data, joint)
    assert connected_components(A, directed=False)[0] == 1
    info = [graph_info(g, size) for g, size in zip(data[0], data[1])]
    coo = A.tocoo()
    # Undo orbit normalization to recover total rates from a single basis state.
    raw_weight = coo.data * np.sqrt(mult[coo.col] / mult[coo.row])
    initial = np.sqrt(mult / mult.sum())
    records = []
    for b in (0, .25, 1, 4):
        for K in ((-1, 0, 1) if joint else (0,)):
            V = b * F + K * S
            pi = np.exp(np.log(mult) + V - logsumexp(np.log(mult) + V))
            diff = V[coo.col] - V[coo.row]
            diag = np.bincount(coo.row, weights=raw_weight * np.exp(np.minimum(0, diff)), minlength=len(V))
            rk = diags(diag) - coo_matrix((coo.data * np.exp(-abs(diff) / 2), (coo.row, coo.col)), shape=A.shape).tocsr()
            Hs = {'RK': rk, 'L': diags(D - V) - A, 'A': -A - diags(V)}
            classical = np.bincount(ids, weights=pi, minlength=len(info))
            def summarize(p):
                g = np.bincount(ids, weights=p, minlength=len(info))
                order = np.argsort(-g, kind='stable')
                margin = float(g[order[0]] - g[order[1]]) if len(g) > 1 else 1.
                return dict(graph_probability=g.tolist(), top_class=int(order[0]), margin=margin,
                            mean_distance=float(sum(w * f['distance'] for w, f in zip(g, info))),
                            mean_conductance=float(sum(w * f['conductance'] for w, f in zip(g, info))),
                            mean_F=float(p @ F), M2=float(p @ M2),
                            TV_classical=float(np.abs(g - classical).sum() / 2))
            row = dict(b=b, K=K, classical=summarize(pi), models={})
            for name, H in Hs.items():
                p, checks = ground(H, initial)
                if name == 'RK':
                    checks['probability_error'] = float(np.max(abs(p - pi)))
                    assert checks['probability_error'] <= 1e-8
                row['models'][name] = {**checks, **summarize(p)}
                if name == 'L' and b == .25 and K == 0 and ((n == 4 and joint) or (n == 6 and not joint)):
                    full = full_control(data, joint, b, K)
                    full['difference'] = abs(full['energy'] - checks['energy'])
                    assert full['difference'] <= 1e-8 and full['components'] == 1
                    row['full_control'] = full
            records.append(row)
    return dict(n=n, joint=joint, graph_classes=info, basis_states=int(mult.sum()), quotient_states=len(mult), records=records)


def run():
    result = []
    for n in (4, 6, 8):
        data = graph_orbits(n)
        for joint in (False, True):
            result.append(calculate(n, data, joint))
    # Exact decoupled sector: graph marginals for K=0 must agree.
    for bare, joint in zip(result[::2], result[1::2]):
        for first, second in zip(bare['records'], [r for r in joint['records'] if r['K'] == 0]):
            for name in ('RK', 'L', 'A'):
                error = np.max(abs(np.array(first['models'][name]['graph_probability']) - second['models'][name]['graph_probability']))
                assert error <= 1e-8
    return dict(schema=1, rows=result)


if __name__ == '__main__':
    print(json.dumps(run(), sort_keys=True, separators=(',', ':'), allow_nan=False))
