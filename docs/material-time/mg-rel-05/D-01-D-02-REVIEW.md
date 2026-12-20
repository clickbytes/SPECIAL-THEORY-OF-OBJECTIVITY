# Agent D implementation review — 2026-12-20

Status: implementation in progress; pilot admission remains closed. This report covers scheduler and statistical tooling only. It is not a scientific measurement or release authorization.

## D-01: release and scheduler integrity

`campaign.py` requires `--release-manifest` for run/resume and accepts only a version 1 `stage: pilot` manifest. It verifies listed MG5 inputs and repository source files by SHA-256, verifies `code_sha256`, pins the original `tasks.jsonl` digest, and validates unique IDs and dependencies across the declared ledger union. It also checks exact original row serialization, required model/seed inputs, family 50 and histories 201–208, no family 52 or grammar C, canonical IDs, valid task schemas, and DAG acyclicity. The original task ledger remains unchanged at SHA-256 `aca6f9acd4a9feafdcea9ebe8d82260dc10b698a6f5d649ebc384b038f3022ed`. The scheduler takes a nonblocking exclusive `fcntl` lock before admission.

The 7,040-row candidate addendum passed synthetic release validation with the unchanged 10,640-row original ledger. Forged family-52 and unknown-dependency rows were rejected. A separate-interpreter kill/restart test on a temporary one-task queue confirms recovery after process loss before the state checkpoint. Status/audit/report/validate accept the union via `--release-manifest`. Output manifests include all sequence generations, JSON metadata sidecars and present NPZ companions. A blocked cheap output blocks only its matching generation/tag probe, while unrelated jobs remain eligible.

Release source validation requires explicit hashes for the MG4 source manifest, MG4 successor, MG3 run and trap audit, MG2 run/analyzer, material-time grammar/gadget modules, and MG4 depth/prefix/audit dependencies. The coordinator can pin the complete legacy source manifest plus these direct runtime and A4 dependencies.

Scheduler stale detection now hashes only `campaign.py`, `mechanisms.py`, `runner.py`, `diagnostics.py`, `scaling.py`, and the frozen protocol/model/seed inputs. Analysis or test additions do not stale completed task outputs. Release manifests continue to hash the larger source and data lists separately.

No pilot release manifest exists and no campaign job was admitted. This is synthetic scheduler evidence, not release authorization. The coordinator must freeze source and input hashes before admission.

## D-02: statistical primitives

Renamed `statistics.py` to `mg5_stats.py` to avoid standard-library shadowing. Existing whole-history paired bootstrap, Holm adjustment, simultaneous interval-containment equivalence classification, and one-sided exact Clopper–Pearson lower bound are retained. Added equivalence containment power with a familywise Bonferroni simultaneous interval and exact-binomial success power, defined as the probability the observed exact lower bound reaches a declared threshold. `combined_family_power_plan` selects the largest required n across family rejection, equivalence containment and exact-binomial success power, retaining at least 32 confirmatory and 32 blind blocks.

Synthetic controls include missing paired records (excluded only from complete-case continuous estimates and counted), correlated columns resampled by intact history rows, equivalence success and failure cases, family-size containment power, exact-binomial monotonicity, combined family sizing, and the 32-block floor. This is primitive calibration, not power calculation for all declared scientific families. Pilot vectors and final family definitions are not available, so numeric campaign power is unknown.

## D-03 synthetic integration

The baseline `uniform_edge` / `single_edge` path ran in a temporary root with RNG namespace `991122`, not the registered Family 50 stream. Growth g3, exact base and 10% metadata, static probes, scheduler `run_one`, persisted state, and canonical artifact manifests passed. Base metadata verified; 10% metadata explicitly says `BLOCKED_TRANSFER`, while its static probe still computed. All six schedule × initial-graph conditions (two schedules crossed with single-edge, path-2, and triangle starts) passed through growth, metadata, base/10% static probes, scheduler state, and artifact validation after B repaired canonical edge matching during ancestry replay. Native legacy cheap estimators are explicitly BLOCKED for non-single-edge variants while the graph snapshots and static probes remain available. No scientific task output was opened or written.

