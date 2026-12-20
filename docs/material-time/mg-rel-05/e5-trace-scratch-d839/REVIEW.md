# D839 independent numerical review

2026-12-20, base a04867892a6ebadeddc9cfc38e8493800ab18d9a plus the
concurrent [B0 scratch generator](../b0_transfer.py). These are synthetic
controls only. No campaign or held-out data were used for estimation.

## D2 — A computed gap can be the wrong eigenvalue

The [independent calculation](omission.py) regenerates B0 TD root 0,
uses a signed edge incidence matrix and solves the generalized pencil
BBᵀ x = λ D x for the first three modes on 174 vertices. This avoids
the production Laplacian constructor and ARPACK. [Recorded values](omission.json)
show both frozen E6 calls returning the third eigenvalue despite COMPUTED.

| g3 | Independent second | Independent third | Frozen reported | Fast reported |
|---|---:|---:|---:|---:|
| base | 0.0016126593 | 0.0033283250 | 0.0033283250 | 0.0016126593 |
| 10 | 0.0016454416 | 0.0037320744 | 0.0037320744 | 0.0016454416 |

Small residuals certify the returned eigenpairs but cannot establish
their indices. This is a counterexample to trusting the baseline status,
without an incidence estimate across jobs. The baseline uses no explicit
start vector. Reproduction can depend on library version and call order.
The [20 additional connected controls](results.json) at n = 10, 32, 64,
128 compare the fast solver to a dense normalized spectrum. Maximum
relative gap error was 1.83e-14 or less.

**Disposition.** Keep immutable frozen outputs. Audit nested E6 separately
before using relaxation. Invalidate missing or nonfinite eigenpairs,
disconnected inputs and absent null modes. Require a positive gap g,
|λ₁| < min(1e-12, 1e-4 g), both residuals below min(1e-10, 1e-4 g).
For future runs check the null vector against normalized square-root degree
up to sign and use distinct starts and shifts with relative gap agreement
within 1e-7. Escalate g ≤ 1e-12 for higher precision validation. These are
proposed numerical safeguards, not new scientific margins. A verified
null mode alone cannot guarantee that no lower positive mode was missed.
Apply an approved versioned correction before substituting estimates.
Frozen probe admission and admissibility of a specific E6 metric are separate.

## D2 — Trace calibration

[Independent references](control.py) use Fourier eigenvalues for the
96 × 96 square torus and exact depth orbit populations for a complete
12-level binary tree (4,095 vertices). Direct transition diagonals verify
both constructions on small controls. [Driver](check.py) and [raw results](results.json)
compare three probe streams per topology, including uniform and stationary
weighting. All six trials passed the existing scratch validator on all
13 time points. Maxima across source measures and streams follow.

| Control | Relative RMSE | Relative finite-window slope error | Relative CI width | Max absolute error 32 / 128 |
|---|---:|---:|---:|---:|
| Torus | 1.5984% | 0.7392% | 2.4765% | 0.0004132 / 0.0002276 |
| Tree | 0.6303% | 0.3094% | 1.8062% | 0.0013123 / 0.0006283 |

These are conditional Monte Carlo checks. Three streams cannot establish
unbiasedness. Neither control stresses the threshold boundary. The
absolute-error gate still requires preregistration. The one-row negative
control changes selection_complete to true and recomputes the checksum.
The synthetic verifier accepts the incomplete selection. Recompute the
exact 160-key set, uniqueness, budget and completeness before any release.
The [prior review](../E5-TRACE-WORKER-FOLLOWUP-INDEPENDENT-REVIEW.md)
also requires threshold stress, enforced thread and cost limits, size-scale
calibration and an audited production adapter. Trace remains blocked.

## D0 — Recovery and power

68 focused tests passed including synthetic process kill/restart, corrupt
states, dependency propagation, locking, trace and power guards. The
[power requirements](../E1-PRIMARY-POWER-PLAN.md) still need complete
paired outcomes for eight histories, both root contrasts, both composition
variances, eight arm probabilities and explicit design inputs. No power
estimate or held-out release follows. Existing [literature scope](../UNIVERSALITY-LITERATURE-REVIEW.md)
remains applicable. This numerical review makes no novelty claim or new
literature search.

Run from the MG5 directory with the [input and output hashes](review.sha256).

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
ulimit -v 3145728
sha256sum -c e5-trace-scratch-d839/review.sha256
python -m pytest -q test_campaign_recovery.py tests/test_e5_trace_manifest_worker.py tests/test_probe_acceleration.py tests/test_campaign_cached.py tests/test_pilot_review.py
python e5-trace-scratch-d839/check.py
python e5-trace-scratch-d839/omission.py
```
