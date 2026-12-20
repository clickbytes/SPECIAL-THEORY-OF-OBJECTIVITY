# E2 identity and H3 partial readout — checkpoint 466

**Date:** 2026-12-20
**Decision scope:** partial descriptive checkpoint only; no confirmatory verdict, no power decision, and no family51/52 data.

## Frozen input and verification

Only [`partial-checkpoint-466.json`](partial-checkpoint-466.json) was read. SHA-256 verified against the coordinator value: `c9acd3656d4b2a163bc7ed455c10be4bf8e15c6fd0572e7d32a1267805eb6125`. Schema is `mgrel05.e2-e3-readout` v1; the bundle has 656 tasks, 3,280 generation rows, task counts 305 COMPUTED / 351 PENDING, row counts 1,338 COMPUTED / 1,494 PENDING / 448 NOT_PLANNED, and all supplied release-ledger hash checks are `OK`. The source bundle identifies task manifest SHA-256 `aca6f9acd4a9feafdcea9ebe8d82260dc10b698a6f5d649ebc384b038f3022ed` and code revision `a7109966eada4f2e544ecac801783fce8d08d19c5f6997e65f84529851aa3766`.

The E2 identity and H3 readers consume only this materialized bundle. They do not scan campaign paths or read state/raw task outputs. The H3 reader filters family-50 E3 growth metadata before processing row payloads and gates computed rows on task state.

## E2 exact identity-kernel partial comparison

The output [`e2-identity-partial-checkpoint-466.json`](e2-identity-partial-checkpoint-466.json) has SHA-256 `84bf19fbdb1aaa558a9c72fffa5cf366bf33c6d1307990fc4890e84856370972`. It compares observed `active_D_share` with the exact topology-free identity-kernel expectation for q=0.50 and the eight frozen `(a,b)` percentage pairs. Residual orientation is observed share minus exact expected share. For the single-edge seed, generations 3–7 correspond to event counts 43, 259, 1,555, 9,331, and 55,987; the exact size checks use `n=2+4t` and `M=1+5t`.

The fixed denominator is 8 histories × 2 roots × 5 generations × 8 gate settings = **640 history slots across 80 groups**. Coverage is 268 COMPUTED, 325 PENDING, and 47 NOT_PLANNED. Each generation's aggregate across conditions and roots is:

| Generation | Computed | Pending | Not planned | Denominator |
| ---: | ---: | ---: | ---: | ---: |
| g3 | 63 | 65 | 0 | 128 |
| g4 | 63 | 65 | 0 | 128 |
| g5 | 63 | 65 | 0 | 128 |
| g6 | 63 | 65 | 0 | 128 |
| g7 | 16 | 65 | 47 | 128 |

Condition totals are computed of 80 slots each: `(0,0)` 28; `(0,50)` 24; `(5,45)` 28; `(12.5,37.5)` 28; `(25,25)` 80; `(37.5,12.5)` 28; `(45,5)` 28; `(50,0)` 24. All 268 supplied/recomputed `identity_expected` checks and all 268 runner `identity_recorded` checks match. This checks stored expectations against the exact helper; it does not make the random observed share equal its conditional expectation.

For each group with at least two computed history rows, 10,000 whole-history resamples give a marginal percentile interval for the mean observed-minus-expected residual. **66 of 80** groups have these intervals; 14 are unavailable because fewer than two histories are computed. Across available groups, point mean residuals range from `−0.1876485` to `0.1117225`; marginal CI endpoints span `−0.5573243` to `0.4174975`. These ranges pool different roots, generations, and gate settings and are descriptive only. Pending, not-planned, missing, and bad-size rows are not imputed. No familywise E2 interval or verdict is produced.

## H3 partial readout

