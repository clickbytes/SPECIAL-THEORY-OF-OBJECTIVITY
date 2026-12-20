"""Synthetic byte-equality tests for exact BFS and event-slot prototypes."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import scaling
import scaling_exact_optimizations as opt


def _graphs():
    n = 48
    cycle = np.asarray([(i, (i + 1) % n) for i in range(n)], dtype=np.int64)
    star = np.asarray([(0, i) for i in range(1, n)], dtype=np.int64)
    path = np.asarray([(i, i + 1) for i in range(n - 1)], dtype=np.int64)
    return cycle, star, path


@pytest.mark.parametrize("edges", _graphs())
def test_deque_and_cached_ball_counts_are_byte_identical(edges):
    n = int(edges.max()) + 1
    adj = scaling._adjacency(n, edges)
    sources = np.asarray([0, n // 3, n - 1], dtype=int)
    reference = scaling._ball_counts(adj, sources, scaling.RADII)
    deque_result = opt.ball_counts_deque(adj, sources, scaling.RADII)
    cache = opt.build_distance_cache(adj, sources)
    cached_result = opt.ball_counts_cached(adj, sources, scaling.RADII, cache)
    assert reference.tobytes() == deque_result.tobytes() == cached_result.tobytes()
    for source in sources:
        assert scaling._distances(adj, int(source)).tobytes() == cache[int(source)].tobytes()


@pytest.mark.parametrize("edges", _graphs())
def test_cached_walk_pipeline_preserves_arrays_and_rng_state(edges):
    n = int(edges.max()) + 1
    adj = scaling._adjacency(n, edges)
    reference = opt.reference_walk_bundle(
        n, adj, np.random.default_rng(np.random.SeedSequence([20261222, 50, 201, 0, 7])))
    cached = opt.cached_walk_bundle(
        n, adj, np.random.default_rng(np.random.SeedSequence([20261222, 50, 201, 0, 7])))
    assert reference["rng_state"] == cached["rng_state"]
    assert reference["distance_scale"] == cached["distance_scale"]
    for key in ("sources", "volumes", "return", "msd", "return_se", "msd_se",
                "stationary_sources", "stationary_return", "stationary_msd",
                "stationary_return_se", "stationary_msd_se"):
        assert reference[key].tobytes() == cached[key].tobytes(), key


@pytest.mark.parametrize("initial,events", [(1, 0), (1, 10), (3, 80), (7, 250)])
def test_swap_delete_event_parent_slots_match_frozen_semantics(initial, events):
    rng = np.random.default_rng(np.random.SeedSequence([0xE705A11, initial, events]))
    active = initial
    edge_indices = []
    for _ in range(events):
        edge_indices.append(int(rng.integers(active)))
        active += 5
    arrays = {"event_edges": np.asarray(edge_indices, dtype=np.int64)}
    n_edges = initial + 5 * events
    reference = scaling._event_parent_tree(arrays, n_edges)
    optimized = opt.event_parent_tree_swap_delete(arrays, n_edges)
    assert reference.tobytes() == optimized.tobytes()


def test_invalid_event_slot_rejected_by_both_implementations():
    arrays = {"event_edges": np.asarray([0, 6], dtype=np.int64)}
    with pytest.raises(ValueError):
        scaling._event_parent_tree(arrays, 11)
    with pytest.raises(ValueError):
        opt.event_parent_tree_swap_delete(arrays, 11)


def test_sparse_distance_cache_disconnected_and_repeated_sources(monkeypatch):
    with pytest.raises(ValueError, match='connected'):
        opt.build_distance_cache([[1], [0], [3], [2]], [0])
    graph = opt._distance_graph([[1], [0, 2], [1]])
    calls = []
    original = opt.dijkstra

    def counted(*args, **kwargs):
        calls.append(kwargs['indices'])
        return original(*args, **kwargs)

    monkeypatch.setattr(opt, 'dijkstra', counted)
    cache = {}
    opt._extend_cache(graph, [0, 0, 1], cache)
    opt._extend_cache(graph, [1, 0, 2], cache)
    assert calls == [0, 1, 2]
    np.testing.assert_array_equal(cache[0], [0, 1, 2])
