"""Experimental, process-local scratch probe implementation. One snapshot per scope."""
from unittest.mock import patch

import numpy as np
from scipy.sparse.csgraph import connected_components
from scipy.sparse.linalg import eigsh

import scaling
import scaling_exact_optimizations as opt


def shifted_gap(n, edges):
    """Solve near zero on the negative side of the normalized Laplacian spectrum."""
    if n <= 2:
        return dict(status='UNRESOLVED', reason='tiny control')
    operator = scaling._laplacian(n, edges)
    if connected_components(operator, directed=False, return_labels=False) != 1:
        return dict(status='UNRESOLVED', reason='disconnected graph')
    try:
        result = solve(operator, -1e-9, 42)
        check = solve(operator, -1e-7, 43)
    except (RuntimeError, ValueError, MemoryError) as exc:
        return dict(status='FAILED', error=repr(exc))
    result['crosscheck'] = check
    if (result['status'] != 'COMPUTED' or check['status'] != 'COMPUTED'
            or not np.isclose(result['gap'], check['gap'], rtol=1e-7, atol=0)):
        result.update(status='UNRESOLVED', gap=None, reason='gap verification failed')
    else:
        result.update(relaxation_time=1 / result['gap'], residual=result['residuals'][1],
                      operator='symmetric normalized Laplacian', maxiter=500, tolerance=1e-10)
    return result


def solve(operator, shift, seed):
    n = operator.shape[0]
    values, vectors = eigsh(operator, k=2, sigma=shift, which='LM', tol=1e-10,
                            ncv=min(n, 24), maxiter=500, v0=np.random.default_rng(seed).standard_normal(n))
    residuals = [float(np.linalg.norm(operator @ vectors[:, i] - value * vectors[:, i]))
                 for i, value in enumerate(values)]
    gap = float(values[1])
    verified = (np.isfinite(values).all() and abs(values[0]) < 1e-12
                and gap > 0 and max(residuals) < min(1e-10, gap * 1e-4))
    return dict(status='COMPUTED' if verified else 'UNRESOLVED',
                sigma=shift, gap=gap if verified else None, eigenvalues=values.tolist(), residuals=residuals)


class Snapshot:
    def __init__(self, adj):
        self.adj = adj
        self.graph = opt._distance_graph(adj)
        self.distances = {}
        self.orders = {}
        self.scale = np.sqrt(np.array([len(row) for row in adj], dtype=float))
        # Keep the reference edge order, including both endpoint additions per edge.
        self.left, self.right = np.asarray([(u, v) for u, row in enumerate(adj)
                                           for v in row if u < v], dtype=np.int32).T
        self.endpoints = np.column_stack((self.left, self.right)).ravel()

    def distance(self, source):
        opt._extend_cache(self.graph, [source], self.distances)
        return self.distances[source]

    def quantiles(self, source, mass):
        if source not in self.orders:
            self.orders[source] = np.argsort(self.distance(source), kind='stable')
        order = self.orders[source]
        cumulative = np.cumsum(mass[order]) / mass.sum()
        distances = self.distance(source)
        return {str(q): int(distances[order[min(np.searchsorted(cumulative, q), len(order)-1)]])
                for q in scaling.QUANTILES}

    def radius(self, source, field):
        mass = field ** 2
        total = mass.sum()
        if total <= 0:
            return dict(quantile_radius={str(q): None for q in scaling.QUANTILES},
                        threshold_radius={str(t): None for t in scaling.THRESHOLDS},
                        tail_fraction={str(t): None for t in scaling.THRESHOLDS})
        distances = self.distance(source)
        radii, tails = {}, {}
        for threshold in scaling.THRESHOLDS:
            hits = np.abs(field) >= threshold
            radii[str(threshold)] = int(distances[hits].max()) if hits.any() else None
            tails[str(threshold)] = float(mass[~hits].sum() / total)
        return dict(quantile_radius=self.quantiles(source, mass),
                    threshold_radius=radii, tail_fraction=tails)

    def energy(self, field, velocity, kappa):
        scaled = np.asarray(field, float) / self.scale
        density = np.asarray(velocity, float) ** 2
        half = 0.5 * (float(kappa) * (scaled[self.left] - scaled[self.right]) ** 2)
        np.add.at(density, self.endpoints, np.repeat(half, 2))
        return density


def install(stack):
    """Bind accelerated helpers only inside the isolated scratch benchmark."""
    original_adjacency = scaling._adjacency
    original_laplacian = scaling._laplacian
    primary = None
    operator = None
    snapshot = None

    def adjacency(n, edges):
        nonlocal primary, snapshot
        if snapshot is None:
            primary = edges
            snapshot = Snapshot(original_adjacency(n, edges))
        if edges is primary:
            return snapshot.adj
        return original_adjacency(n, edges)

    def laplacian(n, edges):
        nonlocal operator
        if edges is not primary:
            return original_laplacian(n, edges)
        if operator is None:
            operator = original_laplacian(n, edges)
        return operator

    def volumes(adj, sources, radii):
        opt._extend_cache(snapshot.graph, sources, snapshot.distances)
        return opt.ball_counts_cached(adj, sources, radii, snapshot.distances)

    def energy_radius(adj, source, mass):
        if mass.sum() <= 0:
            return {str(q): None for q in scaling.QUANTILES}
        return snapshot.quantiles(source, mass)

    replacements = {
        '_adjacency': adjacency,
        '_laplacian': laplacian,
        '_ball_counts': volumes,
        '_distances': lambda adj, source: snapshot.distance(source),
        '_energy_density': lambda adj, field, velocity, kappa: snapshot.energy(field, velocity, kappa),
        '_radius_summary': lambda adj, source, field: snapshot.radius(source, field),
        '_energy_radius_summary': energy_radius,
        '_relaxation': shifted_gap,
    }
    def guarded(accelerated, fallback):
        def dispatch(adj, *args, **kwargs):
            if snapshot is None or adj is not snapshot.adj:
                return fallback(adj, *args, **kwargs)
            return accelerated(adj, *args, **kwargs)
        return dispatch

    for name, function in replacements.items():
        if name not in ('_laplacian', '_adjacency', '_relaxation'):
            function = guarded(function, getattr(scaling, name))
        stack.enter_context(patch.object(scaling, name, function))