The first test version missed patching `campaign.STATE` and created three synthetic records in the real state directory. Those exact records were moved into [synthetic audit evidence](synthetic-audit/state-leak-20261220/) with hashes recorded there; the real state directory is absent. The test now redirects data, state, and logs into its temporary root before work. Their hashes are `6b07b51b3da951aff32fa64b939b1cc46a3ad603144eac225fe4b2b6945c586e`, `0b3eefe244aa7ef51ee311845032358df173e05cf8e0f12a28b447e7284f4f98`, and `f119867155f642a2b5989cf73d643cad199dc626268900b426e0a395de866674`.

A synthetic g6 baseline graph also completed native spectrum and projector depth under single-thread BLAS and a 3 GiB virtual-memory limit. Growth plus cheap outputs took 4.68 s; spectrum 22.89 s; modes 6.88 s. Both records were COMPUTED. Output SHA-256 values were spectrum `512ead4b31d4714d8f84248d151049029856f4f9ffd493d06b1218b34c932d4d` and modes `6826dd58beaf3a7070b2b0df31ca1465803f673c32d9567e67940a136871b9fc`. Outputs lived under a temporary directory, used the nonregistered `991122` RNG namespace, and were deleted after inspection.

## Audit context and reproduction

Read-only review of `audit00/README.md` finds the historical stage-00 claim recorded as 40/40 exact scientific payloads, with runtime seconds excluded, separate synthetic small controls, and an explicit caveat that reused Family 8 seeds are reproducibility rather than independent replication. The pinned stage-00 manifest checksum is `67664f09f6c3912c057052933aca36a8396e82dd07999b066e02d940057a3ced`. The historical full-depth continuation audit was not rerun here; no history output was changed.

Commands run from `docs/material-time/mg-rel-05`:

```bash
python campaign.py validate
python -m pytest -q test_campaign_recovery.py tests/test_statistics.py
```

Validation reports 10,640 original pilot IDs, all pending in the validator view, with confirm and blind not released. `python campaign.py plan` verifies exact frozen serialization; ledger SHA-256 remains `aca6f9acd4a9feafdcea9ebe8d82260dc10b698a6f5d649ebc384b038f3022ed`. Candidate union validation covered 17,680 rows. An eligibility scan took 0.203 s and returned 6,880 currently eligible rows, with no scheduler jobs launched by this agent. Latest combined MG5 suite: 58 passed in 29.87 s. Latest runtime code hash (`campaign.code_hash()`): `a7109966eada4f2e544ecac801783fce8d08d19c5f6997e65f84529851aa3766`. Current file hashes: campaign `5d2149b02e721215bd60bbf8a32d876d111f7e635e56197d17b226bf527d74aa`; geometry/propagation utility `aacf161eb1c44f1cf2a88f0f2799c82d5bbb2e6850b1130f4d95203ebae12020`; statistics utility `84f0f8d06f36c328fcc331ebba03da8f8d64228b55606faa7eee677def3b384d`; scheduler test `921f18fa9049f58d536db79a160fa18cf5defcf16c08c4c1570b13c5e8566e46`; statistics test `be9c167517281c5a3951f2951a350b6819aae77062ee19d271f1863189ea9c5d`.

Final pilot-readiness blockers: no release manifest has been created; confirm/blind and all scientific histories remain unopened; power is not estimable until pilot vectors and family definitions exist. E4 correlation estimates and H4 estimator precision still require a declared, independently validated uncertainty method. Large-graph probe runtime, memory and residual behavior remain bounded only by synthetic g6 evidence and need the coordinator's resource review before any release.

Unresolved next question: after A/B integration, do metadata-transfer invariants and required source/data manifests validate across all added pilot task variants?
