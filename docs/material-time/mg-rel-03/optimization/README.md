# Nested SLQ performance review

Preserved experiments for MG-REL-03 A4 spectral continuation. The direct original recurrence remains the reference. Evidence status is numerical-method validation on archived graphs using identical probes.

## Fused C candidate (rejected)

The `fused.c` implementation uses FP64 CSR Lanczos, explicit zero projection and four partial dot-product sums. `build.sh` builds a disposable shared library with contraction disabled and no fast-math. `bench.py` measured the first 512-step g7 h101 lineage probe at 2.685 s original and 1.431 s fused; maximum absolute errors in P and K were 3.87e-13 and 3.20e-13. Full spectra exposed larger discrepancies at the high-order tail even though all four masks, stage counts and plateau endpoints matched exactly. The frozen acceptance criterion in [VALIDATION_PROTOCOL.md](VALIDATION_PROTOCOL.md) therefore rejects this candidate. This decision stands regardless of later prefix-only validation.

| Archived cell | Archived job s | Fused spectrum s | Largest absolute discrepancy |
| --- | ---: | ---: | ---: |
| g7 h101 lineage base | 263.517 | 103.235 | 1.736e-5 |
| g6 h101 lineage base | 21.050 | 9.730 | 1.448e-5 |

See `validation-g7.json` and `validation-g6.json` for each per-stage field and mask discrepancy. The runtime figures are contextual, because archived times include graph/job setup and observed system load can vary. The main scientific criteria remain unchanged.

## Exact-prefix candidate

`exact_prefix.py` preserves the reference operations and reduction order, retains the per-probe Lanczos state at 512, and resumes it at 513 only if the existing nested-mask criterion requests a second stage. The original implementation repeats those same first 512 steps for every probe. `fast_spectrum.py` preserves the original two-order postprocessing; the normal `depth_extension.job` entry point retains the zero-mode residual check, graph identity and degree matching checks, snapshot provenance, and atomic writes.

Run the validation with one BLAS thread, from this directory. The candidate does not require the C shared library.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python validate_prefix.py g6-shuffle
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python validate_prefix.py g7-random
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python validate_prefix.py g7-lineage
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python validate_prefix.py g6-T
```

Archived jobs include setup overhead. This method saves one repeated 512-step prefix of a 1536-step two-stage measurement, with no recurrence savings in one-stage controls. The retained per-probe state increases peak vector memory. No reduction reassociation, quadrature tolerance, convergence condition or random seed stream changes are made.

| Archived cell | Archived job s | Prefix spectrum s | Stages | Max abs discrepancy |
| --- | ---: | ---: | ---: | ---: |
| g6 h101 shuffle base | 18.432 | 15.947 | 2 | 0 |
| g7 h101 lineage matched random | 94.890 | 94.939 | 1 | 0 |
| g7 h101 lineage base | 263.517 | 170.958 | 2 | 0 |
| g6 h101 pure T base | 20.380 | 15.310 | 2 | 0 |

All four archived comparisons pass the predeclared full-grid acceptance criterion, with bit-identical stage counts, masks, plateau and all archived numerical arrays including uncertainty fields. Direct P and K checks on the first g6 shuffle and pure-T probes also match exactly at both stages. The maximum zero-mode residual across the four graphs was 2.151e-16; the sampled probe norm error was at most 4.67e-15 and the zero-mode overlap at most 3.66e-17. Sampled Ritz minima were positive. See `residual-controls.json`.

Once adopted in the continuation protocol, the standard `depth_extension.job` can be invoked with this explicit wrapper:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python prefix_job.py HISTORY GENERATION BRANCH TAG
```

The wrapper preserves the existing archived-output check and records the solver source and driver SHA256 in each new spectrum. Running it against the completed g6 h101 shuffle base left its archived JSON SHA256 unchanged.

Reference software environment: Python 3.13.5, NumPy 2.2.4, SciPy 1.15.3, x86_64, GCC 14.2.0. Git source revision at the start of this checkpoint `a2393ed1f50167724ecc8c143da185919e3247d5`. See `sources.sha256` for the precise solver and dependency hashes, `fused-evidence.sha256` for the archived fused-test inputs, and the per-cell `prefix-*.json` for archive and snapshot SHA256 references. All tests are single CPU-thread FP64.
