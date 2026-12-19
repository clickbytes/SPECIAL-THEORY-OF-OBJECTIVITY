# MG2-07 conditional two-sector harmonic control

**COMPUTED / CONDITIONAL.** A fixed graph with lambda=0 gives two independently excitable sectors with exactly unequal frequency and propagation coefficients. This control uses the supplied synchronous D/T grammar at generation 3 and a matched path, all with n=174. The full coupled dynamical comparison remains gated.

In the mass-normalized coordinates u=D^(1/2)q, the field equation is u''=-J L_normalized u. The exact propagator for zero initial momentum is cos(tau sqrt(J L_normalized)). The two response matrices are diagonal in sector space, with zero cross-response, and the t-sector solution at tau equals the s-sector solution at 2 tau after matching initial displacement. No physical time calibration is supplied.

## Numerical controls

Both independently applied local displacement amplitudes 1e-4 and 5e-5 give identical normalized squared-displacement response curves for both sectors. Independent first-order sparse matrix-exponential calculations agree with the dense eigendecomposition to a maximum relative amplitude error 2.88e-15 across all graphs and sampled check times.

| Graph | Lowest positive omega_s | Lowest positive omega_t | Ratio | Complete projector ranks |
|---|---:|---:|---:|---|
| D | 0.0373430 | 0.0746861 | 2 | 9, 18 |
| T | 0.0406791 | 0.0813581 | 2 | 8, 16 |
| path | 0.0128405 | 0.0256811 | 2 | 8, 16 |

All dense eigensolver residual norms are below 5.47e-15 and projector idempotence errors below 6.67e-16. The D projector ranks must extend past the requested eight and sixteen eigenvectors to complete the degenerate eigenspaces. The analytic mode frequencies also agree with the discrete Fourier peak of a separately evaluated pure-mode trace spanning eight periods, with zero numerical ratio error.

## Independent local response

Sampled first-passage times depend on the response threshold and graph radius. The control uses mass-normalized squared displacement outside the ball divided by the total squared displacement. At radius 16, the first sampled 5% threshold is:

| Graph | s sector | t sector |
|---|---:|---:|
| D | 25.525 | 12.775 |
| T | 70.225 | 35.125 |
| path | 23.325 | 11.675 |

The time-grid brackets have width .025. The entire rescaled local-response curves agree at shared points exactly in this calculation; the characteristic coefficient ratio stays at 2. The T graph does not reach the 10% response threshold outside radius 16 in either sector through tau=128. Both amplitudes retain this unavailable result. All threshold brackets, response curves, graph hashes and eigenspace diagnostics are retained in [results.json](results.json).

The response ratio is inherited from the assumed microscopic coefficients. There is no evidence for a common propagation coefficient here. Graph response differences also depend on bottlenecks, radius and threshold; the finite histogram does not determine a spatial scaling exponent.

## Gating

This fixed-graph noninteracting example exercises the exact control in MG2-07. It leaves the fully nonlinear trajectories, topology change, independent history and size scaling, and simultaneous G3 criteria OPEN. The sampled local-response window of 128 is distinct from the separate analytic mode-trace window; a low-frequency estimate from that local window alone is not claimed. A common effective cone or physical Lorentz symmetry cannot be inferred. No additional dynamics or geometry gate was promoted.

Reproduction in the packet directory:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python run.py
```

[Protocol](PROTOCOL.md), [conditional execution specification](EXECUTION.md), [implementation](run.py).
