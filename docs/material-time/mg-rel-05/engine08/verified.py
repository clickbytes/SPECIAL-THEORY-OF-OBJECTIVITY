"""MG5 scratch normalized spectral-gap verifier. No campaign admission."""
import hashlib
import math
from pathlib import Path
import resource
import sys
from unittest.mock import patch

import numpy as np
from scipy.sparse.csgraph import connected_components
from scipy.sparse.linalg import eigsh

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import probe_acceleration
import scaling

VERSION = 'mg5-gap-08.1'
SHIFTS = ((-1e-9, 42), (-1e-7, 43))


def memory_ok(n, m):
    limit = resource.getrlimit(resource.RLIMIT_AS)[0]
    if not (0 < limit <= 3 * 1024**3):
        return False
    if not (3 <= n <= 225000 and n-1 <= m <= 3*n):
        return False
    vm = int(next(s for s in Path('/proc/self/status').read_text().splitlines()
                  if s.startswith('VmSize:')).split()[1]) * 1024
    available = int(next(s for s in Path('/proc/meminfo').read_text().splitlines()
                         if s.startswith('MemAvailable:')).split()[1]) * 1024
    reserve = 128 * 1024**2 + 4096*n + 256*m
    return vm + reserve < limit and available >= 5*1024**3 + 2*reserve


def solve(L, null, shift, seed):
    n = len(null)
    values, vectors = eigsh(L, k=2, which='LM', sigma=shift, tol=1e-10,
                            ncv=min(24, n), maxiter=500,
                            v0=np.random.default_rng(seed).standard_normal(n))
    if not (np.isfinite(values).all() and np.isfinite(vectors).all()):
        raise ValueError('nonfinite eigensolution')
    residuals = np.linalg.norm(L @ vectors - vectors * values, axis=0)
    alignment = abs(float(null @ vectors[:, 0]))
    leakage = abs(float(null @ vectors[:, 1]))
    orth = float(np.linalg.norm(vectors.T @ vectors - np.eye(2)))
    zero, gap = map(float, values)
    valid = (gap > 1e-12 and abs(zero) < min(1e-12, 1e-4*gap)
             and residuals.max() < min(1e-10, 1e-4*gap)
             and abs(1-alignment) < 1e-10 and leakage < 1e-8 and orth < 1e-10)
    return dict(status='COMPUTED' if valid else 'UNRESOLVED', sigma=shift, seed=seed,
                eigenvalues=values.tolist(), residuals=residuals.tolist(), null_alignment=alignment,
                leakage=leakage, orthogonality_error=orth, gap=gap if valid else None)


def verified_gap(n, edges):
    result = dict(version=VERSION, status='UNRESOLVED', gap=None, n=int(n), m=len(edges),
                  operator='symmetric normalized Laplacian', tolerance=1e-10, maxiter=500, solves=[])
    try:
        if not memory_ok(n, len(edges)):
            return dict(result, status='BLOCKED', reason='shape or memory cap')
        e = np.asarray(edges)
        if (e.shape != (len(edges), 2) or e.dtype.kind not in 'iu' or
                e.min() < 0 or e.max() >= n or np.any(e[:, 0] == e[:, 1])):
            raise ValueError('invalid edge list')
        e = e.astype('<i8', copy=False)
        result['edge_sha256'] = hashlib.sha256(e.tobytes()).hexdigest()
        degree = np.bincount(e.ravel(), minlength=n)
        if np.any(degree == 0):
            return dict(result, reason='isolated node')
        L = scaling._laplacian(n, edges)
        if L.nnz != n + 2*len(edges):
            raise ValueError('duplicate edge')
        if connected_components(L, directed=False, return_labels=False) != 1:
            return dict(result, reason='disconnected graph')
        null = np.sqrt(degree / (2*len(edges)))
        result['analytic_null_residual'] = float(np.linalg.norm(L @ null))
        if not result['analytic_null_residual'] < 1e-12:
            return dict(result, reason='analytic null failed')
        for shift, seed in SHIFTS:
            result['solves'].append(solve(L, null, shift, seed))
        a, b = result['solves']
        if a['gap'] is None or b['gap'] is None or not math.isclose(a['gap'], b['gap'], rel_tol=1e-7):
            return dict(result, reason='inconsistent or unresolved modes')
        return dict(result, status='COMPUTED', gap=a['gap'], relaxation_time=1/a['gap'])
    except (ValueError, RuntimeError, MemoryError, OSError) as exc:
        return dict(result, status='FAILED', reason=repr(exc))


def install(stack):
    probe_acceleration.install(stack)
    stack.enter_context(patch.object(scaling, '_relaxation', verified_gap))
