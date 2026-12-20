"""Synthetic-only exact BFS and event-slot optimization prototypes.

This module leaves pinned scaling.py unchanged. It reuses that module's graph
semantics and random-walk implementation as a reference, then substitutes a
deque BFS or cached, identical per-source distance arrays.
"""
from __future__ import annotations

from collections import deque

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra

import scaling


def ball_counts_deque(adj, sources, radii):
    """Exact `_ball_counts` replacement using O(1) FIFO queue operations."""
    counts = np.zeros(len(radii), dtype=float)
    maximum = int(max(radii))
    for source in sources:
        distances = {int(source): 0}
        queue = deque([int(source)])
        while queue:
            u = queue.popleft()
            if distances[u] >= maximum:
                continue
            for v in adj[u]:
                if v not in distances:
                    distances[v] = distances[u] + 1
                    queue.append(v)
        values = np.fromiter(distances.values(), dtype=int)
        counts += np.array([(values <= int(radius)).sum() for radius in radii], dtype=float)
    return counts / len(sources)


def _distance_graph(adj):
    # The original neighbor order stays intact for the scalar walk RNG.
    offsets = np.empty(len(adj) + 1, dtype=np.int64)
    offsets[0] = 0
    np.cumsum([len(row) for row in adj], out=offsets[1:])
    indices = np.fromiter((v for row in adj for v in row), dtype=np.int32, count=offsets[-1])
    return csr_matrix((np.ones(len(indices)), indices, offsets), shape=(len(adj), len(adj)))


def _extend_cache(graph, sources, distances):
    for source in map(int, sources):
        if source in distances:
            continue
        # One source at a time bounds temporary storage to a single vector.
        values = dijkstra(graph, indices=source, directed=True, unweighted=True)
        if not np.isfinite(values).all():
            raise ValueError('walk probe requires a connected graph')
        distances[source] = values.astype(np.int32)


def build_distance_cache(adj, sources):
    distances = {}
    _extend_cache(_distance_graph(adj), sources, distances)
    return distances


def ball_counts_cached(adj, sources, radii, distances):
    """Compute exact radius counts from cached complete BFS distance arrays."""
    counts = np.zeros(len(radii), dtype=float)
    for source in sources:
        values = distances[int(source)]
        counts += np.array([(values <= int(radius)).sum() for radius in radii], dtype=float)
    return counts / len(sources)


def walk_cached(adj, sources, rng, distances, walks=scaling.WALKS, times=scaling.TIMES):
    """Copy of `_walk` that reuses identical BFS distance arrays."""
    n = len(adj)
    times = np.asarray(times, dtype=int)
    accum_ret = np.zeros(len(times))
    accum_msd = np.zeros(len(times))
    accum_msd2 = np.zeros(len(times))
    max_t = int(times[-1])
    checkpoints = {int(t): i for i, t in enumerate(times)}
    for source in sources:
        dist = distances[int(source)]
        for _ in range(walks):
            pos = int(source)
            for t in range(1, max_t + 1):
                nei = adj[pos]
                pos = nei[int(rng.integers(len(nei)))]
                if t in checkpoints:
                    idx = checkpoints[t]
                    d = float(dist[pos])
                    accum_ret[idx] += (pos == source)
                    accum_msd[idx] += d * d
                    accum_msd2[idx] += d ** 4
    denom = len(sources) * walks
    ret = accum_ret / denom
    msd = accum_msd / denom
    ret_se = np.sqrt(ret * (1 - ret) / denom)
    msd_se = np.sqrt(np.maximum(0, accum_msd2 / denom - msd ** 2) / denom)
    return ret, msd, ret_se, msd_se


def sampled_distance_scale_cached(sources, distances):
    """Same q90 statistic as `_sampled_distance_scale`, using cached arrays."""
    all_distances = np.concatenate([distances[int(source)] for source in sources])
    return float(np.quantile(all_distances, .9))


