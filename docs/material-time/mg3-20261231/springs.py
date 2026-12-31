"""MG III R03-04: 3-field dimensionless chains. Run with python springs.py."""
from itertools import combinations
import json
import numpy as np
import mpmath as mp
from scipy.linalg import eigh

D = np.diag([1., 4., 25.])
edges = list(combinations(range(3), 2))


def graph(mask):
    lap = np.zeros_like(D)
    labels = [0, 1, 2]
    for j, (u, v) in enumerate(edges):
        if mask & (1 << j):
            row = np.eye(3)[u] - np.eye(3)[v]
            lap += np.outer(row, row)
            old, new = labels[v], labels[u]
            labels = [new if x == old else x for x in labels]
    basis = np.array([np.array(labels) == c for c in sorted(set(labels))], float).T
    basis /= np.linalg.norm(basis, axis=0)
    assert np.allclose(lap @ basis, 0)
    return lap, basis


def close_zero(q, m, lap, rank):
    # Independent high-precision diagonalization of unscaled frequency squared.
    with mp.workdps(65):
        h = mp.mpf(q)**2 * mp.diag([1, 4, 25]) + 2**m * mp.matrix(lap.tolist())
        return np.array([float(mp.sqrt(y)/q) for y in list(mp.eigsy(h, eigvals_only=True))[:rank]])


def run():
    records = []
    all_high, all_float, all_deriv = [], [], []
    for mask in range(8):
        lap, basis = graph(mask)
        ref = np.sqrt(np.linalg.eigvalsh(basis.T @ D @ basis))
        r = len(ref)
        record = dict(mask=mask, acoustic=r, limiting=ref.tolist(), scans=[])
        for m in (-12, -8, -4, 0, 4):
            l = 2**m * lap
            grad = np.sqrt(eigh(D + l, eigvals_only=True))
            assert np.ptp(grad) > 0
            samples = []
            for j in range(1, 17):
                q = 2.**-j
                k = 2*np.arcsin(q/2)
                vals, u = eigh(q*q*D + l, driver="evd")
                assert vals.min() > 0
                w = np.sqrt(vals)
                scaled = w[:r]/q
                group = np.sin(k)*np.diag(u.T@D@u)/w
                # A reader's spectral weight in the gapless subspace.
                weight = np.sum(u[:, :r]**2, axis=1)
                assert abs(weight.sum()-r) < 1e-12
                assert np.allclose(np.sqrt(eigh(q*q*(D+l), eigvals_only=True))/q, grad)
                if j in (2, 4, 6):
                    def omega(x):
                        return np.sqrt(np.linalg.eigvalsh((2*np.sin(x/2))**2*D+l))
                    h = 2e-5*k
                    fd = (omega(k+h)-omega(k-h))/(2*h)
                    # Compare ordered derivatives away from crossings.
                    assert np.diff(w).min() > 10*h
                    all_deriv.append(float(np.max(abs(fd-group))))
                if j in (1, 8, 16):
                    samples.append(dict(j=j, w_over_q=scaled.tolist(),
                                        group=group.tolist(), weights=weight.tolist()))
            high = close_zero(q, m, lap, r)
            all_high.append(float(max(abs(high/ref-1))))
            all_float.append(float(max(abs(scaled/high-1))))
            record["scans"].append(dict(m=m, gradient=grad.tolist(),
                                        high=high.tolist(), samples=samples))
        records.append(record)
    assert max(all_high) < .001
    assert max(all_deriv) < 1e-4
    for v in (1., 1.01):
        speeds = np.sqrt(eigh(np.diag([1., 1., v*v]), eigvals_only=True))
        assert np.isclose(np.ptp(speeds), v-1)
    # Disconnected pair averaging to the remaining speed, with distinct inputs.
    _, b = graph(1)
    assert np.allclose(b.T @ np.diag([1., 7., 4.]) @ b, 4*np.eye(2))
    stats = dict(cases=8*5*16, high_max_rel=max(all_high),
                 float_vs_high_max_rel=max(all_float), group_max_abs=max(all_deriv))
    print(json.dumps({"summary": stats, "graphs": records}, separators=(',', ':')))


if __name__ == "__main__":
    run()
