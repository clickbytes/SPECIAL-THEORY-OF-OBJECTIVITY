# MG2-06 conditional small-system controls

**DERIVED / COMPUTED / CONDITIONAL.** Model MG2-CONTINUOUS-RESERVOIR is a separate continuous field dynamics on a degree-preserving graph. The mathematical and switch controls pass on the two prescribed six-vertex gadgets. The fixed-graph integration screen fails at the two main time steps. Larger graph evolution remains pending geometry and criticality prerequisites and the numerical control.

The [derivation](../MG2-04/MG2-06-mathematics.md) establishes positivity, fixed-graph energy conservation, independent shift symmetries and conservation of both total momenta. The two positive-frequency branches of the linearization have the exact ratio 2, because the quartic interaction does not enter the Hessian at zero field. This is a counterexample to generic equal propagation coefficients from adding an interaction. The derivation also gives an invertible, energy-conserving local edge switch with a nonnegative central edge energy store.

## Numerical exact-model controls

All 32 cells combine D/T, four initial seeds, lambda=0/1 and both prescribed energy densities on the six-vertex graphs. These are unit-duration FP64 numerical controls with the frozen [execution supplement](EXECUTION.md). Each tests finite-difference forces, symmetries, graph degree and connectivity, energy bookkeeping, reversal and rejection. There were no rejected cells.

| Check | Result |
|---|---:|
| Maximum absolute finite-difference force error | 9.32e-11 |
| Maximum independent shift error | 6.66e-16 |
| Maximum magnitude of total force in either field | 4.44e-16 |
| Linear positive frequency ratio error | 0 |
| Standard reservoir switches accepted | 32/32 |
| Minimum resulting standard reservoir energy | 0.044246 |
| Maximum standard switch relative energy error | 3.70e-16 |
| Maximum sufficient-reservoir switch relative energy error | 1.85e-16 |
| Maximum round-trip reservoir difference | 2.78e-17 |
| Forced positive-cost, zero-store rejections | 32/32 |

All local operations retain connectivity and degrees. The reverse switches return the same edge set and store assignment. The initial degrees and field values remain fixed during a switch. Negative available energy produces a rejected proposal whose state is identical to the input.

## Fixed-graph numerical failures

The preregistered relative energy drift maximum is 1e-4. Across the 32 cells, the recorded maximum drift over the unit-duration run is:

| dt | Passing cells | Largest relative energy drift |
|---:|---:|---:|
| .02 | 0/32 | 6.43065e-4 |
| .01 | 8/32 | 1.60837e-4 |
| .005 | 32/32 | 4.02092e-5 |

The factor-of-four decrease when halving dt is consistent with the second-order integration scheme. Total momentum drift stays below 2.8e-15. The finest validation step passes here, but the two main steps do not meet the protocol criterion jointly. The next discriminating numerical work would need an individually frozen finer-step convergence protocol on larger systems once geometry and criticality prerequisites permit it. The model's continuous energy-conservation identity remains distinct from the numerical error criterion.

## Remaining work

No Poisson topology-schedule trajectories or 174-, 1038-, 6222-node field tests have been executed. G1/G2 and MG2-05 do not yet justify the full dynamics stage. The numerical screen also independently blocks escalation at the prescribed main time steps. Consequently behavior of evolving graph structure, stability, trap formation and independent propagation remains OPEN.

The [results](results.json) retain each cell, all 96 fixed-graph trajectories and their pass/fail statuses, and the pending matrix. [Implementation](run.py) reproduces these controls with the command:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python run.py
```
