# E2 identity and H3 partial readout — checkpoint 585

**Date:** 2026-12-20
**Scope:** state-gated partial descriptive checkpoint; no confirmatory verdict, no power calculation, no family51/52 data.

## Frozen input and verification

Only [`partial-checkpoint-585.json`](partial-checkpoint-585.json) was read. SHA-256 matches the coordinator value: `d2aaa0adea0548e26ecf488e1ff5188fd1d74fce073ecb42fa515f012462d273`. It has schema `mgrel05.e2-e3-readout` v1, 656 tasks, and 3,280 generation rows. Task states are 404 COMPUTED / 252 PENDING; row states are 1,761 COMPUTED / 1,071 PENDING / 448 NOT_PLANNED. Both supplied release-ledger hash checks are `OK`. The frozen task manifest hash remains `aca6f9acd4a9feafdcea9ebe8d82260dc10b698a6f5d649ebc384b038f3022ed`; source code revision is `a7109966eada4f2e544ecac801783fce8d08d19c5f6997e65f84529851aa3766`.

The E2 and H3 readouts consumed only this materialized, hash-identified bundle. They did not scan campaign paths or read task state/raw artifacts. Their fixed grids and denominators are unchanged from checkpoint 466.

## E2 identity-root recurrence

The E2 output [`e2-identity-partial-checkpoint-585.json`](e2-identity-partial-checkpoint-585.json) has SHA-256 `4b485152ea33db477a4968701d9a003b086c42c913f87f215d53e201f04b65dd`. It compares observed `active_D_share` against the exact topology-free identity-kernel expectation at q=0.50 and eight frozen `(a,b)` percentage pairs. Residual orientation is observed minus expected. The denominator remains 8 histories × 2 roots × 5 generations × 8 settings = **640 history slots in 80 groups**.

Coverage is **340 COMPUTED / 235 PENDING / 65 NOT_PLANNED**. Per-generation counts are:

| Generation | Computed | Pending | Not planned | Denominator |
| ---: | ---: | ---: | ---: | ---: |
| g3 | 81 | 47 | 0 | 128 |
| g4 | 81 | 47 | 0 | 128 |
| g5 | 81 | 47 | 0 | 128 |
| g6 | 81 | 47 | 0 | 128 |
| g7 | 16 | 47 | 65 | 128 |

All 340 stored `recorded_expected` checks and all 340 runner identity checks match the exact recomputation. For groups with at least two computed history rows, 10,000 whole-history resamples give marginal intervals: **66/80 groups** have intervals; the other 14 have fewer than two computed histories. Group mean residuals range from `−0.1117225` to `0.0889571`; the envelope of available marginal 95% interval endpoints is `−0.4068614` to `0.3221391`. These are descriptive partial ranges across different conditions, roots, and generations. Missing, pending, not-planned, and failed rows are not imputed.

Compared with checkpoint 466, computed slots increase from 268 to 340 (+72); pending decreases from 325 to 235 (−90); not-planned increases from 47 to 65 (+18). The increase is in g3–g6 coverage (63 to 81 per generation); g7 remains at 16 computed, with more g7 cells explicitly NOT_PLANNED. The number of groups with marginal intervals remains 66/80.

## H3 partial readout

The H3 output [`e3-h3-partial-checkpoint-585.json`](e3-h3-partial-checkpoint-585.json) has SHA-256 `f83d63290ed4d070d185e51422e62b12efb62fba2eb7745e446dc6f21ba07cef`. It has 405 COMPUTED / 315 PENDING rows across the fixed 720-cell scope; each of g3–g7 has 81 COMPUTED / 63 PENDING of 144. The K+/K−/K0 frozen intervention invariant has **135 PASS / 0 FAIL / 105 UNVERIFIED**. Unverified cells are not passes.

With 10,000 paired whole-history bootstrap replicates, seed 920, H3 primary has 20 contrasts and **4/8 complete histories** (201–204); four histories are missing. P/Q has 40 contrasts and 3/8 complete histories (201, 202, 204). Other secondary families have 60 contrasts and 4/8 complete histories. Exact two-sided sign-flip p-values and Holm adjustment are retained. The smallest adjusted p-value remains 1.0 in each family.

| Fixed family | Contrasts | Complete histories | Simultaneous critical | Estimate range | Simultaneous interval envelope | Raw p range | Holm range |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| H3 primary sign reversal and integrated interface mass | 20 | 4/8 | 2.368594 | [−0.001286, 0.001157] | [−0.003563, 0.003541] | 0.1875–1 | 1–1 |
| K0 evolving midpoint control | 20 | 4/8 | 2.305111 | [−0.000386, 0.000579] | [−0.001136, 0.001736] | 0.125–1 | 1–1 |
| Ordinary shuffle versus source branch | 60 | 4/8 | 2.395165 | [−0.004630, 0.058256] | [−0.021143, 0.069683] | 0.0625–0.875 | 1–1 |
| Age-stratified versus ordinary shuffle | 60 | 4/8 | 2.387415 | [−0.010099, 0.006944] | [−0.029357, 0.029357] | 0.0625–1 | 1–1 |
| P/Q mass and imbalance | 40 | 3/8 | 2.453727 | [−0.027778, 0.833333] | [−0.513031, 1.716869] | 0.0625–1 | 1–1 |

Relative to checkpoint 466, computed E3 cells rise from 54 to 81 per generation, and the primary complete-history count increases from 3/8 to 4/8. P/Q rises from 2/8 to 3/8. This remains incomplete, marginal/partial pilot analysis, not a confirmatory verdict or power estimate.

## Reproduction and hashes

```bash
python docs/material-time/mg-rel-05/e2_identity_partial_readout.py \
  docs/material-time/mg-rel-05/e2-e3-readout/partial-checkpoint-585.json \
  docs/material-time/mg-rel-05/e2-e3-readout/e2-identity-partial-checkpoint-585.json
```

H3 was produced by `e3_h3_readout_review.summarize_readout` with `bootstrap_replicates=10_000`, `seed=920`; source bundle SHA and aggregate source counts were added to its saved output.

- E2 reader SHA-256: `afebfa0c03f8c37125044373d3c8557420e09c85f07efecb194c943739000d54`
- H3 reader SHA-256: `77d4077355e3b0760677bee1e504980e386a6c56fa5a53d636e20381b8f24344`
- E2 output SHA-256: `4b485152ea33db477a4968701d9a003b086c42c913f87f215d53e201f04b65dd`
- H3 output SHA-256: `f83d63290ed4d070d185e51422e62b12efb62fba2eb7745e446dc6f21ba07cef`

No confirmation, power design, family51/52 read, or outcome-adaptive criterion change was performed.
