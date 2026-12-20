# MG-REL-05 campaign handoff and documentation map

[NEXT-96 hour review](runs/NEXT-96/hour1/FINAL.md) contains the independent distance replication, g9 conditional validation, negative controlled-cut result, clock comparison and computational optimizations. See [final queue snapshot](runs/NEXT-96/hour1/QUEUE.md).
[NEXT-96 dispatch guide](flow-next/README.md) assigns three agent graphs with [coordinator checkpoints](flow-next/Q.md). Its pinned queue counts are historical snapshots.
[Analytical deductions and counterexamples](deduction/README.md) extend the 20 December review with finite composition bounds, bridge dynamics and conditional terminal scaling.

[20 December retrospective](RETROSPECTIVE-5182.md) covers successes, failed criteria, corrections, evidence limits and the 5,182-task pilot checkpoint.

The universality question remains open. MG4 provides a positive focused finite-window geometry and common-composition result, and MG5 has begun historical verification and preparation of a wider, independently seeded campaign. This checkpoint is a status and evidence handoff following the author's request for a full summary. It is not a completed universality experiment.

## Historical chain and immutable evidence

| Stage | Status | Canonical documentation |
| --- | --- | --- |
| MG-REL-02 restricted geometry and local models | Prior results, including conditional/negative outcomes and pending calculations | [MG2 review](../mg-next/MG2-10/READOUT.md), [genealogy](../mg-next/MG2-00/model-genealogy.json) |
| MG-REL-03 supplied-composition local lineage | 144/144 focused A4 diagnostics, 6/6 G1 for lineage and matched shuffle at p=.75 | [Complete continuation review](../mg-rel-03/CONTINUATION-READOUT.md), [evidence manifest](../mg-rel-03/continuation-manifest.json) |
| MG-REL-04 endogenous local rule | 2,040 initial observations, 324/324 focused full depth, q=.50 ε=.25 candidate and shuffle 6/6 in both roots, common composition and matched ordering criteria fulfilled | [Cheap readout](../mg-rel-04/READOUT.md), [focused depth](../mg-rel-04/DEPTH-FOCUS.md), [mechanism derivation](../mg-rel-04/MECHANISM-REVIEW.md), [immutable merge PR48](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/commit/a274bdaf5e70f516a1e4d4f3ef10cc8326d8fc54) |
| MG-REL-05 stage 00 | Independent historical reconstruction and raw-data controls. Historical full-depth remainder is a distinct resumed queue. | [Audit00](audit00/README.md), [raw aggregate](audit00/raw-aggregate.json), [small controls](audit00/small-controls.json), [recreation progress](audit00/recreation-progress.json), [historical operational wrapper](../mg-rel-04/depth_historical.py) |

MG4's selected parameter pair remains exploratory because selection and complete focused depth used the same six paired history identifiers. The positive result is finite and conditional. Strong local inheritance retains root influence, symmetric innovation tends to erase it, and balanced/identity cheap controls leave the distinct role of topology-dependent copying open. MG5 is designed to test transfer with genuinely new histories and predeclared grammars.

## New campaign preparation and outstanding documentation

