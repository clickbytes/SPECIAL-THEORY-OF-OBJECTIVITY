"""REC01 paired shocks. No scheduler imports or reads of pilot observations."""
from collections import Counter
import copy
from dataclasses import dataclass
import hashlib
import json
from pathlib import Path
import sys
import traceback

import numpy as np
from scipy.sparse.csgraph import connected_components, dijkstra

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import mechanisms as m
from probe_acceleration import shifted_gap

NS = 0x52564331
ARMS = ('control', 'memory', 'memory_passive', 'topology', 'topology_passive')
RADII = (1, 2, 4, 8, 16)
CORE = m.mg4.run.core


def rng(h, stream):
    return np.random.default_rng(np.random.SeedSequence([NS, h, stream]))


@dataclass
class Draws:
    slots: np.ndarray
    inherit: np.ndarray
    innovate: np.ndarray
    neighbor: np.ndarray

    @classmethod
    def make(cls, h):
        size = (6**5 - 1) // 5
        gen = rng(h, 0)
        return cls(np.array([gen.integers(1 + 5*t) for t in range(size)], dtype='<i4'),
                   *(rng(h, stream).random(size) for stream in (1, 2, 3)))


class Growth:
    """Track incidence and active tags without imposing unshocked ancestry identities."""
    def __init__(self, root):
        self.edges = [(0, 1)]
        self.tags = [root]
        self.births = []
        self.reindex(2)

    def reindex(self, n):
        self.incident = [set() for _ in range(n)]
        for slot, edge in enumerate(self.edges):
            for v in edge:
                self.incident[v].add(slot)

    def step(self, draws, replay=None):
        t = len(self.births)
        slot = int(draws.slots[t])
        edge = self.edges[slot]
        u, v = edge
        birth = self.tags[slot]
        if replay is not None:
            birth = replay[t]
        elif draws.inherit[t] >= .50:
            if draws.innovate[t] < .25:
                birth = 1 - birth
            else:
                neighbors = sorted((self.incident[u] | self.incident[v]) - {slot},
                                   key=self.edges.__getitem__)
                if neighbors:
                    birth = self.tags[neighbors[int(draws.neighbor[t]*len(neighbors))]]
        self.births.append(birth)
        for w in edge:
            self.incident[w].remove(slot)
        last = len(self.edges) - 1
        if slot != last:
            self.edges[slot] = self.edges[last]
            self.tags[slot] = self.tags[last]
            for w in self.edges[last]:
                self.incident[w].remove(last)
                self.incident[w].add(slot)
        self.edges.pop()
        self.tags.pop()
        patch, n = m.mg4.run.insert(edge, m.TD.patch(birth), len(self.incident))
        self.incident.extend(set() for _ in range(n - len(self.incident)))
        for child in patch:
            for w in child:
                self.incident[w].add(len(self.edges))
            self.edges.append(child)
            self.tags.append(birth)

    def grow(self, draws, generation, replay=None):
        while len(self.edges) < 6**generation:
            self.step(draws, replay)
        assert len(self.edges) == 6**generation


def rewire(graph, gen):
    """Use each changed slot once. Require connectedness after each accepted switch."""
    unused = set(range(len(graph.edges)))
    before = np.bincount(np.ravel(graph.edges))
    switches = []
    for trial in range(1, 10001):
        i, j = map(int, gen.choice(sorted(unused), 2, replace=False))
        a, b = graph.edges[i]
        c, d = graph.edges[j]
        if len({a, b, c, d}) != 4:
            continue
        if gen.integers(2):
            c, d = d, c
        changed = graph.edges.copy()
        changed[i], changed[j] = (a, d), (c, b)
        if len({tuple(sorted(e)) for e in changed}) != len(changed):
            continue
        # Construct connectivity directly. The native adjacency adapter asserts
        # connectivity, so it cannot be used to screen a rejected proposal.
        from scipy.sparse import coo_matrix
        u, v = np.asarray(changed).T
        adj = coo_matrix((np.ones(len(u)), (u, v)), shape=(len(before),)*2)
        if connected_components(adj, directed=False, return_labels=False) != 1:
            continue
        graph.edges = changed
        unused.difference_update((i, j))
        switches.append([i, j])
        if len(switches) == 11:
            graph.reindex(len(before))
            assert np.array_equal(before, np.bincount(np.ravel(changed)))
            return dict(trials=trial, slots=switches)
    raise RuntimeError('incomplete topology shock')


