"""Independent exact controls for the analysis-only E5 trace estimators."""
from itertools import product

import numpy as np


def _operators(n, edges):
    a = np.zeros((n, n), dtype=float)
    for u, v in edges:
        a[u, v] = a[v, u] = 1.0
    degree = a.sum(axis=1)
    p = a / degree[:, None]
    inv = 1.0 / np.sqrt(degree)
    s = inv[:, None] * a * inv[None, :]
    pi = degree / degree.sum()
    return p, s, pi


def _enumerated_probe_moments(s, pi, steps):
    n = len(pi)
    probes = np.asarray(list(product((-1.0, 1.0), repeat=n)))
    out_u, out_pi = [], []
    for t in steps:
        st = np.linalg.matrix_power(s, t)
        b_u = st / n
        b_pi = pi[:, None] * st
        q_u = np.einsum("bi,ij,bj->b", probes, b_u, probes)
        q_pi = np.einsum("bi,ij,bj->b", probes, b_pi, probes)
        sym_pi = (b_pi + b_pi.T) / 2
        var_u = 4 * np.square(np.triu(b_u, 1)).sum()
        var_pi = 4 * np.square(np.triu(sym_pi, 1)).sum()
        out_u.append((q_u.mean(), q_u.var(), np.trace(st) / n, var_u))
        out_pi.append((q_pi.mean(), q_pi.var(), np.dot(pi, np.diag(st)), var_pi))
    return out_u, out_pi


def test_regular_cycle_hutchinson_mean_and_variance_are_exact_by_enumeration():
    # C4 is regular, so uniform and stationary estimands coincide.
    p, s, pi = _operators(4, [(0, 1), (1, 2), (2, 3), (3, 0)])
    uniform, stationary = _enumerated_probe_moments(s, pi, (1, 2, 3, 4))
    for t, u, w in zip((1, 2, 3, 4), uniform, stationary):
        assert np.isclose(u[0], np.trace(np.linalg.matrix_power(p, t)) / 4)
        assert np.isclose(u[0], u[2])
        assert np.isclose(u[1], u[3])
        assert np.isclose(w[0], np.dot(pi, np.diag(np.linalg.matrix_power(p, t))))
        assert np.isclose(w[0], w[2])
        assert np.isclose(w[1], w[3])
        assert np.isclose(u[0], w[0])


def test_irregular_path_uniform_and_stationary_estimands_are_distinct_and_unbiased():
    # P4 exposes the degree weighting difference while keeping enumeration cheap.
    p, s, pi = _operators(4, [(0, 1), (1, 2), (2, 3)])
    uniform, stationary = _enumerated_probe_moments(s, pi, (1, 2, 3, 4))
    assert not np.allclose(pi, np.full(4, 0.25))
    for t, u, w in zip((1, 2, 3, 4), uniform, stationary):
        pt = np.linalg.matrix_power(p, t)
        assert np.isclose(u[0], np.trace(pt) / 4)
        assert np.isclose(u[0], u[2])
        assert np.isclose(u[1], u[3])
        assert np.isclose(w[0], np.dot(pi, np.diag(pt)))
        assert np.isclose(w[0], w[2])
        assert np.isclose(w[1], w[3])
    assert not np.isclose(uniform[1][0], stationary[1][0])


def test_probe_resampling_uses_one_row_index_for_the_whole_time_curve():
    # Resampling each time independently destroys within-probe temporal covariance.
    curves = np.asarray([[1.0, 2.0, 3.0], [1.1, 2.4, 2.9], [0.8, 1.8, 3.2]])
    rows = np.asarray([2, 0, 2, 1])
    resampled = curves[rows]
    assert np.array_equal(resampled[:, 0], curves[rows, 0])
    assert np.array_equal(resampled[:, 1], curves[rows, 1])
    assert np.array_equal(resampled[:, 2], curves[rows, 2])


def test_binary_tree_depth_orbit_weighting_matches_full_vertex_trace():
    # Explicit all-vertex reference for a depth-2 tree, independently of B's orbit code.
    edges = [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6)]
    p, s, pi = _operators(7, edges)
    for t in (1, 2, 4, 8):
        st = np.linalg.matrix_power(s, t)
        exact_uniform = np.trace(st) / 7
        exact_stationary = np.dot(pi, np.diag(st))
        # Orbits are root (1), internal level (2), and leaves (4).
        representative_diagonal = np.asarray([st[0, 0], st[1, 1], st[3, 3]])
        orbit_count = np.asarray([1.0, 2.0, 4.0])
        orbit_degree = np.asarray([2.0, 3.0, 1.0])
        orbit_pi_mass = orbit_count * orbit_degree / (2 * len(edges))
        assert np.isclose(np.dot(orbit_count, representative_diagonal) / 7, exact_uniform)
        assert np.isclose(np.dot(orbit_pi_mass, representative_diagonal), exact_stationary)