| Work package | Recorded evidence or implementation | Remaining evidence and required documentation |
| --- | --- | --- |
| 00 Historical verification | [Audit report](audit00/README.md), [manifest checks](audit00/manifests-before.json), [small controls](audit00/small-controls.json), [raw aggregate](audit00/raw-aggregate.json), [recreation progress](audit00/recreation-progress.json) | Record final comparison of all 40 replicated depth cells and separate full historical queue coverage. Audit any unverified modes and preserve original results. |
| 01 Preregistration and power | [Protocol draft](PROTOCOL.md), [H1–H7 specification](hypotheses.csv), [model definitions](models.json), [seed namespaces](seeds.json), [pilot task ledger](tasks.jsonl) | Freeze executable source and task manifest, validate corrupted-checkpoint recovery and task implementation, perform pilots, simulate statistical power, freeze confirmatory sample sizes and blind release. |
| E1 fresh history replication | [Growth runner](runner.py), [native G1 implementation](diagnostics.py), [mechanism notes](MECHANISM-IMPLEMENTATION.md), [tests](test_diagnostics.py) | 80 branch-history growth tasks and 752 full-depth cells in initial pilot; report all paired gates, uncertainty and exact matched contrasts. New confirmation and blind pools still unreleased. |
| E2 asymmetric flip | [Drift and kernel implementation](mechanisms.py), [exhaustive tests](test_mechanisms.py), [rule definitions](models.json) | Execute all asymmetric cases, absorbing controls, predict mean recurrence and separate composition and graph effects. Report scale and drift residuals. |
| E3 topology and age | [Replay implementation](replay.py), [tracked growth](runner.py), [derivations and control definitions](MECHANISM-IMPLEMENTATION.md) | Deterministic replay of 204 historical branch histories and frozen graph interventions; new evolving K+/K−/K0, exact block and age-shuffle comparisons. Record scarcity versus cancellation and uncertainty. |
| E4 parameter map / criticality | [Frozen full grid](models.json), [pilot ledger](tasks.jsonl), [preregistered densification](PROTOCOL.md) | Execute all 8,000 branch-history tasks (some shared with E1/E2), report phase map with uncertainty, centered correlations, Binder cumulant, peak shifts/crossings, comparison of crossover/null/transition and held-out predictions. |
| E5 grammar and size | [Exhaustive motif enumeration](motif-enumeration.json), [source](motifs.py), [exact calibration](calibration.json), [grammar definitions](models.json) | Implement and validate independent scaling/transport estimators, alternative schedules and starting graphs; collect g3–g7 then g8/g9 benchmark, use two training grammars and sequestered third grammar. Report curves, residuals, confidence intervals and grammar agreement matrix. |
| E6 characteristic scale | [Predeclared hypotheses and protocols](PROTOCOL.md) | Implement two coarse-graining schemes, crossover/correlation/relaxation diagnostics, graph-scale vs size models, independent observable prediction, calibration requirement. |
| E7 propagation | [Predeclared probes and thresholds](models.json), [design](PROTOCOL.md) | Implement discrete walk, continuous heat and wave probes, exact small controls, conservation/convergence, front and tail curves, growth-state transfer, independent metric. |
| Literature | [Initial source review](LITERATURE.md) | Complete novelty comparison with verified DOI/arXiv bibliographic details, explicit closest known results and scope. |
| H1–H7 and U0–U4 | [Hypotheses and criteria](hypotheses.csv), [protocol](PROTOCOL.md) | Final decision table and uncertainty using independent datasets. U1–U4 cannot be promoted on MG4 evidence or implementation alone. |

Documentation belongs in this project only. Append significant findings and limitations to the root [FINDINGS.md](../../../FINDINGS.md), update [material-time.md](../../material-time.md), and retain per-stage source/evidence manifests, stable IDs, raw outputs and commands in this directory. The old work remains at its immutable revisions; new historical depth files have a separate continuation manifest. The coordination records for this campaign must use MG5's own records because only the STO repository is authorized for modifications.

The pilot ledger has 10,640 unique tasks at this checkpoint, with overlapping experiment membership. Its validation confirms internal IDs and dependencies. It has not been released for fresh scientific runs. In particular `scaling.py` and the statistical power/reporting implementation for the complete campaign are still absent. The 1,280 probe tasks are plans, not measurements. Alternative schedules, initial graphs, g8/g9 benchmarks and blind/confirmation tasks are designed but not fully implemented or released. No fresh pilot outcome was opened, and no experimental conclusion follows from the six passing implementation tests. The historical continuation and reconstruction ran with an aggregate three CPU workers, each 3 GiB virtual-memory cap and single-thread BLAS.

## Stable historical continuation checkpoint

At 23:19 UTC, 67 of the 1,660 historically pending MG4 cells have been completed, bringing total coverage to 391/1,984. The 1,593 remaining cells are explicitly pending. Independent audit passes for all 67 new graph records, 41 spectra and 52 projector ranks; there are no blocked or unverified new cells. q=.75 ε=.10 candidate T-root passes 6/6 in the newly completed depth; D-root remains unavailable. [Full continuation readout](../mg-rel-04/HISTORICAL-CONTINUATION.md), [independent audit](../mg-rel-04/depth-historical-audit.json), [new evidence hashes](../mg-rel-04/depth-historical-manifest.json). This queue was paused at a drained boundary for the requested handoff. No new MG5 pilot task was executed.

## Stage 00 complete

The four h121 root/candidate/shuffle histories were fully recreated, and all 40/40 depth scientific payloads agree exactly, including 24 spectra and 16 complete projector records (32 complete ranks). All 112 cheap/sequence/snapshot/trap artifacts and eight random snapshots are byte-identical to the historical archive. The only depth JSON differences are the separately excluded runtime field. No divergent scientific fields. [Audit report](audit00/README.md). U0 is supported in the tested range. U1–U4 are not run in the new campaign. [Current H1–H7 and U0–U4 decision register](DECISIONS.md) keeps the historical evidence separate from new conclusions. All stopped research workers were confirmed at stable boundaries.

