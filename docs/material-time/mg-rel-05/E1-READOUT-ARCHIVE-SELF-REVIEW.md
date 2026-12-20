# E1 Readout and Archive Mechanism Self-Review

**Status:** self-review of the published family50 E1 growth/cheap readout plus A’s archived MG4 mechanism analysis. This review did not inspect incomplete depth outputs or family51/52 output data. No pilot task or archive replay was rerun, and no scientific output was changed.

## E1 source and output accounting

The published readout contains 8 histories (201–208), 80 unique family50 E1 growth task IDs, and 400 rows: 4 mixed branches × 2 roots × 5 generations plus one pure-T and one pure-D root reference × 5 generations, per history. Its `input_artifact_hashes` contains 832 paths: 400 growth JSON rows, 400 aligned base metadata JSON sidecars, and 32 g7 10%-disturbed JSON files for candidate/shuffle × both roots × 8 histories. All 832 paths are family50 and every SHA/size matched the corresponding family50 campaign state's output manifest. The 80 referenced state records were COMPUTED at the released code revision. No family51/52 output was read.

I reconstructed shares from published rows and their matched source JSON: active share equals local active-D count divided by sidecar `M`; cumulative share equals cumulative D substitutions divided by total substitutions. All 400 rows agreed. The output JSON, raw CSV and contrast CSV hashes match the manifest entries. The synthetic readout suite passed (2 tests).

The bundle file `E1-GROWTH-READOUT-MANIFEST.sha256`, checked from the worktree root, currently fails for three broader project files (`FINDINGS.md`, `docs/material-time.md`, `docs/material-time/mg-rel-05/STATUS.md`). Its E1 readout/report/script/test entries and three output artifact entries pass. This is a stale bundle manifest for those three documents, not a mismatch in the 832 E1 inputs. The readout JSON records the consumed artifact hashes but not the campaign state JSON hashes; reproducing the status-to-output-manifest chain still relies on the retained state records.

## Pairing, uncertainty, and family definition

The readout correctly treats the **whole history** as the bootstrap unit. Roots, kernels, and generations within one history are paired and resampled together; the 400 rows are not 400 independent observations. I independently rebuilt all 83 history-level contrast vectors from the published CSV and recalculated the 10,000 draws with seed 20261222. All contrast means, pointwise intervals, simultaneous intervals, the `2.6851754427244` max-t critical value, and g7 minimum-minority values exactly match the published JSON.

The exact 83-contrast family is code-defined as:

- 40 active/cumulative root gaps: 4 mixed branches × 5 generations × 2 measures;
- 10 pure-reference values: 2 pure branches × 5 generations;
- 20 candidate-minus-balanced/identity contrasts: 2 alternatives × 5 generations × 2 measures;
- 3 `F64_10(shuffle)-F64_10(candidate)` summaries: root0, root1, and their within-history mean.

The script calls this a fixed listed family, but the full 83-member simultaneous family is broader than the main preregistered H1/H2 contrasts. It should be described as a fixed **exploratory readout family**, not a separately preregistered confirmatory family. The 83-family interval set is useful for cautious pilot summaries; its critical value should not be carried directly into the future power calculation unless that exact family is frozen as the confirmatory family. The protocol’s planned primary family, success-count criteria, and final sample-size calculation should remain authoritative.

The point estimates are exploratory finite-history estimates. Candidate g7 root gaps are active `−0.03244` with simultaneous interval `[−0.07573, 0.01086]`, and cumulative `−0.03485` with `[−0.08139, 0.01169]`; both include zero. Eight blocks give limited information about tails and between-history variance. They are appropriate pilot inputs, not evidence of equivalence or final H1.

### F64 contrast

The implementation has the correct sign and pairing: for each history/root it subtracts candidate g7 10%-disturbance F64 from shuffle g7 10%-disturbance F64. It takes `F64` from the exact `g7-10.json` artifact and pairs candidate/shuffle within the same history and root. The pooled value is the average of the two root contrasts within each history, not a pool of graph rows. Reconstructed simultaneous intervals are:

| Contrast | Mean | Simultaneous 95% interval |
| --- | ---: | ---: |
| Root 0, shuffle − candidate | 0.12497 | [0.12082, 0.12912] |
| Root 1, shuffle − candidate | 0.13230 | [0.12418, 0.14043] |
| Both-root within-history mean | 0.12864 | [0.12556, 0.13171] |

These are cheap endpoint contrasts only. They do not establish the protocol’s confirmatory H2 criterion, which requires independent confirmation and its separately defined simultaneous inference.

### Minority fractions

The reported minimum is `min(D_share, 1−D_share)` over the available g7 roots and histories for each branch. The mixed-branch minima are active/cumulative: candidate `0.45947/0.45680`, balanced `0.45764/0.45407`, identity `0.45722/0.45386`, shuffle `0.45892/0.45680`. Pure T and pure D controls correctly have zero minority by construction. These minima describe g7 compositions across all pilot roots/histories; they are not a count of complete G1 histories that passed depth screens.

## Compatibility with the upcoming power plan

