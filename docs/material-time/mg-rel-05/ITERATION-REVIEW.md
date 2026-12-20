# MG-REL-05 — five-agent iteration review (2026-12-20)

The universality question remains open. The strongest existing scientific evidence is the focused MG4 result at q=.50, ε=.25, supported by exact historical reproduction. Five Luna High roles ran in rotation under the three-child-slot limit. Their latest work adds archived measurements, replay evidence, implementation and control checks. Fresh MG5 pilot, confirmation and blind histories remain unopened.

## Evidence at this checkpoint

| Work | Status | Evidence |
|---|---|---|
| MG3 supplied composition | 144/144 focused depth; F64 benefit .119527 | [MG3 continuation](../mg-rel-03/CONTINUATION-READOUT.md) |
| MG4 endogenous composition | 2,040 initial observations, 324 focused depth, candidate/shuffle G1 6/6 in both roots at the selected pair, F64 benefits .127392/.131020 | [MG4 focus](../mg-rel-04/DEPTH-FOCUS.md) |
| MG5 U0 | 40/40 historical depth payloads reproduced exactly | [Stage 00](audit00/README.md) |
| L1 MG4 backlog | 562/1,984 computed, 1,422 pending; 171 added in this iteration | [Native ledger](../mg-rel-04/depth-results.json), [stored audit](../mg-rel-04/depth-historical-audit.json) |
| L2 E3 archive | 204/204 deterministic replays, 1,020 checkpoint comparisons; scheduler synthetic recovery tests 8/8 | [Replay audit](historical-replay/audit-manifest.json), [scheduler tests](test_campaign_recovery.py) |
| L3 E4/E5 | Sparse geometry controls, phase and ledger audit; transfer incomplete | [Scaling report](L3-SCALING-IMPLEMENTATION.md), [phase audit](L3-PHASE-AUDIT.md) |
| L4 E6/E7 | Static sparse operator controls; incomplete correlation, genealogy, event-time and front analysis | [Propagation report](L4-SCALE-PROPAGATION-IMPLEMENTATION.md) |
| L5 review | Synthetic statistical primitives, 4 tests; numeric power unknown | [Statistics review](L5-STATISTICS-REVIEW.md) |

## Coordinator corrections and remaining blockers

The initial scaling implementation measured the mean squared distances in the reachable BFS ball as MSD. The coordinator replaced it with squared geodesic distance of actual random-walk endpoints, added a stationary-weighted sampling control, denser times, and an exact small-cycle test. The wave output now distinguishes amplitude thresholds from quadratic local wave-energy radii. These are control results. Review the current code and tests for the final hashes.

The source audit also found that the source-class routine materializes `np.eye(n)` and performs all-vertex BFS. Replace it with bounded sampled-distance ranks and individual localized sources. The base graph loader expects `g*-growth.npz`, whereas the runner writes the cheap base snapshot to `g*-base.npz`. Verify the real runner→probe path using isolated synthetic artifacts. Fix fractional-percent SeedSequence inputs to canonical integer basis points; record seed stream conventions. Do not execute scientific probes until these issues are corrected. Preserve tags and ancestry in a separately versioned snapshot extension, keeping the old graph hash definition. Define the growth-event time and transfer rule before dynamic probes.

The E5 audit reported TD as missing grammar A. The coordinator checked the literal T and D edge sets in `models.json` against `mechanisms.TD.zero/one`: both are equal. TD is the existing implementation of A; retain existing IDs and document the alias, avoiding duplicate baseline jobs. The proposed extra A baseline and eight-history C blind counts in the L3 report therefore need correction before any addendum is frozen. C must use the final independent family 52 with at least 32 blocks. Additional schedule and initial-graph contrasts remain necessary. The current phase helper also uses cumulative D substitutions as if they were active edge tags and an incorrect edge-count formula; use `local.active_D_share` and group by generation, parameter, kernel and grammar. Its default holdout index -1 must be normalized before forming the training mask. Audit these methods before interpreting data.

Power tooling still needs equivalence power (interval containment), exact binomial success power and the full declared families; rejection power alone cannot size the equivalence experiments. Rename the local `statistics.py` module to avoid shadowing Python's standard-library statistics module when scripts share a process. Do not infer uncertainty from fit-point standard errors as though points were independent history blocks.

## Best next sequence

1. Continue and audit the historical 1,422 remaining cells with three capped workers. Preserve all records, report G1 branch/root decisions and update the historical manifest at each drained checkpoint.
2. In parallel, make one end-to-end synthetic growth→cheap→depth/probe→audit path work, including actual interrupted-process recovery, output schema and release-hash checks. Finish E3 interface summaries from the now available archive.
3. Freeze a numbered prerelease addendum for active-tag snapshots, ancestry, alternate schedules and initial graphs. Resolve TD/A alias, blind gating, fixed analysis windows and memory-safe source ranking. Validate physical-observable definitions on exact controls. Keep the original 10,640-row plan and document any added IDs and denominators.
4. Release the eight-history pilot after the documented gate passes. Benchmark E1 first with one worker, then execute all ready E1–E7 jobs under the shared resource limit. No retrospective selection of favorable outcomes.
5. Compute family power and seal confirmatory allocation (minimum 32 fresh blocks), then independently seal at least 32 blind blocks and grammar C transfer. Report H1–H7/U0–U4 individually, counterexamples and uncertainty. U0 alone is supported; U1–U4 remain untested in MG5.

## Documentation ownership

- Root [FINDINGS.md](../../../FINDINGS.md) is the append-only cross-stage index; include significant successes, failures, pending evidence, commands and immutable references.
- [Project overview](../../material-time.md) gives the scientific result in context. [STATUS.md](STATUS.md) gives counts and links. [DECISIONS.md](DECISIONS.md) carries H/U decisions; [NEXT_RUN.md](NEXT_RUN.md) gives exact resume commands.
- [PROTOCOL.md](PROTOCOL.md), models, seeds, hypotheses and tasks define the frozen experiment; add numbered amendments with hashes. [AGENT-FLOW.md](AGENT-FLOW.md) and its JSON describe dependencies and ownership.
- Keep historical raw data and independent audit in MG4; deterministic replay artifacts and new probe/task states in MG5. Pin each checkpoint using SHA-256 manifests. Do not replace original manifests at their historical revisions.
- Final readout must include phase maps, scaling/front curves, uncertainty, complete attempt ledger, missing cells, independent review and reproducibility instructions. Literature and physical-scale conclusions remain conditional on actual evidence.

Independent stored audit at the drained checkpoint passed for 238 added historical graph checks, 144 spectra (143 prefix), 94 mode records and 188 projector ranks; 1,422 pending. See [historical continuation](../mg-rel-04/HISTORICAL-CONTINUATION.md). Reproduction: `cd docs/material-time/mg-rel-04 && OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python depth_historical_audit.py`.