## Execution allocation

[Staged execution plan](EXECUTION-PLAN.md) and [measured-cost budget](execution-budget.json) define the resource and dependency sequence from release preparation to final blind validation. The historical remaining queue has estimated 21.46 CPU-hours (ideal 7.15 wall hours at three workers); E1 pilot depth has estimated 10.14 CPU-hours (ideal 3.38 wall hours). The minimum 32+32 independent E1 confirmation and holdout depth alone extrapolate to about 27 ideal wall hours, before the other experiments. These estimates are based on recorded MG4 timings and must be revised after actual MG5 benchmarks. The campaign is a multi-day allocation. No new scientific pilot run was started in producing this schedule.

## Five-agent dispatch graph

[Five-agent flow](AGENT-FLOW.md), [machine-readable DAG](AGENT-FLOW.json), [agent briefs](AGENT-BRIEFS.md), [validation output](agent-flow-validation.json). Five `gpt-6-luna` high-reasoning roles are available; the current session has three concurrent child slots, so the five logical roles are rotated by dependency readiness. The graph contains 29 nodes and 43 edges, with separate pilot/confirmation/blind release gates, independent historical continuation, and a single new-campaign queue. Validated against the stored historical and pilot denominators. No agents were dispatched or results computed solely by this operational graph revision.

## L2 release-blocker checkpoint — 2026-12-20

The E3 archive replay now has a deterministic 204-row task manifest and per-task atomic state records. `python replay.py --plan` creates or verifies the frozen queue; `--queue-status` reports task states; `--resume` retries every non-computed task. Each record binds the task ID to the queue hash. Existing output completion checks tolerate malformed JSON as incomplete. No archive replay was executed in this checkpoint. The E1 ledger audit confirms exactly 752 depth tasks: 224 spectrum and 152 modes per generation (g6 and g7), with the frozen tag allocation base/10/random = 320/288/144. This is a task denominator only; none of those tasks are thereby measured or released.

Unresolved blocker: campaign state still needs the coordinator's release manifest and broader execution admission review; replay queue preparation does not authorize E1/E3 numerical tasks. Full-depth task ledger verification command: `python -c 'import json; r=[json.loads(x) for x in open("tasks.jsonl")]; d=[x for x in r if x["kind"]=="depth" and "E1" in x["experiments"]]; print(len(d))'` from this directory.

### E3 archive replay completion — 2026-12-20

All 204/204 immutable archive jobs completed serially; each replay matched archived graph hashes and D counts at g3–g7 and checked interface decomposition and applicable candidate drift identities. Queue status is COMPUTED=204, with 1,020 checkpoint records. Sum of task-reported replay durations is 595.187 seconds; maximum task duration 3.410 seconds. Process/task RSS was not instrumented. Per-task state and replay outputs are hash-indexed in [audit manifest](historical-replay/audit-manifest.json), which records queue SHA-256 `17332661e3050f2ad154e3eb8d9867a8532b3c020023864ada4628c39c0c16bb`; audit manifest SHA-256 `e027d2fb4cf9ca550274bf409e69ce266475a0a5124b56859518251ad09289b6`. This is deterministic archive reconstruction, not an independent replication or new pilot result.

### Campaign recovery test checkpoint

`campaign.state` now rejects task identity/status corruption and marks computed state with a code-hash mismatch STALE, so it is admitted for a new run. Added focused tests for missing/corrupt states, mismatched task identity, dependency gating, computed-task idempotency and stale code hashes; all 5 pass. Remaining scheduler limitation: dependency failures are omitted from eligible tasks but do not yet create a child BLOCKED state; output verification checks existence/completion through runner APIs but does not persist and compare a canonical output-data hash in the state record. Full resume/recovery and end-to-end scheduler tests remain unperformed because pilot execution is gated and scaling is unavailable.

### Scheduler integrity closeout — 2026-12-20