The output [`e3-h3-partial-checkpoint-466.json`](e3-h3-partial-checkpoint-466.json) has SHA-256 `f284efc62d3166d60477e6815bf237df2aeacd5307f0f67a7eae1090417a107e`. The fixed H3 scope contains one condition `(q=50,a=25,b=25, TD, uniform_edge, single_edge)`, roots 0/1, histories 201–208, and generations g3–g7. There are 144 planned E3 task/history/root cells per generation: 54 COMPUTED and 90 PENDING at each of g3, g4, g5, g6, and g7. Across the 720 expected rows that is **270 COMPUTED / 450 PENDING**.

The frozen K+/K−/K0 intervention invariant has **90 PASS, 0 FAIL, 150 UNVERIFIED**. The unverified rows are not passes.

H3 uses 10,000 paired whole-history bootstrap replicates, seed 920. Every contrast retains the full eight-history denominator and lists missing histories. The main family has 20 columns (active share and integrated interface mass for both roots at g3–g7). Histories 201–203 are complete across that family; 204–208 are missing, so simultaneous intervals use only **3/8 complete blocks**. Exact two-sided sign-flip p-values and Holm adjustment are both retained; no primary-column Holm-adjusted value is below 1.0 in this partial result.

| Fixed family | Columns | Complete blocks | Missing blocks | Simultaneous critical | Estimate range | Simultaneous interval envelope | Raw p range | Holm range |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| H3 sign reversal: active share and integrated interface mass | 20 | 3/8 | 5/8 | 2.440580 | Active: [−0.001715, 0.001543]; interface: [0, 0.000203] | Active: [−0.004630, 0.004630]; interface: [−0.000132, 0.000534] | 0.25–1 | 1–1 |
| K0 midpoint residual | 20 | 3/8 | 5/8 | 2.353162 | [−0.000514, 0.000772] | [−0.001483, 0.002260] | 0.25–1 | 1–1 |
| Ordinary shuffle versus source branch | 60 | 3/8 | 5/8 | 2.366468 | [−0.006173, 0.063318] | [−0.027263, 0.069063] | 0.25–1 | 1–1 |
| Age-stratified versus ordinary shuffle | 60 | 3/8 | 5/8 | 2.401262 | [−0.012891, 0.009259] | [−0.038397, 0.038397] | 0.25–1 | 1–1 |
| P/Q mass and imbalance | 40 | 2/8 | 6/8 | 1.419413 | [−0.208333, 0.708333] | [−0.500000, 1.250000] | 0.25–1 | 1–1 |

The H3 primary active-share orientation is K+ minus K− and two-sided because the frozen hypothesis does not specify a signed evolving-outcome direction. The paired bootstrap and exact sign-flip outputs are partial pilot uncertainty, not success criteria or confirmation. No results are extrapolated to missing histories, and no powered inference is attempted.

## Reproduction

```bash
python docs/material-time/mg-rel-05/e2_identity_partial_readout.py \
  docs/material-time/mg-rel-05/e2-e3-readout/partial-checkpoint-466.json \
  docs/material-time/mg-rel-05/e2-e3-readout/e2-identity-partial-checkpoint-466.json
```

H3 was computed by calling `e3_h3_readout_review.summarize_readout` on the same verified bundle with `bootstrap_replicates=10_000`, `seed=920`, then adding the exact input hash and source counts to the saved output. H3 reader SHA-256 is `77d4077355e3b0760677bee1e504980e386a6c56fa5a53d636e20381b8f24344`; statistical helper SHA-256 is `84f0f8d06f36c328fcc331ebba03da8f8d64228b55606faa7eee677def3b384d`.

E2 reader SHA-256 is `afebfa0c03f8c37125044373d3c8557420e09c85f07efecb194c943739000d54`; tests SHA-256 is `547e00b897e29db76142a50d373d459ecc98ac6197dfc61010dcf9c08c76d399`. Its five synthetic tests pass. No other outcome bundle was opened.

**Next step:** wait for missing pilot cells to complete and rerun only against a new hash-identified checkpoint. Keep this readout partial and nonconfirmatory.
