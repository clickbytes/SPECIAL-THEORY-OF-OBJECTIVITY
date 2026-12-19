"""Finite closed-system graph selection with equal-population preparations."""
import json
import numpy as np
from scipy.sparse import coo_matrix, diags

from coherent_selection import graph_info, graph_orbits, moves, orbit_basis
from relational_exact import metrics


TIMES = (0, .1, .25, .5, 1, 2, 4, 8)
B_VALUES = (0, .25, 1, 4)
ETAS = (0, .5, 1)


def full_basis(data):
    graphs = sorted(data[2])
    index = {g: i for i, g in enumerate(graphs)}
    rows, cols, weights = [], [], []
    for i, g in enumerate(graphs):
        for new, weight in moves(g).items():
            rows.append(i)
            cols.append(index[new])
            weights.append(weight)
    A = coo_matrix((weights, (rows, cols)), shape=(len(graphs), len(graphs))).tocsr()
    return (A, np.asarray(A.sum(axis=1)).ravel(), np.ones(len(graphs)),
            np.array([metrics(g, 3)[0] / 3 for g in graphs]), np.zeros(len(graphs)),
            np.zeros(len(graphs)), np.array([data[2][g][0] for g in graphs]))


def class_mass(p, ids, nclasses):
    return np.bincount(ids, weights=p, minlength=nclasses)


def tv(p, q):
    return float(np.abs(p - q).sum() / 2)


def summarize(p, energy, trace, initial, info, ids, F, M2):
    g = class_mass(p, ids, len(info))
    assert np.min(p) >= -1e-10 and abs(g.sum() - 1) <= 1e-9
    assert abs(trace - 1) <= 1e-9
    return dict(graph_probability=g.tolist(), energy=float(energy), trace=float(trace),
                mean_distance=float(sum(w * f['distance'] for w, f in zip(g, info))),
                mean_diameter=float(sum(w * f['diameter'] for w, f in zip(g, info))),
                mean_conductance=float(sum(w * f['conductance'] for w, f in zip(g, info))),
                mean_F=float(p @ F), M2=float(p @ M2),
                TV_initial=tv(g, class_mass(initial, ids, len(info))))


def hamiltonian(A, D, V, name):
    return ((diags(D - V) if name == 'L' else -diags(V)) - A).toarray()


def orbit_pure_series(H, mult, times=TIMES):
    values, vectors = np.linalg.eigh(H)
    initial = np.sqrt(mult / mult.sum())
    coefficients = vectors.T @ initial
    initial_energy = float(initial @ H @ initial)
    out = []
    for t in times:
        psi = vectors @ (coefficients * np.exp(-1j * t * values))
        trace = float(np.vdot(psi, psi).real)
        energy = float(np.vdot(psi, H @ psi).real)
        assert abs(trace - 1) <= 1e-9
        assert abs(energy - initial_energy) <= 1e-8
        out.append((abs(psi)**2, energy, trace))
    return out


