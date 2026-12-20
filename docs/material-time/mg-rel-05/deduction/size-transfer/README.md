# Do the same histories keep the distance ordering?

20 December 2026 · MG5-NEXT96-SIZE-TRANSFER · Exploratory reanalysis of archived measurements.

The two totals of 95 ordered histories hide ten changes in membership. The previous size is a strong baseline for a per-history prediction of the next size in this archive.

## What was counted

Under [A4r2](../../runs/NEXT-96/hour1/A/A4r2/PROTOCOL.md), graph histories share a growth prefix, paired initial tags T and D, and passive interventions at g3. S, M and F span 2–4, 5–9 and at least 10 hops in the untreated graph. Within a history and size take the mean of the two root log ratios of normalized spectral gaps for M/S and F/M separately. Strict order means both are positive. F below S means their sum is negative. Losing strict order can involve only one adjacent pair.

| g5 strict order | g6 yes | g6 no | Total |
|---|---:|---:|---:|
| Yes | 90 | 5 | 95 |
| No | 5 | 28 | 33 |
| Total | 95 | 33 | 128 |

The strict-order status switched in 10/128 cases (7.81%, pointwise exact 95% interval 3.81–13.90%). F fell below S at both sizes in three histories, at g5 only in one and at g6 only in two. That status switched in 3/128 (2.34%, 0.49–6.70%). A rule that always predicts F above S would get 123/128 g6 signs right while missing all five adverse cases. The [counts and changed IDs](comparison.json) preserve both directions. Intervals assume independent histories conditional on this selection design.

## A benchmark for the next experiment

For each history take the squared error of the two g6 log ratios, average over the two contrasts and all histories, then take the square root. Lower is better. The first two controls apply a constant to all histories. The latter two have access to the indicated prefix of that same history.

| Input available | g6 log RMSE | Pointwise 95% bootstrap interval |
|---|---:|---:|
| Both ratios set to one | 0.32868 | 0.30325–0.35495 |
| Fixed pilot ratios 1.193993 and 1.364687 | 0.23146 | 0.20848–0.25577 |
| Copy each history's g3 ratios | 0.20582 | 0.18362–0.22886 |
| Copy each history's g5 ratios | 0.06274 | 0.05568–0.06982 |

Intervals use 20,000 common paired whole-history resamples, seed 2026122096. The earlier [forecast](../../runs/NEXT-96/hour1/A/A4r2/RESULTS.md) targeted two population means. This new table scores individual histories after g6 was known. The dependence of g6 on g5 is part of the task. These are descriptive pointwise summaries with no family tests, added histories, independent predictive validation or claim of causal mediation. Reusing the 128 histories for a new question makes the whole archive development data for this question.

For a proposed g5-to-g6 prediction test, compare the gain in per-history loss against same-prefix persistence with paired uncertainty on new histories. For an earlier g3 decision use g3 information only. For a structural intervention selected before a new arm exists, use only the untreated graph and proposed edit list. Keep sign errors and missed reversals visible. A model that wins on average error alone still needs evidence for exceptional cases.

## Replay

The input [archive manifest](../../runs/NEXT-96/hour1/FINAL.sha256) at [STO 764344d](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/commit/764344ddc89c5ff85e6358290d37560d84f68f68) has SHA-256 `e65eafe35f4fc985b535f50a201f0cf03faa171bde9c45cc4bd2884f55f51808`. [The script](compare.py) checks this digest, 128 input hashes and the published [direction table](../../runs/NEXT-96/hour1/A/A4r2/directions.csv). It reconstructs the log contrasts from gap records and cross-checks all 256 published rows to relative tolerance 1e-12. A separate set intersection and scalar log-error calculation on the CSV reproduced the transition counts and g5 copy error. Both read the same underlying evidence.

Run from this directory using Python 3.13, NumPy 2.2.4 and SciPy 1.15.3. The last comparison targets byte equality in the recorded environment.

```bash
set -euo pipefail
sha256sum --quiet -c SHA256SUMS
OPENBLAS_NUM_THREADS=1 python compare.py | cmp - comparison.json
```
