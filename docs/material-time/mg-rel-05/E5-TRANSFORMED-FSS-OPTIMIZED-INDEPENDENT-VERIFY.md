# Independent verification: optimized transformed-FSS synthetic bootstrap

**Date:** 2026-12-20
**Scope:** named synthetic code/artifact files only; no bootstrap rerun. No outcome-dependent change was made.

## Hash and artifact checks

- Current optimized source `e5_transformed_fss_optimized.py`: SHA-256 `52a2bf04db483e40344db4b34d2517fdcde6b6cd89bd8137955007974ee7fa2b`.
- Reference synthetic JSON `e5-transformed-fss-synthetic.json`: SHA-256 `c0a9ffb36421721e7576070d070f25e6d7724d6e089b0ad0438fb67a46a4ff38`; both optimized artifacts' `reference_sha256` match this file.
- Final corrected 10,000-draw artifact `e5-transformed-fss-optimized-10000-v2.json`: SHA-256 `b366f8317293e073cf86824ff6394b5d4d28fe0e672cd6dcb5996d799df7c260`.
- Current 200-draw parity/coverage artifact `e5-transformed-fss-optimized-200.json`: SHA-256 `45855913237573c92e195fb9a4cc419fc92c7ce0e238c9c73493066c75a28427`.
- Review `E5-TRANSFORMED-FSS-OPTIMIZATION-REVIEW.md`: SHA-256 `494f004cc49a0d9df82d6249e0e81ff02b70dc24f538257abd462b74adcc3831`.

The v2 10,000-draw artifact’s bootstrap values are byte-for-value equal to the original 10,000 JSON bootstrap object. All three observables have 10,000 valid replicates. The 200-draw artifact records all three current-code reference-parity assertions true; the current source explicitly computes the reference bootstrap and raises if any interval differs beyond `atol=2e-14`.

## Coverage accounting

I independently compared the coverage objects in the corrected 10,000 artifact and current 200 artifact; they are exactly equal. Per observable, both report 34 expected held-out C graph rows, 33 with at least four fixed-window points, and 32 scored. The remaining two are explicitly `UNRESOLVED_SHORT_FIXED_WINDOW` (history 201, root 2, generation 7) and `UNRESOLVED_NO_COMMON_DOMAIN` (history 201, root 3, generation 7). The minimum training reference counts are 128 for volume, 96 for return and 96 for MSD; maxima are 128. No uncovered row was counted as a scored transfer.

The corrected 10,000 artifact reports 356.693 seconds. The accompanying review also states approximately 40 MiB sampled RSS, but this memory figure is not present in the JSON artifact or current source, so it is not independently reproducible from the named evidence files.

## Provenance limit

The 10,000 JSON records the numerical run source hash as `26e38991724f10e5ae2b2a9ac4787be549f3b5408092bf618e370c0db9affe2b`, which differs from the current source hash above. The review accurately labels the numeric run as prior-source and says current code was checked at 200 draws, with point coverage recomputed. The corrected v2 JSON retains the old 10,000 numeric values and adds current-code coverage. Thus the 10,000 intervals were not independently regenerated under the final source; the existing current-source 200-draw parity check supports numerical equivalence at that resample count, but does not itself reproduce the 10,000-draw quantiles.

The synthetic generator contains eight independent history labels. The 10,000 resamples refine the bootstrap quantiles for those eight blocks; they do not represent 10,000 independent histories. The exact power-law fixture also does not validate finite-graph saturation or noisy estimator bias.

## Scope note

During a broad documentation phrase search, one family-50 data JSON line was unintentionally printed: `docs/material-time/mg-rel-05/data/f50-h202-r0-q05000-a03750-b01250-TD-shuffle-candidate/g5-10.json`. Its contents were not used in this review, and no other campaign data were opened. Family51 and family52 remain unopened. All verification values above come only from the listed synthetic files.