The scheduler now writes BLOCKED child records with dependency IDs and terminal prerequisite status; it records canonical sorted output manifests (relative path, byte size, SHA-256) for completed tasks and compares them on state load/resume. Growth manifests include expected generation rows, cheap diagnostics/traps and the final sequence plus metadata; depth includes result and generated NPZ where present; probe includes the result record. State task identity and code hash remain checked. The pilot release gate is unchanged. Eight focused tests pass, including an inline synthetic parent/child plan where the first run loses the parent before state checkpoint, then restart computes parent and child exactly once; separate cases verify failed-dependency BLOCKED state and output tamper becomes STALE. No real pilot task ran. The task outputs from the 204 replay queue remain COMPUTED=204.

## Five Luna High iteration checkpoint

[Iteration review](ITERATION-REVIEW.md) records all five assignments, the current 562/1,984 historical measurements (171 added, 1,422 pending), 204/204 archive replays with 1,020 checkpoints, implementation controls and concrete prerelease blockers. New pilot remains 0/10,640, with confirmation and blind unopened. The coordinator found that TD and model A have equal literal motif edge sets, corrected endpoint MSD and identified unresolved snapshot, source-rank, phase-analysis and power issues. The review supersedes any premature claim of readiness in individual implementation reports.

## Three-agent coordination revision

[Shared three-agent contract](THREE-AGENT-COORDINATION.md) and [machine-readable DAG](THREE-AGENT-FLOW.json) replace the five-role rotation for future execution. Three Luna High agents own [growth/history](FLOW-AGENT-A.md), [geometry/propagation](FLOW-AGENT-B.md), and [integrity/statistics/review](FLOW-AGENT-D.md). The 36-node, 60-edge graph retains all prior scientific nodes and dependencies and adds seven concrete readiness prerequisites. The coordinator retains release, scheduling and integration authority. Baseline 562/1,984 historical, 204/204 archive replays, 0/10,640 fresh pilot; no new measurements in this revision.

## Three-agent execution — archive mechanism observation

All 204 prior replay histories were analyzed from archived payloads with [archive_analysis.py](archive_analysis.py) and [stratified evidence](historical-replay-analysis.json). Pooled cancellation falls from .3333 to .04757 (defined denominator only, g3→g7) while median normalized absolute mass stays near .0027–.0028; shuffle has stronger compensation and greater interface mass than candidate at g7. This descriptive result supports compensation as a plausible contributor but does not establish a topology-copying causal mechanism. Parent-age vectors were unavailable in archived replay records. H3 remains inconclusive. The [E5 prerelease draft](ADDENDUM-01.md) adds 7,040 planned tasks, subject to readiness and release; [validation](addendum-01-validation.json) records the current union of 17,680.

Historical first three-agent window drained to 601/1,984 (39 newly computed, 1,383 pending); independent audit passed for all 277 added historical cells since the focused baseline. q=.75 ε=.10 candidate and balanced both pass G1 6/6 for both roots. Other branches remain partially unavailable. See [historical continuation](../mg-rel-04/HISTORICAL-CONTINUATION.md) and [audit](../mg-rel-04/depth-historical-audit.json). New scientific pilot remains unreleased.

Second historical window drained at 634/1,984 (+33, 1,350 pending); independent audit passes on 310 additional cells (186 spectra, 248 verified projector ranks). New pilot gate remains closed pending the final bounded probe resource control.

## Frozen pilot release C-02

[Readiness review](PILOT-READINESS.md) and [release manifest](PILOT-RELEASE.json) record 58 final passing MG5 tests and six synthetic schedule/start integrations; measured g6/g7 native growth/cheap, g6 native depth and bounded g6 probe controls. The 17,680-task union includes the frozen original 10,640 and 7,040 E5 additions. No scientific task has been admitted at freeze. Full event-level propagation stays cost-gated; 10% rewired tags/ancestry unavailable. Confirm and blind remain closed pending pilot data and preregistered power/predictions.

## First scientific pilot admission

Four E1 growth histories completed under family 50, history 201: pure T, pure D, candidate T-root and balanced T-root, g3–g7. 4/17,680 total tasks COMPUTED, 17,676 pending, no failures or stale/corrupt states; [audit](campaign-audit.json), [status](campaign-status.json). One-worker capped admission of 120 s drained successfully. Task wall times 40.20, 32.90, 34.94 and 33.07 s, process peak RSS 562,760 KiB; 26 MiB data on disk. This is initial cost/operational evidence only; no complete history-block H1/H2 analysis yet. Admit subsequent E1 growth with up to three workers within measured system reserve.

Third historical window drained at 672/1,984 (+38, 1,312 pending); independent audit passes all 348 historically added cells (210 spectra, 276 projector ranks). Fresh family50 E1 growth admissions proceed separately under the frozen pilot release.

