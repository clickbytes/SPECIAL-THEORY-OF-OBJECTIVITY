# ARC-C1 · A short heat fit misses the g3 wave

The single heat-based clock failed for g3 waves, and no size showed a
clear benefit over leaving probe time unchanged.

This is an exploratory test on [archived REC05](../../../../../recovery05/PROTOCOL.md).
The [protocol](PROTOCOL.md) was committed at `ea80edd5` and the
[training forecast](training.json) at `66d9dd8a` before scoring.
Earlier analyses had already used these histories' gaps. Neither the
archive nor the 16 scoring histories are a fresh blind pool. The C5
transfer test on g6 remains separate.

## Short returns

One heat factor per generation maps local passive time to far passive
time. Training used histories 1–16 and scoring used 17–32, retaining
both roots and the same eight g3 source IDs within each history through
g5. The intervals below come from 20,000 shared history bootstrap
resamples of the scoring group, conditional on the fixed fit. Central
Bonferroni percentile intervals cover 39 summaries at nominal family
95%. With 16 histories and around 13 bootstrap draws per extreme tail,
these bounds can be unstable and have no exact coverage guarantee.

| Size | Heat fit | Heat NRMSE | Lazy walk NRMSE | Signed wave NRMSE |
|---|---:|---:|---:|---:|
| g3 | 1.025 | .02888 [.02036, .03729] | .01615 [.01290, .01935] | .23464 [.20512, .27106] |
| g4 | 1.000 | .02030 [.01071, .03206] | .01397 [.00737, .02147] | .08342 [.05821, .10763] |
| g5 | 1.000 | .01341 [.00762, .01849] | .01093 [.00532, .01604] | .05575 [.03183, .07924] |

The predicted heat factors fell within [0.90, 1.10]. The g3 wave
prediction missed the 0.10 loss bound. Its excess loss versus unity
was +.12244 [.08752, .16016]. A separate wave fit selected unity
and still gave a point loss of .11220. The g4 wave interval crosses
the bound. The g5 wave and all walk and heat intervals stay below it.
The g3 heat improvement versus unity was uncertain, with loss difference
−.00420 [−.00760, .00061]. For g4 and g5 all fits equal unity by
construction of the grid optimum. Low error there needs no dilation.

## Slow modes on the same scoring graphs

| Size | Heat rate ratio | Lazy walk decay ratio | Wave frequency ratio | Heat minus wave |
|---|---:|---:|---:|---:|
| g3 | 3.542 [2.851, 4.285] | 3.545 [2.853, 4.291] | 1.882 [1.688, 2.070] | 1.660 [1.162, 2.215] |
| g4 | 3.507 [2.796, 4.518] | 3.508 [2.797, 4.519] | 1.873 [1.672, 2.126] | 1.635 [1.124, 2.393] |
| g5 | 3.295 [2.599, 4.270] | 3.295 [2.599, 4.270] | 1.815 [1.612, 2.066] | 1.479 [.987, 2.204] |

All entries use geometric means of paired far/local ratios or
differences of those means. The wave frequency ratio is algebraically
the square root of the heat rate ratio. This source-independent
comparison follows from the slow eigenvalue, without measuring any
long-time front. Its difference from short returns is expected when
sources give little weight to that mode. No measurement here decomposes
the actual source weights at g5.

The [operator identities](IDENTITIES.md) explain why short fits gravitate
toward unity and give two exact ways to average other processes into
heat. The full short-return mismatch cannot be inferred from its initial
derivative. A next test could match the local second moment and then
compare the remaining response with the source overlap of low modes.

## Complementary source-locality diagnostic

The coordinator's [separate analysis](../../Q/return-locality/PROTOCOL.md)
covers all 32 archived histories. If r is distance to an edited endpoint
along edges common to both arms, a closed walk using an edit needs at
least 2r+1 steps. Hence equal degrees guarantee identical lazy returns
through 2r. The [coverage table](../../Q/return-locality/summary.json)
puts the g5 guaranteed fraction at 94.93% of all vertices through eight
steps and 81.86% through sixteen. Among all original g3 vertices those
fractions are 58.51% and 37.32%. Neither denominator is ARC-C1's sample
of eight original sources per history in the scoring half. These are
sufficient guarantees for lazy walks. They do not imply exact matching
of the full heat and wave returns.

## Evidence and reproduction

[Scores](scores.json) include marginal and family intervals.
[Predictions](predictions.csv) retain 1,152 scoring rows, predicted
minus observed residuals, gaps and alternatives. The [evaluator](returns.py)
uses sparse Chebyshev recurrence and direct lazy steps. On the C1
fixtures the maximum spectral discrepancy was below 1.78e−15.
Truncation at degree 48 versus 64 gave zero observed FP64 difference.
An [independent dense check](test_returns.py) verified every g3 wave
residual and aggregate loss within 1e−12 on the same archived graphs.
A second run reproduced all saved numerical files byte for byte.

From this directory on the C1 environment, run

```bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
sha256sum -c INPUTS.sha256
python returns.py train
sha256sum -c FORECAST.sha256
python returns.py score
python -m pytest -q test_returns.py
sha256sum -c EVIDENCE.sha256
```

Files are immutable on repeat. A changed environment may perturb last
digits and fail byte checks. Preserve the originals for comparison.
