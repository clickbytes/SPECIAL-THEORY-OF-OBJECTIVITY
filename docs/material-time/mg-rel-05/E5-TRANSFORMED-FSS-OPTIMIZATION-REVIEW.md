# E5 transformed-FSS bootstrap optimization review

## Exact-equivalent acceleration

Profiling the original synthetic transformed-x analysis showed about 7.1 seconds for only eight bootstrap draws. `_score` rebuilt 90,880 geometric grids and repeatedly interpolated the same training curves. The optimized analysis precomputes each graph's three fixed-window curve fits once per run and batches training interpolation while preserving the original two-stage log/log interpolation and arithmetic mean across normalized training curves.

Parity was checked on the same seeded 200 whole-history resamples. The optimized 200-draw confidence limits agree with the reference to floating-point tolerance (`atol=2e-14`); a direct first-draw comparison also agrees to numerical precision. Runtime fell from about 105 seconds to 8.76 seconds (about 12x). The fit refits dimensions and prefactors on every whole-history draw. Histories remain the resampling unit across both rules, roots, all observables, and held-out rows.

The 10,000-draw synthetic run completed in 356.69 seconds. Sampled resident memory was about 40 MiB, far below the 3 GiB cap. The run is a 10,000-resample interval over only eight synthetic history blocks, not 10,000 independent histories.

| Observable | Mean relative RMSE | 95% whole-history bootstrap interval |
| --- | ---: | ---: |
| Volume | 0.02992 | [0.01749, 0.04195] |
| Return | 0.01878 | [0.01038, 0.02645] |
| MSD | 0.01324 | [0.00408, 0.01518] |

These are synthetic descriptive scores; no pilot criterion or equivalence claim is evaluated.

## Coverage accounting

The synthetic coverage check has 34 expected held-out C graph rows per observable, 33 with at least four fixed-window points, and 32 scored on a common transformed-x domain. One row remains `UNRESOLVED_SHORT_FIXED_WINDOW`; one is retained as `UNRESOLVED_NO_COMMON_DOMAIN`. Minimum training reference counts are 128 for volume and 96 for return and MSD. Reference support is reported without promoting a one-reference case to a pass. These counts come from the deterministic current-code point pass and are appended to the 10k numeric artifact; they are independent of the bootstrap draws.

## Limits

- The generator is an exact power-law fixture with mild history-level dimension variation. It does not calibrate noisy estimator fits, finite-size saturation, or model misspecification.
- The 10k artifact's numerical run used a prior source revision; the optimized current code was checked for 200-draw parity against the reference and the deterministic point coverage was recomputed. The correction JSON records the original run source hash and this provenance explicitly.
- The synthetic set contains eight histories. More bootstrap replicates reduce Monte Carlo error in quantiles, not uncertainty from the small number of independent history blocks.
- This remains analysis-only; it does not read pilot, blind, or holdout data and does not change frozen runtime or criteria.

## Reproduction and hashes

```bash
python docs/material-time/mg-rel-05/e5_transformed_fss_optimized.py --replicates 200
python docs/material-time/mg-rel-05/e5_transformed_fss_optimized.py --replicates 10000
```

Current optimized script SHA-256: `52a2bf04db483e40344db4b34d2517fdcde6b6cd89bd8137955007974ee7fa2b`
Current 200-draw parity/coverage JSON SHA-256: `45855913237573c92e195fb9a4cc419fc92c7ce0e238c9c73493066c75a28427`
Corrected 10,000-draw JSON SHA-256: `b366f8317293e073cf86824ff6394b5d4d28fe0e672cd6dcb5996d799df7c260`
