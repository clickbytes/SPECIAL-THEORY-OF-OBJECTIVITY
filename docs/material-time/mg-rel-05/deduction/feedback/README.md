# Does a small mean hide large feedback responses?

2026-12-20. The typical g5 response is small in both designs, yet opposite
signs conceal occasional large shifts. The strongest REC05 example starts
with a change in neighbor order at equal birth probability.

This is a retrospective decomposition of [REC04](../../recovery04/PROTOCOL.md)
and [REC05](../../recovery05/PROTOCOL.md). It adds no histories or tests.
Keep the original unresolved feedback decisions. The two designs use
different seeds and switch counts. Their results are shown separately.

## Graph pairs at g5

Each row covers 32 histories with two coupled roots each. A graph pair
compares active growth against replay of **untreated births on the same
rewired graph**, at identical slots. Define x as log(active normalized
gap / passive normalized gap). Thresholds on |x| describe size and are
post hoc. They are neither equivalence margins nor p values.

| Design and arm | Identical /64 | Mean changed tags | exp(mean x) | Median / 95th percentile of abs(x) | x > .01 / x < −.01 | abs(x) > .05 |
|---|---:|---:|---:|---:|---:|---:|
| REC04 local | 10 | 1.050% | 1.002667 | .000302 / .014106 | 4 / 1 | 1 |
| REC04 far | 8 | 1.790% | 1.000499 | .001171 / .045734 | 8 / 7 | 3 |
| REC05 local | 15 | 0.756% | .999252 | .000562 / .025047 | 4 / 6 | 1 |
| REC05 far | 10 | 1.293% | .997696 | .000951 / .057255 | 2 / 7 | 4 |

Exact equality counts coincide for undirected edge sets on recorded vertex
IDs, ordered oriented edge arrays, slot tags and birth strings. No graph
isomorphism search is assumed. The g3 check gives 64/64 in every arm.
At g4 the respective counts are 29, 20, 40 and 24. At g5 the fraction
of changed tags uses 7,776 slots per graph. The [aligned rows](aligned.csv)
preserve graph IDs, missing first divergences as empty fields and all zeros.
The [full summary](summary.json) includes a threshold sweep. Independent
[REC04](../../review04/REVIEW.md) and [REC05](../../review05/REVIEW.md)
gap checks found relative discrepancies below 1e-11. Use 1e-7 as a
numerical screen only. A changed graph can still have nearly unchanged gap.

## How much cancels?

Let A be mean |x| over graph pairs, B the mean absolute value after
averaging x over roots in each history, and C the absolute grand mean.
The two shares are (A−B)/A and (B−C)/A. The last columns count histories,
each with two roots. They expose large responses suppressed by root averaging.

| Design and arm | A | B | Within history | Across histories | Either root abs(x) > .01 /32 | Absolute root mean > .01 /32 |
|---|---:|---:|---:|---:|---:|---:|
| REC04 local | .004630 | .004349 | 6.1% | 36.4% | 5 | 3 |
| REC04 far | .008773 | .006085 | 30.6% | 63.7% | 10 | 5 |
| REC05 local | .005237 | .005185 | 1.0% | 84.7% | 10 | 6 |
| REC05 far | .009211 | .008914 | 3.2% | 71.7% | 8 | 5 |

## Sensitivity to shared random ranks

The [growth rule](../../recovery01/experiment.py) sorts neighbors by oriented
endpoints. Up to the first birth mismatch the selected slot has the same
tag s in both paths. If f is the D fraction among its neighbors, the
conditional D probability is 0.5s + 0.125(1−s) + 0.375f. The
[diagnostic](feedback.py) reconstructs the common birth prefix from the
g3 snapshots, recorded slots and birth strings, using the two literal
[motifs](../../recovery_review01/rec02_check.py). No new choices are drawn.
The recorded first_delta_p is 3/8 times the active minus control difference
in f, using rational arithmetic before conversion.

At g5 the first mismatch had exactly equal probabilities in 9/54 REC04
local, 7/56 REC04 far, 12/49 REC05 local and 6/54 REC05 far divergent
pairs. In each arm two such pairs also exceeded .01 in |x|. In REC05
far, history 32 root 0, the first divergent birth (zero-based index 47)
saw control tags `0111` and active tags `1011`. Both have f = 3/4.
Sampling the same rank can produce different tags. At g5 this pair had
67 mismatched births, 334 changed slot tags, 143 replaced undirected
edges and the most extreme REC05 ratio, 0.864697. A positive extreme
also occurs in far history 29 root 1, with x = 0.124060.

Equal probabilities identify sensitivity to the sampling convention at
that step. Later dynamics can amplify the mismatch. The pathwise tails
therefore depend on coupling, even though each marginal sampling rule
remains valid. To test robustness, repeat on fresh histories with a shared
uniform threshold on the conditional D probability in both evolving
paths and compare distributions of absolute shifts under both couplings.
The present comparison cannot establish equivalence or assign all of
the final gap change to the first choice.

## Reproduce

Run from this directory using Python with assertions enabled and NumPy.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
python -m pytest -q test_feedback.py
python feedback.py
sha256sum -c SHA256SUMS
```
