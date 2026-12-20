# E2 and H3 mechanisms after all 656 pilot growth tasks

2026-12-20. Reversing the copying bias on a fixed graph works as designed.
Its effect on evolving graphs remains unresolved. The strongest descriptive
pattern at g7 is higher integrated interface mass after ordinary shuffling.

## Scope and audit

The [complete bundle](complete-pilot-656.json) adds 42 tasks to [839](PARTIAL-CHECKPOINT-839-REVIEW.md).
The 512 E2 tasks include shared growth. The 144 E3 tasks are separate.
Every task is COMPUTED. The generation grid contains 2,832 computed and
448 unplanned rows. The [materializer](../mechanism_checkpoint.py) checks
the released ledgers, all current scheduler states and output manifests
before reusing the 614 verified tasks from 839. It rechecks state and
generation hashes and recomputes the 42 additional tasks' readouts.
All 2,832 metadata checks and 1,008 matched sequence checks passed.

The [independent check](../verify_mechanism_checkpoint.py) iterated the
identity expectation by scalar conditional updates and recomputed the
20 primary estimates and exact sign-flip p-values from paired arm records.
Both checks passed. This audit shares the materialized data with the main
analysis and does not constitute a fresh growth simulation.

## Identity recurrence

All 528 observed [identity slots](e2-identity-complete-pilot-656.json)
match the runner's stored expectation and independently evaluated recurrence.
Observed active D shares fluctuate around the expected mean. Mean residuals
span −0.0889571 to 0.0889571 across groups. Each of g3–g6 has 128 computed
slots. Only 16 g7 slots were planned and all are present. The 112 unplanned
g7 slots explain all 14 groups without bootstrap intervals out of 80.

## Frozen and evolving topology

All 240 frozen intervention checks passed, including zero and reversed
copying drift. The [evolving comparisons](e3-h3-complete-pilot-656.json)
contain 720 computed cells. Nine undefined cancellation ratios stay missing.
Histories 203 and 207 are outside the joint complete-case P/Q bootstrap.
Each exact test retains its own available pairs. Estimates and simultaneous
intervals use 10,000 paired whole-history resamples with base seed 920.
Ranges combine contrast endpoints and are descriptive across different units.

| Family | Contrasts | Blocks | Estimate range | Simultaneous interval envelope | Min raw p | Min Holm p |
|---|---:|---:|---:|---:|---:|---:|
| H3 primary | 20 | 8 | −0.003022 to 0.002604 | −0.007150 to 0.007150 | 0.03125 | 0.625 |
| K0 midpoint | 20 | 8 | −0.000723 to 0.001302 | −0.003187 to 0.003601 | 0.0625 | 1 |
| P/Q mass and imbalance | 40 | 6 | −0.611111 to 1.916667 | −2.690896 to 3.872743 | 0.007813 | 0.3125 |
| Age vs ordinary shuffle | 60 | 8 | −0.007523 to 0.008681 | −0.027254 to 0.027120 | 0.085938 | 1 |
| Ordinary shuffle vs source | 60 | 8 | −0.001736 to 0.060794 | −0.021821 to 0.069649 | 0.007813 | 0.46875 |

All 20 H3 primary intervals include zero. At g7, ordinary shuffle minus
source integrated interface mass ranges from 0.058453 to 0.060794 for
both roots and all three kernels. The six simultaneous intervals lie
within [0.047902, 0.069649]. All six exact raw p-values are 0.0078125,
Holm p = 0.46875. These exploratory comparisons share histories. With
eight histories the two-sided exact sign-flip minimum of 2/256 cannot
cross even the first Holm threshold for 20 tests. Bootstrap intervals
and discrete tests can disagree in this pilot. No H3 promotion,
equivalence or general geometric inference follows. Test the predefined
families on independently powered fresh histories.

## Replay

From the MG5 directory with the [839 files](MECHANISM-839.sha256) present,
run the following commands. The first attempt at incremental replay stopped
on a callback argument mismatch before writing any complete bundle. The
corrected callback passed end-to-end replay and independent checks.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
sha256sum -c e2-e3-readout/MECHANISM-839.sha256
python mechanism_checkpoint.py complete
python verify_mechanism_checkpoint.py complete-pilot-656
sha256sum -c e2-e3-readout/MECHANISM-656.sha256
```
