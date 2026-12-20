# E2 identity and H3 partial readout — checkpoint 706

**Date:** 2026-12-20
**Scope:** fixed-family partial descriptive checkpoint; no confirmatory verdict, no power calculation, no family51/52 data.

## Frozen input and verification

Only [`partial-checkpoint-706.json`](partial-checkpoint-706.json) was read. SHA-256 matches the coordinator value: `1e6d49ad3bb82f80a699ed546e619244c6ca7c2f715af1d1d730c26752884b84`. It has schema `mgrel05.e2-e3-readout` v1, 656 tasks, and 3,280 generation rows. Task states are 505 COMPUTED / 151 PENDING; row states are 2,189 COMPUTED / 643 PENDING / 448 NOT_PLANNED. Both supplied release-ledger hash checks are `OK`. The frozen task manifest SHA remains `aca6f9acd4a9feafdcea9ebe8d82260dc10b698a6f5d649ebc384b038f3022ed`; source revision remains `a7109966eada4f2e544ecac801783fce8d08d19c5f6997e65f84529851aa3766`.

The E2 and H3 readers used only this materialized, hash-identified bundle. No campaign path discovery or task-artifact reads were performed. The same fixed grids and denominators as checkpoints 466 and 585 were retained.

## E2 identity-root recurrence

Output [`e2-identity-partial-checkpoint-706.json`](e2-identity-partial-checkpoint-706.json), SHA-256 `cc0a470be90f7d1b6bfb49dc2aafef8c09a0aabb691dfdcdc55f14ff7a41675e`. It compares observed `active_D_share` with the exact topology-free identity-kernel expectation at q=0.50 and eight frozen `(a,b)` percentage pairs. Residual orientation is observed minus expected. The denominator remains 8 histories × 2 roots × 5 generations × 8 settings = **640 history slots across 80 groups**.

Coverage is **416 COMPUTED / 140 PENDING / 84 NOT_PLANNED**. Per-generation coverage:

| Generation | Computed | Pending | Not planned | Denominator |
| ---: | ---: | ---: | ---: | ---: |
| g3 | 100 | 28 | 0 | 128 |
| g4 | 100 | 28 | 0 | 128 |
| g5 | 100 | 28 | 0 | 128 |
| g6 | 100 | 28 | 0 | 128 |
| g7 | 16 | 28 | 84 | 128 |

All 416 stored `recorded_expected` checks and all 416 runner identity checks match exact recomputation. For groups with at least two computed histories, 10,000 whole-history resamples give marginal intervals in **66/80 groups**; 14 remain unavailable with fewer than two computed histories. Group mean residuals range from `−0.0953942` to `0.0953942`; available marginal 95% interval endpoints span `−0.2979880` to `0.2987596`. These are descriptive ranges across different conditions, roots, and generations.

Relative to checkpoint 585, computed slots increase by 76, pending slots decrease by 95, and not-planned slots increase by 19. The added coverage is 19 computed history slots at each of g3–g6; g7 remains at 16 computed while 19 additional cells are NOT_PLANNED. The number of groups with marginal intervals remains 66/80.

## H3 partial readout

Output [`e3-h3-partial-checkpoint-706.json`](e3-h3-partial-checkpoint-706.json), SHA-256 `649b04af1688541ed466c960516a8c2d8ef9a3be7c6a583b0940acd050c424fe`. The fixed 720-cell scope has **525 COMPUTED / 195 PENDING**; each of g3–g7 has 105 COMPUTED / 39 PENDING out of 144. The frozen K+/K−/K0 intervention invariant has **175 PASS / 0 FAIL / 65 UNVERIFIED**. Unverified cells are not passes.

With 10,000 paired whole-history bootstrap replicates, seed 920, H3 primary has 20 contrasts and **6/8 complete histories** (201–206); 207–208 remain missing. P/Q has 40 contrasts and 5/8 complete histories (201, 202, 204–206). Each 60-contrast secondary family has 5/8 complete histories. Exact two-sided sign-flip p-values and Holm adjustment are retained; all familywise Holm-adjusted values remain 1.0.

| Fixed family | Contrasts | Complete histories | Simultaneous critical | Estimate range | Simultaneous interval envelope | Raw p range | Holm range |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| H3 primary sign reversal and integrated interface mass | 20 | 6/8 | 2.304592 | [−0.003472, 0.003472] | [−0.009138, 0.009138] | 0.125–1 | 1–1 |
| K0 evolving midpoint control | 20 | 5/8 | 2.339840 | [−0.001157, 0.002083] | [−0.004878, 0.005324] | 0.0625–1 | 1–1 |
| Ordinary shuffle versus source branch | 60 | 5/8 | 2.559347 | [−0.002135, 0.060318] | [−0.022222, 0.073226] | 0.03125–1 | 1–1 |
| Age-stratified versus ordinary shuffle | 60 | 5/8 | 2.620896 | [−0.009280, 0.006019] | [−0.025525, 0.025525] | 0.09375–1 | 1–1 |
| P/Q mass and imbalance | 40 | 5/8 | 2.706888 | [−0.55, 1.966667] | [−3.067619, 4.341215] | 0.03125–1 | 1–1 |

Relative to checkpoint 585, E3 increases by 120 computed cells (24 more at each generation). H3 primary rises from 4/8 to 6/8 complete histories; P/Q rises from 3/8 to 5/8; secondary families rise from 4/8 to 5/8. These are partial pilot summaries with incomplete denominators, not confirmatory findings or power evidence.

## Reproduction and hashes

```bash
python docs/material-time/mg-rel-05/e2_identity_partial_readout.py \
  docs/material-time/mg-rel-05/e2-e3-readout/partial-checkpoint-706.json \
  docs/material-time/mg-rel-05/e2-e3-readout/e2-identity-partial-checkpoint-706.json
```

H3 was produced by `e3_h3_readout_review.summarize_readout` with `bootstrap_replicates=10_000`, `seed=920`; the verified bundle SHA and source counts were added to its output.

- E2 reader SHA-256: `afebfa0c03f8c37125044373d3c8557420e09c85f07efecb194c943739000d54`
- H3 reader SHA-256: `77d4077355e3b0760677bee1e504980e386a6c56fa5a53d636e20381b8f24344`
- Input bundle SHA-256: `1e6d49ad3bb82f80a699ed546e619244c6ca7c2f715af1d1d730c26752884b84`
- E2 output SHA-256: `cc0a470be90f7d1b6bfb49dc2aafef8c09a0aabb691dfdcdc55f14ff7a41675e`
- H3 output SHA-256: `649b04af1688541ed466c960516a8c2d8ef9a3be7c6a583b0940acd050c424fe`

No confirmation, power design, family51/52 read, or outcome-adaptive criterion change was performed.