## Second scientific pilot admission

Three-worker E1 growth admission added 43 tasks (47/17,680 total, 17,633 pending). First four history growth blocks complete; history 205 partial. All 47 artifact states independently checked with zero audit errors. Task wall times across admissions 19.75–43.28 s, median 32.95 s, maximum RSS 562,760 KiB; data 305 MiB. No native depth cells yet; no complete G1 or independent replication decision. Continue remaining E1 growth histories and then E1 depth. [Audit](campaign-audit.json), [status](campaign-status.json).

Fourth historical window drained at 702/1,984 (+30, 1,282 pending); independent audit passes all 378 historical-extension cells (228 spectra, 300 projector ranks). Fresh E1 growth admissions proceed separately.

## E1 growth complete

80/80 independently seeded E1 growth tasks completed (all eight histories and ten arms/history); 752 E1 depth tasks pending, 17,600 total pilot tasks pending. All 80 state/artifact manifests independently audited without errors. Across admissions, median growth task walltime 32.73 s (18.43–43.28), peak RSS 562,760 KiB; actual data 518 MiB. Growth-only exploratory readout assigned to independent reviewer; full G1 remains pending. [Operational addendum 02](OPERATIONAL-ADDENDUM-02.md) adopts the reviewed cached scheduler with unchanged native scientific worker for depth and later admissions.

Fifth historical window drained at 734/1,984 (+32, 1,250 pending); independent audit passes all 410 extension results (246 spectra, 328 projector ranks). q=.75 ε=.10 shuffle T root full gate 5 PASS/1 FAIL; D root unavailable. E1 growth complete, depth admission active under unchanged worker.

## E1 fresh growth exploratory result

[Growth readout](E1-GROWTH-READOUT.md) independently analyzed the eight family50 blocks, verified 832 source artifacts, retained all per-history values and 83 simultaneous contrasts. g7 10%-disturbed F64 paired benefit .12497 [.12082,.12912] T root and .13230 [.12418,.14043] D root; candidate active/cumulative root gaps −.03244 [−.07573,.01086] and −.03485 [−.08139,.01169], with intervals wholly within the registered ±.10 band. The pilot reproduces the historical cheap-effect magnitude; full G1/confirmation/holdout remain pending. No thresholds changed.

## First native depth window

12/752 E1 depth tasks completed (92/17,680 total pilot, 17,588 pending), all state/artifact audits pass. Independent native stored [depth audit](e1-depth-audit.json) verifies 8 spectra, 14 nested stages, 4 mode records and 8 projector ranks, zero unavailable computed results, 740 pending. g7 native pure-T spectrum 387.28 s and pure-D base/10 spectra 563.93/567.33 s, random 219.90 s; actual measured cost exceeds prior historical prefix estimates. Continue unchanged native solver; exact-prefix synthetic transfer benchmark under independent review.

Sixth historical window drained at 752/1,984 (+18, 1,232 pending); independent audit passes all 428 extension cells (258 spectra, 340 projector ranks). Native g7 cost elevated during concurrent MG5 depth run; no thresholds or numerical results changed.

## Second E1 depth and seventh historical checkpoints

Pilot: 110/17,680 total computed (80 growth, 30/752 depth; 722 E1 depth pending, 17,570 total pending). State/artifact audit checks 110, zero errors. Independent native depth audit passes 18 spectra, 31 stages, 12 mode records and 24 ranks. Historical: 772/1,984 (+20, 1,212 pending), 448 extension checks, 270 spectra, 356 ranks, zero blocked/unverified. Exact g7 prefix parity verified but slower on concurrent host; no activation. [Operational addendum 03](OPERATIONAL-ADDENDUM-03.md) defines a two-worker-per-queue trial at the same frozen criteria. Exploratory growth [summary figure](e1-growth-readout/e1-growth-summary.svg) plots previously audited paired contrasts.

## Lower-contention trial checkpoint

Historical 791/1,984 (+19, 1,193 pending), audit 467 extension cells, 281 spectra/372 ranks. Pilot 121/17,680 (80 growth +41/752 depth; +11 depth, 711 E1 depth pending, 17,559 total pending), native stored audit 25 spectra/32 ranks, state audit 121 without errors. [Trial readout](OPERATIONAL-ADDENDUM-03.md): two workers per queue produce comparable aggregate throughput with reduced g7 service time on this small nonpaired sample; retain two workers and use 900 s admissions. [Independent universality literature review](UNIVERSALITY-LITERATURE-REVIEW.md) documents nearby models and scope differences; novelty unknown.

