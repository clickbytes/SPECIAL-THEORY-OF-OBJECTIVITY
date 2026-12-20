"""REC04 single-process, locally constrained and long-range graph interventions."""
import copy
from pathlib import Path
import sys
import traceback
from unittest.mock import patch

import numpy as np
from scipy.sparse.csgraph import connected_components, dijkstra
from scipy.sparse import coo_matrix

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from recovery01 import experiment as rec
from engine08.verified import verified_gap

NS = 0x52564334
ARMS = ('control', 'local', 'far', 'local_passive', 'far_passive')


def matrix(edges, n):
    u, v = np.asarray(edges).T
    return coo_matrix((np.ones(len(u)), (u, v)), shape=(n, n)).tocsr()


def priority(h, m):
    """Shuffle the two orientations of each unordered slot pair jointly."""
    gen = np.random.default_rng(np.random.SeedSequence([NS, h, 5]))
    pairs = np.stack(np.triu_indices(m, 1), axis=1)
    return pairs, gen.permutation(2 * len(pairs))


def switch(graph, kind, dist, pairs, order):
    if kind not in ('local', 'far'):
        raise ValueError(kind)
    used, inserted = set(), set()
    switches = []
    original = graph.edges.copy()
    for trial, label in enumerate(order, 1):
        i, j = map(int, pairs[label//2])
        if i in used or j in used:
            continue
        a, b = original[i]
        c, d = original[j]
        if len({a,b,c,d}) < 4:
            continue
        if label % 2:
            c, d = d, c
        lengths = [int(dist[a,d]), int(dist[c,b])]
        if min(lengths) < 2:
            continue
        if kind == 'local' and max(lengths) > 4:
            continue
        if kind == 'far' and min(lengths) < 10:
            continue
        fresh = [(a,d), (c,b)]
        keys = {tuple(sorted(e)) for e in fresh}
        if keys & inserted:
            continue
        candidate = graph.edges.copy()
        candidate[i], candidate[j] = fresh
        if connected_components(matrix(candidate,len(graph.incident)), directed=False, return_labels=False) != 1:
            continue
        graph.edges = candidate
        inserted.update(keys)
        used.update((i,j))
        switches.append(dict(slots=[i,j], reverse_second=int(label%2), priority_rank=trial,
                             removed=[original[i],original[j]], added=fresh, distances=lengths))
        if len(switches)==11:
            graph.reindex(len(graph.incident))
            assert np.array_equal(np.bincount(np.ravel(original)), np.bincount(np.ravel(candidate)))
            return dict(trials=trial, switches=switches)
    raise RuntimeError(f'insufficient {kind} switches: {len(switches)}')


def shock(base, h):
    n = len(base.incident)
    assert n == 174 and len(base.edges) == 216
    dist = dijkstra(matrix(base.edges, n), directed=False, unweighted=True)
    pairs, order = priority(h, len(base.edges))
    graphs, info = dict(control=base), {}
    for kind in ('local','far'):
        graph = copy.deepcopy(base)
        info[kind] = switch(graph, kind, dist, pairs, order)
        graphs[kind] = graph
        graphs[kind+'_passive'] = copy.deepcopy(graph)
    return graphs, info


def simulate(h, root, arrays):
    with patch.object(rec, 'NS', NS), patch.object(rec, 'shifted_gap', verified_gap):
        draws = rec.Draws.make(h)
        base = rec.Growth(root)
        base.grow(draws, 3)
        graphs, info = shock(base, h)
        gen = rec.rng(h, 6)
        for g, n in zip((3,4,5), rec.m.targets_through(5)):
            sources = gen.choice(n, 64, replace=False).astype('<i4')
            for arm in ARMS:
                graph = graphs[arm]
                graph.grow(draws, g, base.births if arm.endswith('_passive') else None)
                assert len(graph.incident)==n
                row = rec.measure(h, root, g, arm, graphs, draws, sources, None, arrays)
                row['switch_info'] = info.get(arm.removesuffix('_passive'))
                yield row


def main():
    arrays, rows, errors = {}, [], []
    for h in range(1,33):
        for root in (0,1):
            try:
                for row in simulate(h, root, arrays):
                    rows.append(row)
                    if row['gap'] is None:
                        errors.append({k: row[k] for k in ('history','root','g','arm','gap_diagnostic')})
            except Exception:
                errors.append(dict(history=h,root=root,error=traceback.format_exc()))
            print(h, root, len(rows), len(errors), flush=True)
    with patch.object(rec,'HERE',HERE):
        rec.save_json('failures.json', errors)
        tmp = HERE/'snapshots.tmp.npz'
        np.savez_compressed(tmp, **arrays)
        tmp.replace(HERE/'snapshots.npz')
        rec.save_json('observations.json',rows)
    if errors or len(rows) != 960:
        raise RuntimeError('incomplete REC04, see failures.json')


if __name__ == '__main__':
    main()
