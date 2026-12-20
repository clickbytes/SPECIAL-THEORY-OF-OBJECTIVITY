"""Scratch solver, propagation and snapshot isolation checks."""
import sys
from contextlib import ExitStack
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import probe_acceleration as fast
import scaling


@pytest.mark.parametrize('n', [3, 11, 64])
@pytest.mark.parametrize('cycle', [False, True])
def test_known_gap(n, cycle):
    edges = [(i, i + 1) for i in range(n - 1)]
    if cycle:
        edges.append((n - 1, 0))
    result = fast.shifted_gap(n, edges)
    assert result['status'] == 'COMPUTED'
    expected = 1 - np.cos(2 * np.pi / n if cycle else np.pi / (n - 1))
    assert result['gap'] == pytest.approx(expected, rel=1e-8)
    assert result['relaxation_time'] == pytest.approx(1 / expected)


def test_no_false_gap(monkeypatch):
    with ExitStack() as stack:
        fast.install(stack)
        assert scaling._relaxation(2, [(0, 1)])['status'] == 'UNRESOLVED'
        assert scaling._relaxation(4, [(0, 1), (2, 3)])['status'] == 'UNRESOLVED'
        def fail(*args, **kwargs):
            raise RuntimeError('factorization failed')
        monkeypatch.setattr(fast, 'eigsh', fail)
        assert scaling._relaxation(3, [(0, 1), (1, 2)])['status'] == 'FAILED'


def test_snapshot_boundaries():
    edges = [(0, 1), (1, 2), (2, 3), (3, 4)]
    field = np.arange(5.) / 5
    velocity = field[::-1]
    reference = scaling._adjacency(5, edges)
    density = scaling._energy_density(reference, field, velocity, 2)
    radius = scaling._radius_summary(reference, 0, field)
    energy_radius = scaling._energy_radius_summary(reference, 0, density)
    original = scaling._distances
    with ExitStack() as stack:
        fast.install(stack)
        adj = scaling._adjacency(5, edges)
        assert scaling._radius_summary(adj, 0, field) == radius
        np.testing.assert_allclose(scaling._energy_density(adj, field, velocity, 2), density)
        assert scaling._energy_radius_summary(adj, 0, density) == energy_radius
        other = scaling._adjacency(5, edges + [(0, 4)])
        assert scaling._distances(other, 0)[4] == 1
        assert scaling._distances(adj, 0)[4] == 4
    assert scaling._distances is original


def test_irregular_graph_against_dense_spectrum():
    edges = [(0, 1), (0, 2), (1, 2), (2, 3), (3, 4), (3, 5), (1, 6)]
    adjacency = np.zeros((7, 7))
    for u, v in edges:
        adjacency[u, v] = adjacency[v, u] = 1
    degree = adjacency.sum(axis=1)
    matrix = np.eye(7) - adjacency / np.sqrt(np.outer(degree, degree))
    expected = np.linalg.eigvalsh(matrix)[1]
    assert fast.shifted_gap(7, edges)['gap'] == pytest.approx(expected, rel=1e-8)


def test_disagreement_suppresses_gap(monkeypatch):
    def disagree(operator, shift, seed):
        return dict(status='COMPUTED', gap=1 / seed)
    monkeypatch.setattr(fast, 'solve', disagree)
    result = fast.shifted_gap(3, [(0, 1), (1, 2)])
    assert result['status'] == 'UNRESOLVED'
    assert result['gap'] is None