Archive/self-review update: [readout review](E1-READOUT-ARCHIVE-SELF-REVIEW.md) verifies all 832 E1 input hashes and reproduces all 83 exploratory contrast vectors/intervals and minority minima. It corrects archive scope: low normalized interface mass and increasing cancellation coexist; the g7 stratum median cancellation range is .002935–.592890. No causal separation or final H3 claim. The exploratory 83-member family is broader than the future fixed primary confirmation family; keep eight history blocks as the unit and do not infer G1 power before depth completion.

Independent E1 growth verification: all 832 source hashes/400 raw records/83 whole-history contrasts and 10,000 bootstrap intervals reproduced exactly, maximum discrepancy zero. [Verifier report](E1-GROWTH-READOUT-INDEPENDENT-VERIFY.md). The future [confirm/holdout framework](CONFIRM-HOLDOUT-PLAN-DRAFT.md) passes eight synthetic checks; no future family ledger generated. Full G1 and complete pilot power remain pending.

Independent paired archive mechanism contrast: candidate normalized gross interface mass is lower than exact shuffle in 40/40 parameter/root/generation strata, while its imbalance ratio is higher in 39/40 (shuffle has stronger relative cancellation). Equal-weight stratum mean differences −.004754 mass and +.239686 imbalance. [Exploratory paired summary](ARCHIVE-COMPENSATION-EXPLORATORY.md) retains six history blocks, all raw contrasts and marginal intervals. This separates observed relative patterns, no causal mechanism claim. H3 remains inconclusive.

## Joint ninth historical / depth checkpoint and mixed admission

Historical 821/1,984 (+30, 1,163 pending), independent audit 497 extension cells, 299 spectra/396 ranks; q=.75 ε=.10 native G1 complete for all branches/roots (candidate/balanced/identity 6/6 each root, shuffle T 5/6 and D 6/6). Pilot 141/17,680 (80 growth +61/752 depth; 691 E1 depth pending, 17,539 total pending), independent depth audit 37 spectra, 63 stages, 24 mode records and 48 ranks; state audit 141 no errors. [Mixed admission amendment](OPERATIONAL-ADDENDUM-04.md) adopts two E1 depth lanes plus one independent E2/E3→E4 growth lane, with existing lock and worker, 16 synthetic tests and independent review. Historical two-worker queue remains separate. Future planner 9 structural tests passed, no future ledgers released.

Partial state-gated E1 G1 checkpoint [readout](e1-growth-readout/E1-CHECKPOINT-20261220.md): 80 growth +69/752 depth (683 pending) at readout time. Candidate both roots and balanced/identity/shuffle T have one PASS each from h201, seven pending; remaining D-root arms eight pending. No complete arm, no numeric power. Corrected relative-path adapter bug (failed diagnostic preserved); no scientific state corruption. Pilot mixed admissions continue.

## Exact identity root-memory prediction

[Derivation](E2-IDENTITY-ROOT-MEMORY.md) and [predictions](identity-root-memory-predictions.json) give an exact finite expected composition product; asymptotic root-gap exponent `(6/5)(1−q)(a+b)`. At g7, q=.50 a=b=.25 predicts gap .03233, while q=.75 a=b=.10 predicts .50882. At fixed q and positive a+b, asymmetry changes the fixed point but not the gap factor. Published pilot candidate gap .03244 is descriptively compatible with the simple identity expectation. No live E2 measurements read; compare prospectively with all asymmetric arms and interventions. No geometry universality claim.

## First mixed pilot admission

Mixed 900s window added 88 tasks: E1 depth 20 and E2/E3 growth 68, zero failures. Total 229/17,680 (148 growth, 81/752 E1 depth; 17,451 pending); independent state audit checks 229, no errors. Native E1 audit 49 spectra, 83 nested stages, 32 mode records and 64 ranks; 671 E1 depth pending. Lane final counts: E2/E3 growth 132/656 (including shared E1), 524 pending; E4-only growth 7,872 pending. Previous 2-depth-worker window added the same 20 E1 depth cells; the extra growth lane added independent evidence at comparable depth task count on this nonpaired sample. Continue mixed mode under live resource cap. [Primary E1 power-family plan](E1-PRIMARY-POWER-PLAN.md) separates 12 confirmation criteria from exploratory columns, properly orients F64 shuffle−candidate, and requires complete depth. Analysis-only E2/E3 reader now validates release, sidecar hashes, residuals, match provenance and distinguishes NOT_PLANNED generations from missing expected observations.

