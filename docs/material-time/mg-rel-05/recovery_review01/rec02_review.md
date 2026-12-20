# REC02 independent replay and coupling identity

2026-12-20. The [coupling experiment](../recovery02/PROTOCOL.md) identifies
sensitivity of paired errors to random-number coupling. Equal marginal
growth laws do not imply equal joint errors between two trajectories.

Write p and q for conditional D probabilities in the control and alternate
arm. For parent x and adjacent mean y, copying after rejection and no flip
contributes 3y/8, inheritance contributes x/2 and innovation contributes
(1−x)/8. All probabilities lie in [1/8, 7/8]. Conditional on a control D,
the alternate D probability is min(1,q/p). Given a control T it is
max(0,(q−p)/(1−p)). Averaging gives q, with disagreement |p−q|. No coupling
can improve that one-step bound because the difference of the means is
bounded in magnitude by the expected absolute difference. The bound does
not extend to an optimal future trajectory. [Exact rational enumeration](rec02_theory.py)
checked all 169 pairs of 13 distinct local probabilities for 0–4 neighbors.

The [independent implementation](rec02_check.py) starts from a single edge.
It uses literal motif lists, edge-keyed adjacency, PCG64 streams consumed
one event at a time and the conditional probability ratios above. No
production growth or analysis code is imported. It matched every control
and arm birth hash, tag error and anchored geometry error for all 576
cells. The observations derive from the same 32 paired histories.
[Recomputed inference](rec02_verified.json) used multinomial counts for
20,000 paired resamples and a single 100,000-row sign matrix with plus-one
correction. Both effects, intervals and adjusted p-values agreed within
1e-13. The primary g5 tag difference was −0.22479 (Holm 0.000020), with
secondary geometry difference −0.03135 (Holm 0.000450). The primary
Monte Carlo result is at the minimum attainable raw p. Interpretation
retains the symmetry assumption for sign flips. No independent physical
observation or invariant of a single growth law follows.

Run in this directory.

```bash
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
ulimit -v 3145728
python rec02_theory.py
python rec02_check.py
sha256sum -c rec02.sha256
```
