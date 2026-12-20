# ARC-C2 · Prospective conditional g6 check

20 December 2026. A separate exploratory continuation of [ARC-C1](../archived/README.md).
The [REC05](../../../../../recovery05/PROTOCOL.md) g3 graphs and earlier
results are known. Forecasts below concern one fresh continuation per
history, conditional on those g3 starts. This is neither the Q1 study
nor C5. No direct or indirect access to pilot, confirmation or blind
artifacts. No replacement history, outcome-based subset or extra repeat.

## Fixed inputs and forecast

Use h=1..32 in order, roots 0 and 1, all archived g3 control and both
passive arms. PCG64 seed entropy [0x4e394346,h,s], s=0,1,2,3 for slots,
inheritance, innovation and sorted-neighbor index. The namespace differs
from B3 and REC05. A case-insensitive search of tracked MG5 Python, JSON
and Markdown for 0x4e394346 and 1312375622 before writing found no match.
Stream 0 draws int32 indices with upper bounds 216,221,...,46651. Each
other stream draws 9,288 independent uniforms. Share these arrays across
roots. Select untreated births by the REC05 candidate TD rule. Replay
the same slots and births onto the local and far passive g3 graphs.
One fresh g6 path per root shares the same history-level randomness.
No continuation of the archived g4 or g5 states.

Keep the eight original g3 probe IDs per history in ARC-C1's locked
training file. Freeze alpha=1 for all processes and all histories from
the g5 ARC-C1 result. No g6 training or factor optimization. At ticks
2,4,6,8 score source-averaged diagonal returns for heat, lazy walk and
signed zero-velocity wave with kappa=1, with exactly the normalized
operators of ARC-C1. Predict each far vs local NRMSE below 0.10. NRMSE
is square root of the sum of squared local minus far differences divided
by sum of squared far values over histories, both roots and all ticks,
after averaging sources. It tests short local agreement at unity.
No improvement over unity can be tested by this design.

For the slow mode, predict geometric mean far/local heat rate ratio >1
and heat factor minus wave factor >0. Report all three ratios using
lambda, −log1p(−lambda/2), sqrt(lambda). A positive heat-wave difference
is implied by a heat factor above one and supplies no independent
confirmation. One operator does not represent a universal physical clock.

Report 20,000 paired whole-history bootstrap draws using PCG64 entropy
[0x4e394346,0,4], 32 histories with replacement retaining roots, arms,
sources, processes and ticks together. Report 95% marginal and central
(1−.05/7) Bonferroni percentile intervals for the three losses, three
rates and one difference. A full simultaneous interval on the predicted
side meets the forecast in this sample. An interval wholly opposite
contradicts it. Otherwise unresolved. The bootstrap describes variation
across the 32 paired starts and their one realization each. It cannot
estimate path variance at a given start or correct prior selection.
No p tests or promotion of U-level claims.

## Accuracy, cost and preservation

Use [kernel.py](kernel.py), independent Python untreated growth with
swap-delete and endpoint-ordered motifs. Require all degree sequences
equal across the three graphs, graph sizes correct, simple connected
passive graphs and matching archived input hashes. Use ARC-C1's sparse
Chebyshev evaluator (degree 64 versus 48 within 1e−10) and small spectral
controls. Use sparse normalized gaps at shifts −1e−8 and −1e−9. Require
shift agreement within 1e−7 relative, scaled eigenvector residual below
1e−6, constant mode overlap below 1e−6 and zero eigenvalue within 1e−11.
Use the first shift for scoring. Preserve seeds, slot and birth hashes,
edge hashes, all predictions, gaps, times and errors. Keep immutable
history checkpoints. Any missing or failed pair blocks aggregate scoring.

[Preflight](benchmark.json) verified 384 archived graph reconstructions
at g4/g5 from g3, including exact tags and untreated births. The existing
C2 synthetic g6 graph took 0.322 s for returns and 0.515 s for two shifts.
Mock expansion of a synthetic triplet took 0.259 s. At 64 triplets and
128 scored graphs the linear estimate is 124 s without contention or
retries, peak preflight VmHWM 104,756 KiB. Plan 10 minutes with one BLAS
thread and 3 GiB VM. Never reduce coverage based on measured responses.
Stop for Q review on numerical failures. No release without Q approval.