def calculate(n, data, joint, full):
    basis = full_basis(data) if full else orbit_basis(data, joint)
    A, D, mult, F, S, M2, ids = basis
    info = [graph_info(g, size) for g, size in zip(data[0], data[1])]
    pure_initial = mult / mult.sum()
    graph_initial = class_mass(pure_initial, ids, len(info))
    graph_only = orbit_basis(data, False)
    A0, D0, mult0, F0, S0, M20, ids0 = graph_only
    records = []
    for b in B_VALUES:
        for K in ((-1, 0, 1) if joint else (0,)):
            V = b * F + K * S
            for name in ('L', 'A'):
                H = hamiltonian(A, D, V, name)
                hermiticity = float(np.max(abs(H - H.T)))
                assert hermiticity <= 1e-11
                values, vectors = np.linalg.eigh(H)
                eig_resid = float(np.linalg.norm(H @ vectors - vectors * values, ord='fro'))
                # Independent full-orbit or decoupled sector control.
                control = {}
                if full or K == 0:
                    H0 = hamiltonian(A0, D0, b * F0 + K * S0, name)
                    control['uniform'] = orbit_pure_series(H0, mult0)
                    if full:
                        V0 = b * F0
                        control['Gibbs'] = orbit_pure_series(H0, mult0 * np.exp(V0 - V0.max()))
                # A normalized orbit vector spans many labelled basis states. Full
                # labelled identity trace uses original diagonal of H, not its
                # quotient diagonal, which may contain intraorbit transitions.
                identity_energy = float(pure_initial @ ((D if name == 'L' else 0) - V))
                initial_pairs = [('uniform', pure_initial)]
                if full:
                    w = np.exp(V - V.max())
                    initial_pairs.append(('Gibbs', w / w.sum()))
                pairs = []
                for label, p in initial_pairs:
                    psi0 = np.sqrt(p)
                    coefficients = vectors.T @ psi0
                    pure_energy0 = float(psi0 @ H @ psi0)
                    mixed_energy0 = float(p @ np.diag(H)) if full else identity_energy
                    rows = []
                    for i, t in enumerate(TIMES):
                        phase = np.exp(-1j * values * t)
                        psi = vectors @ (coefficients * phase)
                        p_pure = abs(psi)**2
                        energy_pure = float(np.vdot(psi, H @ psi).real)
                        trace_pure = float(np.vdot(psi, psi).real)
                        assert abs(energy_pure - pure_energy0) <= 1e-8
                        unitary_residual = None
                        if full:
                            U = (vectors * phase) @ vectors.T
                            unitary_residual = float(np.max(abs(U.conj().T @ U - np.eye(len(p)))))
                            assert unitary_residual <= 1e-9
                            rho = (U * p) @ U.conj().T
                            p_mixed = rho.diagonal().real
                            trace_mixed = float(np.trace(rho).real)
                            energy_mixed = float(np.trace(H @ rho).real)
                            if label == 'uniform':
                                assert np.max(abs(p_mixed - p)) <= 1e-9
                            else:
                                assert np.max(abs(rho - rho.conj().T)) <= 1e-11
                        else:
                            # Full labelled I/d is unchanged, and class/orbit
                            # probabilities aggregate its labelled multiplicities.
                            p_mixed, trace_mixed, energy_mixed = p, 1., identity_energy
                        assert abs(energy_mixed - mixed_energy0) <= 1e-8
                        if t == 0:
                            assert np.max(abs(p_pure-p)) <= 1e-12
                            assert np.max(abs(p_mixed-p)) <= 1e-12
                        control_error = None
                        if label in control:
                            control_error = float(np.max(abs(class_mass(p_pure, ids, len(info)) -
                                                            class_mass(control[label][i][0], ids0, len(info)))))
                            assert control_error <= 1e-9
                        mixed_results = {}
                        for eta in ETAS:
                            probs = eta * p_pure + (1 - eta) * p_mixed
                            energy = eta * energy_pure + (1 - eta) * energy_mixed
                            trace = eta * trace_pure + (1 - eta) * trace_mixed
                            expected_energy = eta * pure_energy0 + (1 - eta) * mixed_energy0
                            assert abs(energy - expected_energy) <= 1e-8
                            mixed_results[str(eta)] = summarize(probs, energy, trace, p, info, ids, F, M2)
                        q0 = np.array(mixed_results['0']['graph_probability'])
                        q1 = np.array(mixed_results['1']['graph_probability'])
                        half = np.array(mixed_results['0.5']['graph_probability'])
                        assert np.max(abs(half - (q0 + q1) / 2)) <= 1e-12
                        if name == 'L' and b == 0 and K == 0 and label == 'uniform':
                            assert tv(q1, graph_initial) <= 1e-9
                        rows.append(dict(t=t, states=mixed_results, pure_vs_mixed_TV=tv(q1,q0),
                                         unitary_residual=unitary_residual, control_error=control_error))
                    max_tv = max(row['pure_vs_mixed_TV'] for row in rows)
                    pairs.append(dict(preparation=label, pure_initial_energy=pure_energy0,
                                      mixed_initial_energy=mixed_energy0, rows=rows,
                                      max_sampled_TV=max_tv, coherence_signal=max_tv > 1e-3))
                records.append(dict(b=b, K=K, model=name, hermiticity=hermiticity,
                                    eigen_residual_fro=eig_resid, pairs=pairs))
    return dict(n=n, joint=joint, full_labelled_evolution=full, labelled_states=int(mult.sum()),
                propagated_states=len(mult), graph_classes=info, records=records)


def run():
    return dict(schema=1, times=list(TIMES), coherence_fractions=list(ETAS),
                rows=[calculate(6, graph_orbits(6), False, True),
                      calculate(8, graph_orbits(8), True, False)])


if __name__ == '__main__':
    print(json.dumps(run(), sort_keys=True, separators=(',', ':'), allow_nan=False))