Tenth historical window drained at 851/1,984 (+30, 1,133 pending), independent stored audit 527 extension cells (317 spectra/420 ranks), zero blocked/unverified. Two 900s historical workers continue alongside mixed MG5 admissions.

Second mixed checkpoint: 310/17,680 pilot (206 growth, 104/752 E1 depth), 17,370 pending; all audited, 84 verified ranks. Historical 881/1,984, 1,103 pending, 444 verified ranks. All eight h201 G1 rows PASS; other seven histories pending. [G1 checkpoint](e1-growth-readout/E1-CHECKPOINT-20261220-H201.md). [E5 synthetic resolution](E5-STOCHASTIC-RESOLUTION.md) shows the 32×32 estimator does not robustly resolve ds or return curves at fixed tolerances; separate method calibration required. [E3 reader specification](E3-H3-READOUT-SPEC.md) prepared result-blind.

Third mixed checkpoint: 386/17,680 pilot (261 growth, 125/752 E1 depth), 17,294 pending; all audited, 100 verified ranks. Historical 911/1,984, 1,073 pending, 468 ranks. Synthetic analysis-only checks now cover [E5 trace precision](E5-IRREGULAR-TRACE-EXTENSION.md) and independent [audit](E5-TRACE-ESTIMATOR-INDEPENDENT-REVIEW.md), [E6 scale](E6-SCALE-CANDIDATE-SYNTHETIC-REVIEW.md) and [E7 diagnostics](E7-SYNTHETIC-DIAGNOSTIC-ADDENDUM.md). These do not resolve campaign hypotheses.

Fourth mixed checkpoint: 466/17,680 pilot (321 growth, 145/752 E1 depth), 17,214 pending; all audited, 116 verified ranks. Historical 941/1,984, 1,043 pending, 492 ranks. E2/E3 partial state-gated bundle verified, partial analysis pending. [Operational addendum 05](OPERATIONAL-ADDENDUM-05.md) permits a measured optional fourth mixed worker while preserving all scientific tasks. [Resource envelope](E4-E7-RESOURCE-ENVELOPE.md) records E4 and probe cost assumptions.

Partial E2/E3 checkpoint 466 readout now recorded: E2 268/640 history slots computed; H3 3/8 complete primary history blocks, small descriptive evolving K+−K− active-share differences and 90/90 available frozen intervention checks passing. [Full partial review](e2-e3-readout/PARTIAL-CHECKPOINT-466-REVIEW.md). No confirmation or power decision.

Four-worker trial drained: pilot 585/17,680 (420 growth, 165/752 E1 depth), 17,095 pending, all audited, 132 verified ranks. Historical 971/1,984, 1,013 pending, 516 ranks. Trial added 119 cells (99 growth and 20 depth) in 1041.031 s, compared with earlier 76–88 cells at cap3; retain cap4 subject to live resource gate. [E5 synthetic margin limits](E5-FSS-MARGIN-CALIBRATION-REVIEW.md), [E6 grouped analysis](E6-GROUPED-SYNTHETIC-ADAPTER-REVIEW.md) and [E7 event-growth fixture](E7-EVENT-GROWTH-SYNTHETIC-REVIEW.md) are method checks only.

Partial E2/E3 checkpoint 585 readout now recorded: E2 340/640 history slots computed; H3 4/8 complete primary history blocks, small descriptive active-share differences and 135/135 available frozen intervention checks passing. [Full partial review](e2-e3-readout/PARTIAL-CHECKPOINT-585-REVIEW.md). No confirmation or power decision.

Second four-worker mixed checkpoint: 706/17,680 pilot (521 growth, 185/752 E1 depth), 16,974 pending, all audited, 148 verified ranks. Historical 994/1,984, 990 pending, 536 verified ranks. [g7 scratch benchmark](scratch-probe-benchmark/manifest.json) measured 717.438 s and 663,024 KiB peak, event-level E7 blocked. [Resource envelope](E4-E7-RESOURCE-ENVELOPE.md) estimates linear-size scenario only. [E5 metadata projection](E5-TRACE-FAMILY50-METADATA-PROJECTION.md) verifies 160 exact narrow released rows, no g8/g9.

Partial E2/E3 checkpoint 706 readout now recorded: E2 416/640 history slots computed; H3 6/8 complete primary history blocks, small descriptive active-share differences and 175/175 available frozen intervention checks passing. [Full partial review](e2-e3-readout/PARTIAL-CHECKPOINT-706-REVIEW.md). No confirmation or power decision.

