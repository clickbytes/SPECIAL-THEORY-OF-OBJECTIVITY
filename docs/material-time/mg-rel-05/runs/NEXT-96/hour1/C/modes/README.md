# ARC-C3 · The gap ratio overpredicts higher ordered modes

The far/local heat factor falls from 2.80 for the slowest mode to
1.21 for the eighth. The predeclared eighth-to-first factor ratio
is **0.434 [0.365, 0.520]**. Its entire interval falls below 0.90,
supporting that forecast and contradicting a common rate factor
anchored to the spectral gap within ±10%.

![Ordered heat rates, wave frequencies, relative factors and subspace overlaps](modes.png)

The [protocol](PROTOCOL.md) was frozen at `de2c7a07` after the gap
and short returns were known. These are the same [128 passive g6
graphs](../continuation/README.md) from 32 archived g3 histories,
two roots and one paired continuation each. No additional sample
was generated. [Scores](summary.json) include marginal and family
percentile intervals. Brackets below use 20,000 paired whole-history
bootstrap replicates with Bonferroni adjustment for 27 quantities
and nominal family coverage of 95%. Extreme quantiles rely on about
19 replicates per tail. Precision of the endpoints is limited.

| Level | Far/local heat rate | Wave frequency | Heat factor / first factor |
|---|---:|---:|---:|
| 1 | 2.801 [2.330, 3.320] | 1.674 | 1 by definition |
| 2 | 2.035 [1.755, 2.362] | 1.427 | .727 [.592, .903] |
| 3 | 1.640 [1.452, 1.832] | 1.281 | .586 [.479, .729] |
| 4 | 1.458 [1.338, 1.603] | 1.208 | .521 [.422, .655] |
| 5 | 1.335 [1.245, 1.449] | 1.155 | .477 [.388, .586] |
| 6 | 1.275 [1.199, 1.371] | 1.129 | .455 [.375, .552] |
| 7 | 1.240 [1.179, 1.310] | 1.114 | .443 [.368, .539] |
| 8 | 1.214 [1.159, 1.278] | 1.102 | .434 [.365, .520] |

Levels 3–8 all lie below the lower tolerance boundary. Level 2 remains
unresolved because its interval reaches 0.903. The point estimates
decrease in order. Adjacent decreases were not tested separately.
The ordered heat factors use lambda. The wave factors use sqrt(lambda)
and inherit the same spectral evidence. No long-time wave response was
measured here. Differences from ARC-C2 interval endpoints follow from
a different bootstrap stream and a larger comparison family.

## Subspaces and checks

The [projection score](METHOD.md) is the mean squared cosine of principal
angles in common degree-normalized coordinates. It averaged .288
[.215, .365] at rank 1, .436 [.384, .499] at rank 2, .571 [.538, .602]
at rank 4 and .724 [.702, .747] at rank 8. The broadest measured slow
subspaces share more direction on average than the slowest single
vectors. This does not identify a unique corresponding eigenvector.
None of the 64 pairs required withholding a rank for unresolved spacing.

Each [checkpoint](records/) records both shifts, residuals, numerical
overlaps and observed comparisons. The largest relative discrepancy
between shifts was below 2.26e−10. Maximum relative residual was below
6.43e−8 and same-graph projector error below 3.25e−14. The
[independent audit](audit.json) used degree-weighted inverse iteration
on all four history 1 graphs. The largest relative eigenvalue difference
was below 9.44e−11 and the largest squared sine of a principal angle
below 2.09e−14. Direct resampling confirmed all 27 summaries and
intervals within 5.56e−15. Measured computation took 217.5 seconds
summed over histories, peaking at 175,144 KiB VmHWM.

A useful follow-up would measure overlaps with specific localized
sources at times near inverse gaps. This would connect the shifted
spectrum to actual returns without assuming that each source strongly
excites the slowest mode. The comparison here tests the frozen
first-mode anchor only, in this passive g6 design.

## Reproduce

From this directory use the C1 environment. Matplotlib is needed
only to regenerate the figure. The run command checks existing
checkpoints and recomputes missing ones. To time a clean run, omit
records and summary.json in a disposable copy. Timings and last digits
can vary with machine and numerical libraries.

```bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
sha256sum -c INPUTS.sha256
python -m pytest -q test_modes.py
python measure.py
python audit.py | cmp - audit.json
python plot.py
sha256sum -c EVIDENCE.sha256
```