def reference_walk_bundle(n, adj, rng):
    """Current source/volume/walk/stationary/q90 sequence for small controls."""
    sources = (np.arange(n, dtype=int) if n <= scaling.SOURCES else
               np.sort(rng.choice(n, scaling.SOURCES, replace=False)))
    volumes = scaling._ball_counts(adj, sources, scaling.RADII)
    ret, msd, ret_se, msd_se = scaling._walk(adj, sources, rng)
    degree = np.asarray([len(row) for row in adj], dtype=float)
    stationary_sources = rng.choice(n, size=len(sources), replace=True,
                                    p=degree / degree.sum())
    stat_ret, stat_msd, stat_ret_se, stat_msd_se = scaling._walk(
        adj, stationary_sources, rng)
    distance_scale = scaling._sampled_distance_scale(adj, sources)
    return {"sources": sources, "volumes": volumes, "return": ret, "msd": msd,
            "return_se": ret_se, "msd_se": msd_se,
            "stationary_sources": stationary_sources,
            "stationary_return": stat_ret, "stationary_msd": stat_msd,
            "stationary_return_se": stat_ret_se, "stationary_msd_se": stat_msd_se,
            "distance_scale": distance_scale, "rng_state": rng.bit_generator.state}


def deque_walk_bundle(n, adj, rng):
    """Current bundle with only the radius-queue implementation changed."""
    sources = (np.arange(n, dtype=int) if n <= scaling.SOURCES else
               np.sort(rng.choice(n, scaling.SOURCES, replace=False)))
    volumes = ball_counts_deque(adj, sources, scaling.RADII)
    ret, msd, ret_se, msd_se = scaling._walk(adj, sources, rng)
    degree = np.asarray([len(row) for row in adj], dtype=float)
    stationary_sources = rng.choice(n, size=len(sources), replace=True,
                                    p=degree / degree.sum())
    stat_ret, stat_msd, stat_ret_se, stat_msd_se = scaling._walk(
        adj, stationary_sources, rng)
    distance_scale = scaling._sampled_distance_scale(adj, sources)
    return {"sources": sources, "volumes": volumes, "return": ret, "msd": msd,
            "return_se": ret_se, "msd_se": msd_se,
            "stationary_sources": stationary_sources,
            "stationary_return": stat_ret, "stationary_msd": stat_msd,
            "stationary_return_se": stat_ret_se, "stationary_msd_se": stat_msd_se,
            "distance_scale": distance_scale, "rng_state": rng.bit_generator.state}


def cached_walk_bundle(n, adj, rng):
    """Same sequence as the reference, with source BFS results shared exactly."""
    sources = (np.arange(n, dtype=int) if n <= scaling.SOURCES else
               np.sort(rng.choice(n, scaling.SOURCES, replace=False)))
    graph = _distance_graph(adj)
    uniform_distances = {}
    _extend_cache(graph, sources, uniform_distances)
    volumes = ball_counts_cached(adj, sources, scaling.RADII, uniform_distances)
    ret, msd, ret_se, msd_se = walk_cached(adj, sources, rng, uniform_distances)
    degree = np.asarray([len(row) for row in adj], dtype=float)
    stationary_sources = rng.choice(n, size=len(sources), replace=True,
                                    p=degree / degree.sum())
    _extend_cache(graph, stationary_sources, uniform_distances)
    stat_ret, stat_msd, stat_ret_se, stat_msd_se = walk_cached(
        adj, stationary_sources, rng, uniform_distances)
    distance_scale = sampled_distance_scale_cached(sources, uniform_distances)
    return {"sources": sources, "volumes": volumes, "return": ret, "msd": msd,
            "return_se": ret_se, "msd_se": msd_se,
            "stationary_sources": stationary_sources,
            "stationary_return": stat_ret, "stationary_msd": stat_msd,
            "stationary_return_se": stat_ret_se, "stationary_msd_se": stat_msd_se,
            "distance_scale": distance_scale, "rng_state": rng.bit_generator.state}


def event_parent_tree_swap_delete(arrays, n_edges):
    """Linear-work equivalent of `_event_parent_tree`'s compact slot updates."""
    indices = np.asarray(arrays["event_edges"], dtype=int)
    events = len(indices)
    initial = int(n_edges) - 5 * events
    if initial < 1:
        raise ValueError("event count incompatible with snapshot edge count")
    slots = np.zeros(int(n_edges), dtype=np.int64)
    active = initial
    parents = np.zeros(events + 1, dtype=np.int64)
    for t, index in enumerate(indices, 1):
        if index < 0 or index >= active:
            raise ValueError("event edge index outside replay slot list")
        parents[t] = slots[index]
        active -= 1
        slots[index] = slots[active]
        slots[active:active + 6] = t
        active += 6
    if active != n_edges:
        raise ValueError("replayed event slot count mismatch")
    return parents
