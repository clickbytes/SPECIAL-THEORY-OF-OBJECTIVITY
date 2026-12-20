# E1 checkpoint readout — 2026-12-20

This checkpoint used the frozen release revision `a7109966eada4f2e544ecac801783fce8d08d19c5f6997e65f84529851aa3766`. The production adapter validated the full E1 release union and read native records only after each row's campaign state was `COMPUTED`. Incomplete depth rows' output files were not read.

## Coverage and G1

The audit found 80/80 growth rows `COMPUTED`; depth had 69/752 `COMPUTED` and 683 `PENDING`. Thus the E1 union had 149 `COMPUTED` and 683 `PENDING` of 832 rows. No G1 branch/root has a complete eight-history denominator. Candidate r0, candidate r1, balanced r0, identity r0 and shuffle r0 each have one `PASS` and seven `PENDING`; balanced r1, identity r1 and shuffle r1 each have eight `PENDING`. Missing histories count as failures in the exact-binomial lower bounds: the five observed 1/8 arms have lower bound `0.006391150954544987`; the three 0/8 arms have lower bound `0`. These partial counts are not final arm outcomes.

## Complete growth contrasts

All 20 fixed continuous contrast columns have eight complete history blocks from growth and cheap outputs. Their bootstrap intervals use 10,000 whole-history replicates with seed 815. The raw paired sign-flip p-values range from `0.0078125` to `0.1171875`; Holm-adjusted values across all 20 columns range from `0.15625` to `0.8125`. No column crosses the .05 Holm threshold. The complete estimates, intervals, missingness and p-values are in the checkpoint JSON linked below. These are pilot growth readouts, not confirmation criteria.

Power is `POWER_UNAVAILABLE_INCOMPLETE_PILOT`; no confirmation or holdout plan was generated or opened.

## Adapter diagnostic

The earlier `e1-depth-checkpoint-20261220.json` is retained as a failed adapter diagnostic only. It marked 141 rows `CORRUPT` because a relative `runner.DATA` root made artifact path validation fail; it is not evidence about the campaign. The adapter now resolves data roots before validation and has a regression test for relative roots. The absolute-root checkpoint below is authoritative for this run.

## Artifacts

- [Absolute-root checkpoint JSON](e1-depth-checkpoint-20261220-absolute.json) — SHA256 `596b6f4b2b2dfae8078dea28851adda91ce1cb527b52c693525ab042fdd2a5d8`.
- `pilot_review.py` — SHA256 `acb0aa50ad5c19882e7a8530542092137766fffe02270213443036f32739fa6d`.
- `tests/test_pilot_review.py` — SHA256 `54358be83368354249c17292e6767235fd9f938dadc23f6e1af75f4ac989f240`; 7 tests passed.
- Operational mixed scheduler hash remains `3b8828d1df3c7453e31cfdf2ab96d69dde602526e857796e5997e74601881742`.
