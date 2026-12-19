"""Exact local matter/topology partition functions for MG-REL-02."""
from functools import lru_cache
from itertools import permutations, product
from pathlib import Path
import hashlib
import json
import sys
import time

import numpy as np

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent.parent / "relational_growth_grammar.py"
sys.path.insert(0, str(SOURCE.parent))
from relational_growth_grammar import GADGETS

STATES = np.array(list(product((-1, 1), repeat=2)), dtype=np.int64)
INTERNAL = np.array(list(product(range(4), repeat=4)), dtype=np.int64)
EDGES = {name: np.array(GADGETS[name][0]) for name in ("D", "T")}


def edge_energy(lam):
    """Energy table indexed by the two four-state labels."""
    delta = (STATES[:, None, :] - STATES[None, :, :]) ** 2
    return delta[..., 0] / 2 + 2 * delta[..., 1] + lam * delta[..., 0] * delta[..., 1] / 16


def energies(a, b, edges, lam):
    configurations = np.column_stack((np.full(256, a), np.full(256, b), INTERNAL))
    return edge_energy(lam)[configurations[:, edges[:, 0]], configurations[:, edges[:, 1]]].sum(axis=1)


@lru_cache(maxsize=None)
def partition(beta, lam, a, b):
    """Return Z_D, Z_T and a normalized conditional probability array per gadget."""
    weights = np.array([np.exp(-beta * energies(a, b, edges, lam)) for edges in EDGES.values()])
    z = weights.sum(axis=1)
    return z, weights / z[:, None]


def contraction(W, a, b):
    """Independent tensor contraction using the diamond paths and dangling triangle."""
    W2 = W @ W
    W3 = W2 @ W
    diamond = W[a] @ (W2 ** 2) @ W[:, b]
    dangling = (W[a] * W[:, b]) @ W @ np.diag(W3)
    return np.array([diamond, dangling])


def relative_error(x, y):
    return float(np.max(np.abs(x - y) / np.maximum(np.abs(y), np.finfo(float).tiny)))


def gaussian():
    matrices = {}
    for name, edges in EDGES.items():
        incidence = np.zeros((6, 6))
        incidence[np.arange(6), edges[:, 0]] = 1
        incidence[np.arange(6), edges[:, 1]] = -1
        L = incidence.T @ incidence
        B = L[2:, 2:]
        schur = L[:2, :2] - L[:2, 2:] @ np.linalg.solve(B, L[2:, :2])
        det = np.linalg.det(B)
        matrices[name] = {
            "dirichlet": B.tolist(),
            "eigenvalues": np.linalg.eigvalsh(B).tolist(),
            "determinant": float(det),
            "schur": schur.tolist(),
            "resistance": float(1 / schur[0, 0]),
        }
    comparisons = []
    K = np.diag([1., 4.])
    for beta in (.5, 1.):
        for displacement in ([0., 0.], [1., 0.], [0., 1.], [2., -1.], [-1., 2.]):
            d = np.array(displacement)
            logz = {}
            for name, rec in matrices.items():
                B = np.array(rec["dirichlet"])
                precision = beta * np.kron(B, K)
                _, logdet = np.linalg.slogdet(precision)
                logz[name] = float(4 * np.log(2 * np.pi) - logdet / 2
                                   - beta * (d @ K @ d) / (2 * rec["resistance"]))
            ratio = logz["D"] - logz["T"]
            expected = float(-np.log(2) + beta * (d @ K @ d) / 12)
            comparisons.append({"beta": beta, "terminal_difference": displacement,
                                "log_z": logz, "log_ratio": ratio, "expected": expected,
                                "absolute_error": abs(ratio - expected)})
    return {"gadgets": matrices, "comparisons": comparisons}


