# REC01 independent verification

2026-12-20. The [predeclared recovery tests](../recovery01/PROTOCOL.md)
do not establish recovery in either intervention. The independent
[reconstruction](audit.py) consumed the recorded arrays and verified
[all four contrasts](verified.json). This checks measurement and inference
on shared data. It does not create independent growth histories.

For all 240 graphs the audit recomputed ball volumes using Boolean
powers of I+A, F64 by non-tree paths of a breadth-first tree and
interface counts using per-vertex degrees. The generalized eigenproblem
(D−A)v = λDv with shift −1e-6 matched the reported normalized gaps
to relative error at most 9.91e-12. The two gap methods share ARPACK.
The controls include exact spectra of the path and cycle. Root-paired
estimates, bootstrap intervals using resampling multiplicities and
256 exact sign patterns with Holm adjustment reproduced all reported
values within 1e-13.

A fixed-footprint graph switch under tail extension preserves the absolute
sum of ball errors over the original vertices while all-vertex mean absolute
error falls as 1/N. Synthetic tests distinguish this dilution pattern from
active correction, growth without feedback, unchanged arms and mixed
outcomes. For the actual topology shock the mean unnormalized Frobenius
numerator over original vertices rose from 759.882 at g3 to 2168.270 at
g4 and 2226.272 at g5. These means depend on volume scale. The decrease
in normalized error alone would therefore be a poor recovery criterion.

The memory replay mismatch has an exact null under shared parent slots.
If M is the active edge count, the next expected mismatch count is
(1−1/M) times its current value. The selected slot disappears and all
six children have control births. Thus expected passive T equals initial
T times 216/M times the product of (1−1/m) over all preceding insertion
sizes m from 216 in steps of five. This decays faster than fixed-footprint
dilution. The audit propagated the actual surviving mismatch mask through
every swap-pop operation and matched all stored passive tag mismatches.
A positive feedback contrast is sensitive to how randomness is paired.

Run from this directory in Bash.

```bash
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
ulimit -v 3145728
python -m pytest -q test_controls.py
python audit.py
sha256sum -c SHA256SUMS
```
