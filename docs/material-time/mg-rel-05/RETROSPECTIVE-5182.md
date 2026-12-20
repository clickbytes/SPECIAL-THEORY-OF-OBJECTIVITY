# MG-REL retrospective · 20 December 2026

Universal geometry remains unresolved. The strongest result is a reproducible increase in the normalized spectral gap when long links replace short ones in a finite TD graph.

This review of [PR 93](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/pull/93) and [PR 94](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/pull/94) adds operational evidence through 17:49:16 UTC. No new histories enter inference. The [registered campaign](PROTOCOL.md) and [exploratory interventions](SHORTCUTS-REPORT.md) have separate samples and decision rules.

## What held up

| Evidence | Result | Interpretation and limit |
|---|---|---|
| [Historical audit](audit00/README.md) and [MG4 focus](../mg-rel-04/DEPTH-FOCUS.md) | 2,040 initial observations, 324 focused tasks. Candidate and shuffled controls at q=.50 and ε=.25 passed G1 in 6/6 histories for both roots. | History 121 reproduced all 40 depth payloads across both roots and arms. Selection among four variants on those six histories makes it exploratory. G1 alone does not distinguish the two arms. |
| [E1 growth pilot](E1-GROWTH-READOUT.md) | Eight new histories at g7 after 10% disturbance. Shuffling raised F64 by 12.50 and 13.23 percentage points by root. Simultaneous 95% intervals in this growth analysis are [12.08, 12.91] and [12.42, 14.04] points. | F64 measures the share of vertices in small regions behind bridges at cutoff 64. Local ordering appears relevant. The [partial depth review](SHORTCUTS-REPORT.md) reuses these histories with its own intervals. Do not count them twice. |
| [REC03](RECOVERY-REPORT.md) | 32 histories. Rewiring increased the g5 gap 3.40-fold relative to untreated growth. Passive replay yielded 3.37-fold. Tag permutation raised F64 by 1.22 points without a resolved gap change. | Different graph features respond differently. Inherited links can account for much of the gap change. |
| [REC04 and REC05](SHORTCUTS-REPORT.md) | Separate sets of 32 histories each. Long/short geometric mean gap ratios at g5 were 3.835 [3.298, 4.429] and 3.048 [2.624, 3.608] with 99% bootstrap intervals. REC05 matched the same 20 deleted slots. | All 32 root-averaged contrasts were positive in each study. Independent code verified the results on the same samples. Different deletions are unnecessary for the effect. Cycles and bottlenecks still change. |

A larger gap means faster decay of the slowest mode in normalized diffusion. It gives no direct measurement of wave speed, quantum behavior or physical time. MIDDLEGROUND can use the matched comparison as a finite graph benchmark. SEED has no new dimensional calibration to adopt.

## What failed, what was corrected and what remains open

* **Recovery criterion missed.** [REC01](RECOVERY-REPORT.md) found a g5 active-minus-passive topology error of 0.00013 [−0.00931, 0.01243] in eight histories. Active repair was not demonstrated. This does not exclude other repair mechanisms.
* **A misleading comparison.** [REC02](recovery_review01/rec02_review.md) changed only the pairing of random draws. Tag mismatch fell by 22.48 percentage points in 32 histories despite unchanged individual growth probabilities. Compare single-graph observables and declare the coupling for trajectory differences.
* **No proof of spontaneous balance.** Small root differences also occur in simpler controls. [MG4 drift constraints](../mg-rel-04/MECHANISM-REVIEW.md) and the E1 growth contrasts leave rule-imposed attraction as an alternative. Complete asymmetric and age-controlled analyses before assigning causality.
* **Two corrections.** [REC03-C1](RECOVERY-REPORT.md) restored 12 missed ties using integer counts. The topology F64 adjusted p changed from .174518 to .17476 without changing the decision. An incorrect data directory initially flagged 443 E1 tasks as corrupt. [Correcting the root](SHORTCUTS-REPORT.md) resolved the flags. Neither event warrants dropping histories.
* **Engineering limits.** [Independent g7 checks](engine08/g7/REVIEW.md) agreed on four gaps within 1.69e−10 relative error. [Engine 09](engine09/README.md) tested interrupted recovery only on two scratch jobs. Production integration still needs task binding, publication fault tests and durable logs. [PR 93 CI](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/actions/runs/50656300074/job/156308884714) could not start because of the account billing lock. Local tests and replay are the available checks.

## Coverage and decision status

| Queue | Checked or computed | Pending | Change since PR 93 |
|---|---:|---:|---:|
| [MG4 at 17:48 UTC](window-evidence/history-1797788875321540388.json) | 1,441 / 1,984 | 543 | +60 |
| [MG5 pilot at 17:49 UTC](window-evidence/pilot-1797788814682466442.json) | 5,182 / 17,680 | 12,498 | +669 |

MG4 includes 324 focused and 1,117 extension tasks. MG5 audit reported zero errors. Disjoint MG5 work left is 261 E1 depth, 3,853 E4 growth, 704 E5 growth and 7,680 shared probes. E2/E3 growth covers 656 tasks. Count shared probes once. Task counts do not measure elapsed time or independent sample size. These [window summaries](WINDOWS-839.md) archive counters and audit digests. The last published raw-data checkpoint remains b3b8cce9 at 1,381 and 4,513. Later raw outputs remain in the active worktree.

| Decision | Status at this review | Missing evidence |
|---|---|---|
| U0 | SUPPORTED_IN_TESTED_RANGE | Historical reconstruction only. The extension remains incomplete. |
| H1, H2 and U1 | INCONCLUSIVE | Complete the remaining 261 of 752 E1 depth tasks, assess G1 and power, then test on fresh histories. |
| H3 | INCONCLUSIVE | Separate age, ancestry, composition and topology. REC05 tests one intervention. |
| H4 and U2 | INCONCLUSIVE | Compare independent exponents and scaling curves on held-out grammars and sizes. |
| H5 and U4 | INCONCLUSIVE | Finish E4 and distinguish a transition from a smooth crossover on omitted sizes. |
| H6 | INCONCLUSIVE | Verify scale candidates independently. No conversion to metres or seconds. |
| H7 and U3 | NOT_RUN | Registered shared propagation probes remain pending. |

## Next decision and verification

Follow the [three-agent graph](SHORTCUTS-FLOW.md). Keep existing queues independent. Test whether identical deletions permit 2–4, 5–9 and ≥10 hop insertions before inspecting gaps. Calibrate g6 costs and power separately. If feasible, freeze the protocol and predict g6 on new histories. If infeasible, retain failed cases. The intermediate arm and blind transfer have not run.

From this directory in a clean checkout run the following checks. The [historical reproduction](audit00/README.md), [E1 reproduction](E1-GROWTH-READOUT.md) and [shortcut replay](SHORTCUTS-REPORT.md) give the full commands for the underlying studies.

```bash
sha256sum --quiet -c RETROSPECTIVE-5182.sha256
(cd window-evidence && sha256sum --quiet -c SHA256SUMS)
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -m pytest -q tests/test_window_handoff.py tests/test_e1_growth_readout.py recovery04 recovery05 review04 review05 engine09
```
