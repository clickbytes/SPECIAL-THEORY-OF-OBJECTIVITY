# MG-REL-05 analytical iteration checkpoint — 2026-12-20

The current evidence supports finite-range root forgetting and matched ordering in the local growth model, while universality across microscopic grammars remains unresolved.

## Findings and scope

| Question | Measured evidence | Interpretation |
| --- | --- | --- |
| Historical reproducibility | 40/40 complete h121 diagnostic scientific payloads, 112 cheap artifacts and eight random snapshots agree with the historical archive. | U0 supported in the tested range. |
| Root memory (H1) | Eight new pilot histories; g7 active candidate root0−root1 gap −0.03244, simultaneous 95% CI [−0.07573, 0.01086]; cumulative −0.03485 [−0.08139, 0.01169]. | The two finite-range pilot intervals fit in the ±0.10 margin. Independent confirmation and complete G1 remain necessary. |
| Matched ordering (H2) | Disturbed F64 shuffle−candidate 0.12497 [0.12082, 0.12912] for T root and 0.13230 [0.12418, 0.14043] for D root; eight paired histories and 10,000 whole-history bootstrap draws. | Both pilot contrasts exceed the 0.10 target with positive simultaneous lower bounds. The measured structural effect reproduces the magnitude of the historical exploratory result. |
| Local memory mechanism (E2) | Exact identity-kernel expectation has fixed point a/(a+b) and root-gap decay exponent (6/5)(1−q)(a+b). At q=.50, a=b=.25, predicted g7 root gap 0.03233465, close to observed candidate pilot magnitude 0.03244. At q=.75, a=b=.10, predicted gap 0.50882460. | Local innovation gives a simple quantitative explanation for much of composition convergence. Other kernels and geometry still require independent measurement. |
| Topology (H3/E3) | At the latest published partial checkpoint 706, 6/8 whole histories complete the primary family. K+−K− active-share means range [−.003472,.003472]; simultaneous interval envelope [−.009138,.009138]. 175 available frozen sign/rate checks pass, 65 unverified; 525/720 generation rows computed. All Holm-adjusted primary p-values 1.0. | The observed topology-dependent composition difference is small in this pilot subset. Missing histories and low independent-block count prevent confirmation or an equivalence verdict. |
| Historical control | At q=.75, epsilon=.10 native G1 successes 6/6 in both roots for candidate, balanced and identity; shuffle 5/6 T and 6/6 D. | G1 can be satisfied by identity without neighbor copying in this specific historical condition, separating the geometry gate from composition convergence. |

Evidence: [historical reproduction](audit00/README.md), [fresh E1 growth](E1-GROWTH-READOUT.md), [independent E1 review](E1-GROWTH-READOUT-INDEPENDENT-VERIFY.md), [exact identity recurrence](E2-IDENTITY-ROOT-MEMORY.md), [E2/E3 partial 706](e2-e3-readout/PARTIAL-CHECKPOINT-706-REVIEW.md), [historical control](../mg-rel-04/HISTORICAL-CONTINUATION.md).

The 204-history archived replay provides additional mechanism evidence. In 40 parameter/root/generation strata, candidate exhibits lower gross normalized interface mass than matched shuffle in all 40, but higher relative imbalance in 39/40. Both interface scarcity and cancellation are relevant; their causal contributions remain unresolved. [Archived contrast](ARCHIVE-COMPENSATION-EXPLORATORY.md).

## Scientific decision table

| Hypothesis / level | Status | Missing evidence |
| --- | --- | --- |
| H1 root forgetting | INCONCLUSIVE (positive exploratory evidence; confirmation NOT_RUN) | Complete pilot G1, power sizing, new confirmation. |
| H2 order at matched composition | INCONCLUSIVE (positive exploratory evidence; confirmation NOT_RUN) | Complete paired deep diagnostics, independent confirmation. |
| H3 topology | INCONCLUSIVE | Complete eight pilot blocks, prospectively powered topology/age controls. |
| H4 geometry universality | NOT_RUN (scientific transfer) | E5 real observations, independent exponent estimates, fixed scaling transfer, blind grammar. |
| H5 criticality | NOT_RUN (full map and inference) | E4 full grid, peaks/crossings, held-out size and competing models. |
| H6 characteristic scale | NOT_RUN (scientific scale inference) | Real scale probes, candidate models and held-out second observable. |
| H7 propagation | NOT_RUN (scientific propagation inference) | Static/size transfer; event-level growing dynamics currently blocked by unreleased cost. |
| U0 | SUPPORTED_IN_TESTED_RANGE | Historical audit reproduced. |
| U1 | INCONCLUSIVE (confirmation NOT_RUN) | New H1/H2/G1 confirmation. |
| U2–U4 | NOT_RUN | Comparative grammar transfer, propagation and criticality confirmation. |

## Methodological discoveries and limits

The 32×32 random-walk return estimator does not reliably resolve the predeclared 5% spectral-dimension or 10% curve margin on synthetic controls. Sparse Hutchinson trace estimates perform substantially better on the regular calibration graphs and improve on the small irregular tree with 128 probes. The proposed auxiliary method is still unreleased: the exact current narrow metadata scope is 160 native TD/B base rows at g3–g7, not the earlier proposed 192 through g8; production native release/state/metadata verification, numerical calibration and operational enforcement are not yet complete. Preserve prior outputs and tolerances. [Calibration](E5-STOCHASTIC-RESOLUTION.md), [trace extension](E5-IRREGULAR-TRACE-EXTENSION.md), [independent formula audit](E5-TRACE-ESTIMATOR-INDEPENDENT-REVIEW.md), [metadata projection](E5-TRACE-FAMILY50-METADATA-PROJECTION.md), [follow-up review](E5-TRACE-WORKER-FOLLOWUP-INDEPENDENT-REVIEW.md).