The raw output retains the whole-history measurements needed to reconstruct paired pilot vectors for the growth/cheap continuous endpoints. The bootstrap itself does not estimate a final sample size or the probability of passing the complete G1 depth gate. With eight histories, use its variance estimates only as pilot calibration, simulate power at the protocol’s stated 90% familywise target and 5% familywise error using the final primary family, retain a minimum of 32 histories, and freeze the family/size before confirmation. Do not count roots, generations, or branches as independent blocks. Since this readout omits depth, it cannot support the complete-G1 success-count power component; that remains unresolved until permitted pilot depth results are complete and audited.

## Archive mechanism evidence review

A’s archive report describes 204 already replayed MG4 histories at five generations (1,020 checkpoints). I verified the current archived source manifest SHA, all 204 analysis-source hashes against `historical-replay/audit-manifest.json`, and each replay’s recorded source-sequence and five checkpoint-row hashes against the archived 5,743-entry MG4 artifact manifest. No replay was rerun. The archived replay audit records all 204 complete.

I recomputed the pooled values from those replay rows. `P+Q` normalized mass is the gross absolute interface mass per edge; cancellation is `abs(P−Q)/(P+Q)` where defined. The table shows both quantities, rather than treating one as a substitute for the other:

| Generation | Median unlike pairs | Median qualifying pairs | Defined cancellation rows / median | Median normalized absolute mass | Median absolute delta |
| --- | ---: | ---: | ---: | ---: | ---: |
| g3 | 16 | 6.5 | 171 / 0.33333 | 0.002701 | 0.0007716 |
| g4 | 80 | 33 | 192 / 0.27719 | 0.002379 | 0.0005144 |
| g5 | 573 | 223 | 192 / 0.15110 | 0.002663 | 0.0004180 |
| g6 | 3,461.5 | 1,420 | 192 / 0.06932 | 0.002816 | 0.0002643 |
| g7 | 20,769.5 | 8,412 | 192 / 0.04757 | 0.002794 | 0.0001707 |

Twelve pure-reference rows at each generation have zero unlike/qualifying pairs and undefined cancellation. Additional non-reference rows with `P+Q=0` also have undefined cancellation (21 more at g3, none at g4–g7). At g7, the 32 defined source-branch/root/pair stratum medians range from `0.002935` to `0.592890` for cancellation, and `0.0005436` to `0.0095224` for normalized absolute mass.

**Interpretive correction:** the archive supports increasing cancellation in pooled defined rows while normalized absolute interface mass stays low. “Compensation rather than simple scarcity” is too contrastive as a mechanism conclusion. Low normalized interface mass and cancellation coexist; these descriptive summaries do not isolate their causal contributions, show that either is anomalous against a null model, or demonstrate graph-driven selection. A safer wording is: *“Pooled histories show low normalized absolute interface mass and a falling cancellation ratio among defined rows; both scarcity and increasing cancellation are present in the summaries, with strong parameter/root strata variation.”* The quoted g7 minimum cancellation median should be corrected from “roughly .01” to approximately `.003` if precision matters.

Age-conditioned claims remain unmeasured: replay JSON retains `parent_age_sha256`, not age vectors. Existing source sequences and RNG provenance can support deterministic reconstruction, but no age-conditioned analysis is present in the reviewed archive summary. Keep this as missing from the current analysis, rather than a null finding.

## Evidence and hashes

- Readout script: `1fd6f883e44f4a24ba8e6438e34e11833a5e236f43b6d51d2da1862b01550ecd`
- Synthetic readout tests: `8fe7d32ccb7a2c6310e5681e44cb60ba80c6638a88f2e7716ddb884826f8bbce`
- Readout report: `c3486278d57f2f5a2114ce4cd515e20c0bccb6277240a62ec4a9b489e3705b4d`
- E1 summary JSON: `caf8b5edd9e979e3ee07ff784173a358db944121e849ab1701e589d3933d9cb4`
- E1 raw CSV: `b98bcab782a94de12616314ba634cae874f744916e71cf0d5610a88cecf271ec`
- E1 contrasts CSV: `924b51ee888068fb378789115fc651377e82efba97b5cffbe5fd3cdb59137cbf`
- Archive analysis JSON: `adaec35095949283edb83369c4fd97ae7b54f503e8ec7afc621b611bd5e3f54f`
- Archive analysis script: `9476da02942663571d1ec67f68cd27b597bf450ee13d72bc6dcef2bc8206c2ed`
- Archive source manifest: `51779f123f9ffb015e9769ad4f303a6e2d63a99c47dd8b0205a8ed93b799b4b9`

## Manifest provenance correction (2026-12-20)

The three mutable-document entries in `E1-GROWTH-READOUT-MANIFEST.sha256` were checked against the immutable readout merge revision `b6ab4814c52a9ad22e232e3791c6b35f6a6df22a` using `git show <revision>:<path> | sha256sum`. All match the manifest: `FINDINGS.md` `2d55d5bee589350c4d6ea099f8c5d188820bd5134c5a324797ad90dd23fa5ecf`; `docs/material-time.md` `aa5139ad82dd5896b62a73349b99cd5eb45a19cca9db5005d12c192bafdeee77`; and `docs/material-time/mg-rel-05/STATUS.md` `f5b562c410eb9e840611eeef32faa9ebba9f299cd2d0787a21c7d2bcca28ac2d`. Their differing hashes in the later working tree are expected append-only changes, not manifest errors. The three entries are verified at the immutable readout revision; this does not assert that they match current mutable files.