def run():
    start = time.perf_counter()
    rows = []
    controls = {key: 0. for key in ("normalization", "renaming", "spin_flip",
                                    "terminal_swap", "beta_zero", "factorization",
                                    "contraction")}
    single_states = np.array([-1, 1])
    for beta, lam, a, b in product((0., .5, 1.), (0, 1), range(4), range(4)):
        z, probabilities = partition(beta, lam, a, b)
        p = z / z.sum()
        W = np.exp(-beta * edge_energy(lam))
        controls["normalization"] = max(controls["normalization"],
                                        float(np.max(abs(probabilities.sum(axis=1) - 1))),
                                        abs(p.sum() - 1))
        controls["contraction"] = max(controls["contraction"], relative_error(z, contraction(W, a, b)))
        for mask in (1, 2):
            controls["spin_flip"] = max(controls["spin_flip"], relative_error(z, partition(beta, lam, a ^ mask, b ^ mask)[0]))
        controls["terminal_swap"] = max(controls["terminal_swap"], relative_error(z, partition(beta, lam, b, a)[0]))
        for i, edges in enumerate(EDGES.values()):
            e = np.sort(energies(a, b, edges, lam))
            for perm in permutations(range(2, 6)):
                relabel = np.array([0, 1, *perm])
                controls["renaming"] = max(controls["renaming"],
                                            float(np.max(abs(e - np.sort(energies(a, b, relabel[edges], lam))))))
        if beta == 0:
            controls["beta_zero"] = max(controls["beta_zero"], float(np.max(abs(p - .5))))
        if lam == 0:
            factors = np.ones(2)
            for sector, coupling in enumerate((1, 4)):
                single_W = np.exp(-beta * coupling * (single_states[:, None] - single_states[None, :]) ** 2 / 2)
                factors *= contraction(single_W, (a >> (1 - sector)) & 1, (b >> (1 - sector)) & 1)
            controls["factorization"] = max(controls["factorization"], relative_error(z, factors))
        rows.append({"beta": beta, "lambda": lam, "terminals": STATES[[a, b]].tolist(),
                     "terminal_labels": [a, b], "Z_D": float(z[0]), "Z_T": float(z[1]),
                     "P_D": float(p[0]), "P_T": float(p[1]), "log_odds": float(np.log(z[0]) - np.log(z[1]))})
    gauss = gaussian()
    tolerances = {key: 1e-12 for key in controls}
    tolerances["factorization"] = 1e-10
    passes = {key: error <= tolerances[key] for key, error in controls.items()}
    gauss_pass = all(abs(gauss["gadgets"][key]["resistance"] - resistance) < 1e-12
                     and abs(gauss["gadgets"][key]["determinant"] - determinant) < 1e-12
                     for key, resistance, determinant in (("D", 3, 12), ("T", 2, 6)))
    gauss_pass &= max(row["absolute_error"] for row in gauss["comparisons"]) < 1e-12
    hashes = {str(p.relative_to(HERE.parent.parent)): hashlib.sha256(p.read_bytes()).hexdigest()
              for p in (HERE / "PROTOCOL.md", Path(__file__).resolve(), SOURCE)}
    out = {"model_id": "MG2-SPIN-LOCAL", "parent_model": "MG06 D/T grammar",
           "gaussian_model_id": "MG2-GAUSSIAN-LOCAL", "assumptions": "Fixed terminal spins, equal gadget priors, dimensionless Gibbs law.",
           "parameters": {"J_s": 1, "J_t": 4, "lambda": [0, 1], "beta": [0, .5, 1]},
           "seeds": [], "sizes": {"vertices": 6, "edges": 6, "interior_configurations": 256},
           "realizations": rows, "controls": controls, "tolerances": tolerances,
           "control_passes": passes, "gaussian": gauss, "gaussian_pass": bool(gauss_pass),
           "uncertainty": "No sampling uncertainty; FP64 numerical errors recorded in controls.",
           "command": "OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python run.py",
           "elapsed_seconds": time.perf_counter() - start, "hashes": hashes,
           "status": "COMPUTED" if all(passes.values()) and gauss_pass else "OPEN",
           "failure_reasons": [key for key, passed in passes.items() if not passed] + ([] if gauss_pass else ["gaussian"])}
    (HERE / "results.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({"controls": controls, "gaussian_pass": bool(gauss_pass)}, indent=2))
    if out["failure_reasons"]:
        raise SystemExit(1)


if __name__ == "__main__":
    run()