The independent 10,000-draw transformed scaling synthetic benchmark took 356.69 s after optimization; same-seed 200-draw parity within 2e−14. Exact-power fixtures and the 10k run's earlier source revision limit interpretation. A finite-size noisy fixture gives an exact 10% curve shift interval of [9.99%, 10.81%], while 5% exponent difference intervals overlap the tolerance band at 4% point noise. This identifies method resolution as a real constraint. [FSS optimization review](E5-TRANSFORMED-FSS-OPTIMIZATION-REVIEW.md), [margin calibration](E5-FSS-MARGIN-CALIBRATION-REVIEW.md).

E4 synthetic checks now cover flat surfaces and peak/crossing ambiguity. E6 synthetic adapter separates training-only model selection and holdout prediction, retains missing/censored values, groups roots and histories. E7 synthetic controls establish small-graph conservation and ordered growth/transfer diagnostics, with model-dependent topology work. These are preparation for E4–E7, not measurements of universal geometry or physical constants. [E4](E4-PHASE-DIAGNOSTICS-ADDENDUM.md), [E6](E6-GROUPED-SYNTHETIC-ADAPTER-REVIEW.md), [E7](E7-EVENT-GROWTH-SYNTHETIC-REVIEW.md).

## Resource and reproducibility evidence

The g7 scratch probe uses 223,950 vertices and 279,936 edges. It ran the frozen full static/snapshot probe package in 717.438 s and peaked at 663,024 KiB under the 3 GiB VM cap. All 55 scratch outputs (13,929,340 bytes) were preserved and independently hash checked. Event-level growing dynamics remains `BLOCKED_COST_NOT_RELEASED`. The linear-size scenario projects approximately 367 CPU-hours for the complete probe ledger; this is a single measured synthetic workload under concurrent load. [Scratch evidence](scratch-probe-benchmark/manifest.json), [resource envelope](E4-E7-RESOURCE-ENVELOPE.md).

Four-worker mixed admissions produced 119 and 121 completed tasks, respectively, compared with 76–88 in three-worker mixed admissions, retaining 20 native depth tasks each of those two windows. Historical depth remains separately capped at two. Task mixes vary, so these are operational observations rather than causal timings.

A separate g7-size cycle-plus-shortcuts synthetic fixture gave byte-exact source, measurement arrays, q90 and final RNG parity for a graph-local BFS distance cache: 191.817 s reference versus 81.065 s cached (2.37×) under a 3 GiB VM cap. This was a different synthetic graph than the preserved native scratch fixture, and reported process RSS was unvalidated; no runtime change was enabled. [Exact optimization review](SCALING-EXACT-G7-SCRATCH-REVIEW.md).

## Critical path and implications

1. Finish E2/E3 pilot and E1 depth, preserve full paired denominators, and repeat the preregistered readouts. Complete the separate historical remainder concurrently.
2. Recalibrate return estimation and exact-equivalent throughput improvements against preserved synthetic g7 graph artifacts before release. Finish the E4 map while keeping all cells and negative controls.
3. Execute real E5–E7 pilot probes, test grammar and scale alternatives, simulate power from completed pilot data, and freeze independent confirmation/blind releases only after method readiness.
4. Test universality by held-out grammar and size, with independently estimated dH, ds, dw, fixed scaling functions and counterexample review.

For MIDDLEGROUND, a local rule can produce finite-scale order and convergence even from opposing starting tags, suggesting a testable generative mechanism. For SEED, the exact identity recurrence identifies which portion of apparent root forgetting can arise from local update probabilities alone, providing a baseline rather than evidence for a new physical theory. No dimensionful calibration or empirical quantum prediction has been established. The strongest next discriminatory test is transfer of exponents and scaling curves to a topologically distinct predeclared grammar at matched local conditions, after return-estimator calibration and complete E1/E3 controls.

The permanent source of findings is [FINDINGS.md](../../../FINDINGS.md); current decision history [DECISIONS.md](DECISIONS.md), task/restart [NEXT_RUN.md](NEXT_RUN.md), data and manifest status [STATUS.md](STATUS.md). Prior historical results and the frozen family50 release remain reproducible; independent confirmation and blind families have not been opened.

## Final drained checkpoint at handoff

| Queue | Computed | Pending | Scope |
| --- | ---: | ---: | --- |
| Historical MG4 depth | 1,021 | 963 | 1,984 total; 697 extension records independently checked, 556 ranks verified |
| Frozen MG5 pilot | 839 | 16,841 | 17,680 distinct tasks; all computed states audited |
| E1 depth (subset) | 209 | 543 | 752 native depth cells; 125 spectra and 168 ranks verified |
| E2/E3 growth union (subset) | 614 | 42 | 656 distinct tasks; E2 484/512 and E3 130/144 |

Both queues drained and are paused at the author's request. The most recent full independent E2/E3 readout uses checkpoint 706 (six complete primary histories); the extra computed cells in checkpoint 839 are preserved and audited but the mechanism readout is not yet refreshed. Full repository tests: 216 passed, 2 skipped. Expanded MG5 checks: 154 passed with one expected flat-fit covariance warning. [Current status](campaign-status.json), [audit](campaign-audit.json), [native depth audit](e1-depth-audit.json), [historical audit](../mg-rel-04/depth-historical-audit.json), [restart commands](NEXT_RUN.md).

The final [state-gated E1 partial readout](e1-growth-readout/E1-PARTIAL-CHECKPOINT-839.md) has both h201/h202 complete; all eight branch/root G1 arms have two PASS and six PENDING, missing-as-failure marginal exact lower confidence bound 0.0463893. H203 is partial. This remains incomplete pilot evidence and confirmation stays unavailable.