[Analytical iteration summary](ITERATION-ANALYSIS-20261220.md) consolidates the current evidence and scientific decisions, including the exact g7-size synthetic BFS cache benchmark and trace worker validation gaps.

Final drained analytical handoff: 839/17,680 pilot (630 growth, 209/752 E1 depth), 16,841 pending, all 839 audited, 168 verified ranks. E2/E3 growth union 614/656, 42 pending. Historical 1,021/1,984, 963 pending, 556 verified ranks. Both numerical queues stopped at audited boundaries; no new window started. Full repository tests 216 passed/2 skipped; expanded MG5 154 passed with one expected flat-fit warning. [Iteration analysis](ITERATION-ANALYSIS-20261220.md).

Final partial E1 [G1 readout](e1-growth-readout/E1-PARTIAL-CHECKPOINT-839.md): h201/h202 complete, all eight arms 2/8 PASS and 6 pending, exact marginal lower confidence bound 0.0463893. No power or confirmation.

[Operational addendum 06](OPERATIONAL-ADDENDUM-06.md) enables incremental scheduling on resume. The zero-admission audit confirmed 839 computed pilot tasks. Sparse walk acceleration remains an analysis prototype.

[Operational addendum 07](OPERATIONAL-ADDENDUM-07.md) records full scratch parity outside E6 relaxation. The frozen solver failed on g5–g7. A checked shift-invert prototype succeeded on one TD history. Further topology and memory validation precede release. Pilot and historical counts are unchanged.

Resumed from the [839 graph](REMAINING-FLOW-839.md). The first recovered
pilot audit checked 893/17,680 states with no errors, including 220/752
E1 depth cells and 178 verified projector ranks. E2 was complete at 512,
E3 at 141/144. [Repeated admissions](WINDOWS-839.md) are active beyond
this immutable point. [Controlled B0 comparison](B0-TRANSFER-839.md)
and [independent review](e5-trace-scratch-d839/REVIEW.md) rule out using
the bare frozen E6 success flag for inference.

[Complete E2/E3 pilot readout](e2-e3-readout/COMPLETE-PILOT-656-REVIEW.md)
at the 896-state publication subset. A clean checkout of 42ab85b1 with
only the three remaining E3 tasks added passed the independent full-state
audit. The corrected incremental reader reproduced all three JSON hashes.
215 expanded tests passed with one expected flat-curve covariance warning.
Pilot scope only. The live supervisor continues beyond this subset.

Published checkpoint 1,069 / 17,680 pilot and 1,051 / 1,984 historical.
All staged pilot state files passed audit in an isolated index export.
E1 depth 230/752, E2/E3 growth 656/656, E4 growth 295/8,000. Shared
experiments overlap. Local supervisors continue past publication.

## 2026-12-20 · 2,551 pilot states audited

Independent windows continued beyond the last published 1,069 states.
[MG5](campaign-status.json) now has 2,551 recorded successes and 15,129
pending. E1 depth 323/752, 260 verified projector ranks. E4 covers 1,684
of 8,000 growth IDs including shared work. MG4 covers 1,171/1,984 with
676 verified extension ranks. [Window evidence](window-evidence/SHA256SUMS)
and [restart](WINDOWS-839.md) retain the separate denominators.

[REC01–03](RECOVERY-REPORT.md) are separate exploratory controls. No
active recovery criterion passed. REC02 found coupling sensitivity and
REC03 found marginal shifts in the gap after rewiring and F64 after tag
permutation. [Engine 08](engine08/README.md) remains outside production.
Historical coverage advanced to 1,201/1,984 with 700 verified extension
ranks. Confirmation and blind sets remain unopened.

## 20 December 2026 · Audited snapshot at 4,513 pilot tasks

[Shortcut report and replay](SHORTCUTS-REPORT.md) covers REC04–05 and the Engine 09 sandbox. MG4 has 603 outstanding and MG5 has 13,167 outstanding at this cutoff. Check `systemctl --user status mgrel839-{history,pilot}.service --no-pager` before using the [drained restart commands](WINDOWS-839.md). Both supervisors were active at capture. Avoid duplicate writers. Finish E1 and evaluate power before confirmation. Next check common-slot feasibility across 2–4, 5–9 and ≥10 hops without reading gaps. Reserve new histories for a preregistered g6 challenge.