def shock(base, h):
    memory = copy.deepcopy(base)
    memory.tags = rng(h, 4).permutation(memory.tags).tolist()
    topology = copy.deepcopy(base)
    info = rewire(topology, rng(h, 5))
    return dict(control=base, memory=memory, memory_passive=copy.deepcopy(memory),
                topology=topology, topology_passive=copy.deepcopy(topology)), info


def measure(h, root, g, arm, graphs, draws, sources, info, arrays):
    graph = graphs[arm]
    control = graphs['control']
    n, size = len(graph.incident), len(graph.edges)
    adj, degree = CORE.adjacency(graph.edges, n)
    assert np.array_equal(degree, np.array(list(map(len, graph.incident))))
    bridges, _ = CORE.bridges(adj, degree)
    unlike = pairs = 0
    for slots in graph.incident:
        d = sum(graph.tags[i] for i in slots)
        unlike += d*(len(slots)-d)
        pairs += len(slots)*(len(slots)-1)//2
    tags = np.asarray(graph.tags, dtype='u1')
    edges = np.asarray(graph.edges, dtype='<i4')
    row_id = f'h{h}_r{root}_g{g}_{arm}'
    for key, arr in dict(edges=edges, tags=tags, births=np.asarray(graph.births, dtype='u1'),
                         slots=draws.slots[:len(graph.births)], sources=sources).items():
        arrays[f'{row_id}_{key}'] = arr
    probes = np.r_[np.arange(174), sources]
    dist = dijkstra(adj, directed=False, unweighted=True, indices=probes, limit=max(RADII))
    volumes = np.stack([(dist <= r).sum(axis=1) for r in RADII], axis=1)
    gap = shifted_gap(n, edges)
    return dict(history=h, root=root, arm=arm, g=g, n=n, m=size,
                interface=unlike/pairs, unlike=unlike, adjacent=pairs,
                active_d=float(tags.mean()), tag_mismatch=float(np.mean(tags != control.tags)),
                volume=volumes[174:].mean(axis=0).tolist(), anchor_volume=volumes[:174].tolist(),
                f64=bridges['F64'], f16=bridges['F16'], bridge_count=bridges['count'],
                gap=gap.get('gap'), gap_diagnostic=gap,
                switch_info=info if arm.startswith('topology') else None,
                edges_sha256=hashlib.sha256(edges.tobytes()).hexdigest(),
                tags_sha256=hashlib.sha256(tags.tobytes()).hexdigest())


def simulate(h, root, arrays):
    draws = Draws.make(h)
    base = Growth(root)
    base.grow(draws, 3)
    graphs, info = shock(base, h)
    gen = rng(h, 6)
    for g, n in zip((3, 4, 5), m.targets_through(5)):
        sources = gen.choice(n, 64, replace=False).astype('<i4')
        for arm in ARMS:
            graph = graphs[arm]
            graph.grow(draws, g, base.births if arm.endswith('_passive') else None)
            assert len(graph.incident) == n
            yield measure(h, root, g, arm, graphs, draws, sources, info, arrays)


def save_json(name, data):
    tmp = HERE / (name + '.tmp')
    tmp.write_text(json.dumps(data, sort_keys=True, allow_nan=False) + '\n')
    tmp.replace(HERE / name)


def main():
    arrays, rows, errors = {}, [], []
    for h in range(1, 9):
        for root in (0, 1):
            try:
                for row in simulate(h, root, arrays):
                    rows.append(row)
                    if row['gap'] is None:
                        errors.append({k: row[k] for k in ('history','root','g','arm','gap_diagnostic')})
            except Exception:
                errors.append(dict(history=h, root=root, error=traceback.format_exc()))
            print(h, root, len(rows), len(errors), flush=True)
    save_json('failures.json', errors)
    tmp = HERE / 'snapshots.tmp.npz'
    np.savez_compressed(tmp, **arrays)
    tmp.replace(HERE / 'snapshots.npz')
    save_json('observations.json', rows)
    if errors or len(rows) != 240:
        raise RuntimeError('incomplete REC01, see failures.json')


if __name__ == '__main__':
    main()
