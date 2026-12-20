# Validation record

20 December 2026. All research in this session stayed within the separate STO-MGREL05 worktree and the approved scope. Existing production workers, original frozen inputs and the independent validation namespace remain separate.

## Repository and input checks

* Original MG4 source manifest, MG5 frozen planning manifest and previous deduction input/evidence manifests verified.
* Repository root `python -m pytest -q`: 216 passed, two skipped (20:55 CET). No production source modifications this session.
* NEXT-96 dependency validator and eight tests passed.
* Focused experiment suites run separately with one BLAS thread and 3 GiB VM: A4r2 3, B3 8, bridge variance 2, g8 2, canonical genealogy 3, ARC-C1 5, ARC-C2 4, ARC-C3 4, spectral guard 7, g8 capacity 4. Total 42 test executions, all passed. Additional complexity 2 and independent clock statistics 5 passed. The independent graph and numeric audits described in each report go beyond these unit tests.
* All 96 canonical g9 repeats and all 6,144 signed records independently replayed and separately scored. B's own 17-test suite and [85-file manifest](B/SHA256SUMS) passed.
* The 128-history replication verified all 128 checksums and independent statistics, exact support, fixed subset of 120 full graphs and 40 spectral gaps. The controlled-cut pilot independently replayed all 288 graphs and 18 g6 gaps.
* The clock audit independently validates every record digest, 18 quantities, 4,608 residuals, split-boundary graph reconstructions and the exceptional source. Its replay command passes all five tests.
* The spectral reduction audit includes deliberately failing original near-pole cases, exact small-matrix inertia checks, all 168 recorded large-bracket recounts, and incomplete exact guarantees for numerical guards. The v2/v3 improvements are scratch only.

Project-local artifacts are traced by [FINAL.sha256](FINAL.sha256) and their nested manifests. Replay commands are in the linked reports. Runtime fields and floating-point libraries can change last digits and compressed timestamps on a new run. Complete hour-long re-execution from zero was not repeated serially. Independent focused replays, exact finite controls and all recorded inputs support the stated checks.

GitHub Actions has consistently failed to start due to the repository account's billing lock, independently confirmed through check-run annotations in prior PRs. Local tests and verification are therefore the available validation. A successful merge does not imply the external CI ran.

## Clean archive replays after PR 101

* Verified all 709 files in the final evidence manifest from an isolated archive of the merged main branch.
* Regenerated the canonical g9 sampler from scratch in the archive. All 6,144 signed records reproduced exactly (CSV SHA256 `e2c73abcb8058733b9ace70637ecca85e19522795c5ec9418209217f1791c3ab`). Scoring and receipt checks passed.
* Independently replayed the A4r2 distance audit on 128 histories, including all 120 selected graphs. The verification JSON matched exactly and the maximum relative spectral-gap discrepancy was 1.2137546523405263e-10.
* Both prospective g6 ancestral transport outputs reproduced byte-for-byte.
* All three clock training/scoring outputs reproduced exactly from committed records.
* PR 101's GitHub Actions annotation again identified the account billing lock as the reason CI could not start.
