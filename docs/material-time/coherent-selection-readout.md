# MG04–05 — exact coherent graph/qubit selection

2026-12-19 · COMPUTED / independently checked finite implementation. [Frozen protocol](coherent-selection-protocol.md) · [Code](coherent_selection.py) · [Results](coherent-selection-results.json). The source is STO f958ecc3. No physical scale, continuum geometry, clock or Lorentz symmetry inferred.

## Findings

The coherent kinetic rule changes graph occupation even with identical graph and spin potential inputs. The exact enumeration includes all connected labelled cubic graphs for n=4,6,8, with n qubits in the joint sector. Vertex permutations were quotiented using normalized orbit sums; multiplicities are included in classical probabilities and matrix elements. The joint basis at n=8 represents 4,945,920 labelled states with 247 invariant orbit states.

| n | graph states | joint states | invariant graph classes | invariant joint states |
|---:|---:|---:|---:|---:|
|4|1|16|1|5|
|6|70|4,480|2|23|
|8|19,320|4,945,920|5|247|

There are 144 Hamiltonian calculations (48 parameter cells × 3 rules). RK ground probabilities agree with the specified classical reference to maximum 3.76e−11 absolute error; maximum ground residual 7.94e−14, maximum symmetry residual 3.56e−15. For b,K=0 the L rule recovers uniform graph weights. The A rule includes a kinetic preference associated with uncorrected move degree. The K=0 graph marginals factorize in every tested joint rule. Full-space direct eigenvalue controls agree with orbit L at b=.25,K=0 for n=4 joint and n=6 graph-only. The n=14 graph-only extension is a separate experiment.

A different most probable graph class (both classical and candidate top-two margins >1e−6) occurs in 14 of 48 L cells and 14 of 48 A cells. In the n=8 joint subset it occurs in 10/12 for each model. Example at n=8, b=1,K=−1: classical top probability margin .9611 favors cube; L shifts to class 1, A to class 4 with total-variation distances .9016 and .8247 from classical. Mean graph distances in L/A are 1.6255/1.6082. At b=4,K=0 classical puts nearly all weight on cube, whereas L/A concentrate much less and favor another compact class. The same change is present without spin coupling. These are selection differences within graphs of eight vertices, not a phase diagram. The observed preference does not satisfy MG06's geometric scaling gate.

**Independent review:** a separate worker explicitly assembled the full labelled transition matrices and normalized orbit embeddings for n=4,6, with and without spin. The maximum projection residual was 1.74e−13; the maximum invariance residual 6.66e−16. The exact orbit-flux identity m_i C_ij=m_j C_ji follows from symmetric moves. Within-orbit transitions correctly enter the projected matrix and cancel where required in L/RK kinetic terms. A positive quotient ground vector extends to a positive full-space ground vector for these stoquastic operators by Perron–Frobenius comparison. Full-space ground uniqueness and gaps outside the invariant sector are not established by that argument. Reported gaps are quotient gaps. A finite-temperature trace in the full labelled space must not be replaced with this ground-state quotient trace.

## Reproduction

Run in the current directory with Python 3.13.5, NumPy 2.2.4, SciPy 1.15.3 using one BLAS thread:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 300 python coherent_selection.py > /tmp/coherent-selection-replay.json
cmp coherent-selection-results.json /tmp/coherent-selection-replay.json
```

Two successful executions were byte-identical. An initial run could not invoke `/usr/bin/time` because it was absent. The subsequent attempt hit ARPACK starting-vector stagnation when the uniform start was an exact eigenstate. The numerical fix uses dense diagonalization through 512 invariant states and a deterministic seeded positive start otherwise. No Hamiltonian, parameter, or acceptance threshold changed. Both initial unsuccessful attempts therefore remain recorded. Protocol frozen locally, SHA-256 `dda7a27b74373ac6ba38f4e3b450a554d1541bb4733eb4a1190935cb6caf5711`; code `e567b6b016a233aaeb768210e07a6a76cd91b0b1cbae3e853f0cef92fce304c7`; results `886467c792b94ea601533c1b365df7a3365be300d1ba1aad7052cbf03b1a1a04`. Same-environment replay and the independent labelled-space operator check are distinct evidence.

**Decision:** proceed with finite-size comparison of genuine non-RK dynamics and with the entropy obstruction tests. Preserve the earlier 0/120 geometry-gate result. No new empirical result or change of postulates.
