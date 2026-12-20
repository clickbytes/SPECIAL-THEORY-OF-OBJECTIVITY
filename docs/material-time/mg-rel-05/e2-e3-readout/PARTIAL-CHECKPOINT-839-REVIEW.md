# E2 and H3 descriptive review at pilot checkpoint 839

2026-12-20. The [materializer](../mechanism_checkpoint.py) extracts the
scheduler state tree of a04867892a6ebadeddc9cfc38e8493800ab18d9a. Only
completed tasks can expose data in its temporary view. State manifests,
ledger hashes and metadata are checked against the released artifacts.
Later admissions cannot supply missing observations. The [bundle](partial-checkpoint-839.json)
has 614/656 tasks and 2,650 computed, 182 pending and 448 unplanned
generation slots. From [706](PARTIAL-CHECKPOINT-706-REVIEW.md), this adds
109 tasks and 461 observations. All 2,650 metadata and 930 matched sequence
checks passed.

## E2 identity

The [identity readout](e2-identity-partial-checkpoint-839.json) contains
500 computed, 35 pending and 105 unplanned slots of 640. Each generation
g3–g6 has 121 computed and seven pending, g7 has 16 computed. All 500
recorded expectations match the exact identity recurrence. This checks
the implementation. Observations still fluctuate around the expected
mean. Group mean residuals span −0.0889571 to 0.0889571. Only 66/80 groups
have enough observations for descriptive marginal bootstrap intervals.
A pending history can move to unplanned at g7 when its scheduler record
is complete because the identity reader gates on task status first.

## H3 topology

The [H3 readout](e3-h3-partial-checkpoint-839.json) contains 650/720
computed slots, 70 pending. Frozen interventions yield 220 passes, zero
failures, 20 unverified. Nine zero denominators remain undefined. Use
10,000 paired whole-history resamples with base seed 920. Estimates and
simultaneous intervals use the common complete blocks in each family.
Exact sign flips use each contrast's available blocks, which can include
an eighth history. Ranges summarize multiple contrasts with different units.

| Family | Contrasts | Blocks | Estimate range | Simultaneous interval envelope | Min raw p | Min Holm p |
|---|---:|---:|---:|---:|---:|---:|
| H3 primary | 20 | 7 | −0.003142 to 0.002976 | −0.008024 to 0.008024 | 0.054688 | 1 |
| K0 midpoint | 20 | 7 | −0.000827 to 0.001488 | −0.003619 to 0.004027 | 0.0625 | 1 |
| P/Q mass and imbalance | 40 | 5 | −0.55 to 1.966667 | −3.067619 to 4.341216 | 0.007813 | 0.3125 |
| Age vs ordinary shuffle | 60 | 7 | −0.011243 to 0.011243 | −0.030725 to 0.030725 | 0.078125 | 1 |
| Ordinary shuffle vs source | 60 | 7 | −0.004630 to 0.060966 | −0.025794 to 0.071000 | 0.007813 | 0.46875 |

Even at eight complete histories the smallest two-sided exact sign-flip p
is at least 2/256. The observed and globally reversed signs are tied.
This exceeds 0.05/20, the most permissive first Holm threshold for these
families. The pilot cannot reject by those tests regardless of effect.
There is no implication of equivalence or confirmatory power.

## Replay

From the MG5 directory, under the one-thread 3 GiB cap, use the commands below.
The [independent check](../verify_mechanism_checkpoint.py) iterates the scalar
expectation directly and recomputes all 20 primary estimates and exact sign
tests from paired arms. No family51 or family52 results were used.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
python mechanism_checkpoint.py 839
python verify_mechanism_checkpoint.py partial-checkpoint-839
python -m pytest -q test_e2_e3_readout.py tests/test_e2_identity_partial_readout.py tests/test_e3_h3_readout_review.py
```
