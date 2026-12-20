# Exact resume instructions at the current checkpoint

Repository checkout: `/home/ppotepa/git/labs/physics/STO-MGREL05-worktree`, branch `research/mg-rel-05-universality-2026-12-19`. Historical independent clone: `/home/ppotepa/git/labs/physics/STO-MGREL05-history`, detached at a274bdaf5e70f516a1e4d4f3ef10cc8326d8fc54. Original user checkout is left untouched.

Historical MG4 remaining tasks, after validating original source and full-scope numerical transfer:

```bash
cd /home/ppotepa/git/labs/physics/STO-MGREL05-worktree/docs/material-time/mg-rel-04
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
sha256sum -c SOURCE-MANIFEST.sha256
python depth_historical.py plan --scope full
python depth_historical.py run --scope full --workers 3 --budget 540
```

Repeat the admission command until all 1,984 original tasks have recorded outcomes. It skips archived observations and uses the separately verified full-scope transfer record. Retain the original focused validation artifact. Record 30-minute checkpoints. If independent audit still runs, allocate only two historical workers until the lane is available. The runtime budget is an admission window and active jobs drain normally.

New MG5 pilot startup, currently **not released**:

```bash
cd /home/ppotepa/git/labs/physics/STO-MGREL05-worktree/docs/material-time/mg-rel-05
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
python -m pytest -q test_mechanisms.py test_diagnostics.py
python campaign.py plan
python campaign.py validate
python campaign.py status
```

Required before running: finish probe implementation and scheduler/recovery verification, add complete source manifest and commit the pilot release (including `PILOT-RELEASE.json`). The runner currently guards release explicitly. Then admit E1 growth first at one worker as memory/runtime benchmark, raise to three within measured capacity and continue all independent ready tasks. The exact initial command after release is `python campaign.py run --experiment E1 --kind growth --workers 1 --budget 540`; `python campaign.py resume --workers 3 --budget 540` resumes all ready tasks after probes and other planned jobs are implemented. The 10,640 task pilot ledger is an admissible first-stage subset, not the complete multistage campaign. E3 deterministic replay and alternative schedules/roots require explicit ledger integration. Confirmatory and blind seed families remain unopened until power analysis and independent protocol freezes. See [status map](STATUS.md).

The [staged execution plan](EXECUTION-PLAN.md) defines priority order, agent roles, resource reserve, checkpoints and the measured-cost budget. The immediate first wave is historical continuation alongside implementation/recovery and benchmark validation for the new pilot. All later scientific releases remain conditional on the frozen protocol and independent power/holdout requirements.

For Luna High dispatch, use [AGENT-FLOW.md](AGENT-FLOW.md) and [AGENT-BRIEFS.md](AGENT-BRIEFS.md) with the machine-readable [AGENT-FLOW.json](AGENT-FLOW.json). Run `python validate_agent_flow.py` first. The five logical assignments are rotated within three child-agent slots. The coordinator retains one MG5 scheduler and owns release, resource accounting and integration. No agent can independently bypass release gates.

## Latest checkpoint (2026-12-20)

Historical coverage is 562/1,984 with 1,422 pending. Repeat the historical command above. E3 archive queue is complete (204/204); audit using `python replay.py --queue-status`. New pilot remains unopened. Follow the ordered prerelease fixes in [ITERATION-REVIEW.md](ITERATION-REVIEW.md), including real runner/probe integration and independent power/analysis controls before release.

For the revised concurrent allocation, dispatch three Luna High agents using [THREE-AGENT-COORDINATION.md](THREE-AGENT-COORDINATION.md) and their separate graphs. Use the existing historical resume command and the frozen pilot release gates. The three-agent allocation supersedes the five-role dispatch instructions while retaining the original scientific plan and tasks.

Three-agent historical checkpoint: 601/1,984 computed, 1,383 pending. Resume 3 capped workers as above. The E5 addendum draft union is 17,680 tasks; do not activate the new ledger until coordinator release. Archive mechanism summary is complete and can be regenerated read-only with `python archive_analysis.py`.

Latest historical drain: 634/1,984, 1,350 pending; repeat the capped historical admission. Pilot runner now accepts a hash-pinned `--release-manifest` containing the original and E5 addendum ledgers; no production release is created until the coordinator records the readiness decision.

## C-02 pilot release commands

The coordinator has frozen [PILOT-RELEASE.json](PILOT-RELEASE.json) with the union of original and addendum ledgers. In this directory:

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
python campaign.py validate --release-manifest PILOT-RELEASE.json
python campaign.py run --release-manifest PILOT-RELEASE.json --experiment E1 --kind growth --workers 1 --budget 540
python campaign.py status --release-manifest PILOT-RELEASE.json
```

Subsequent admissions: `python campaign.py resume --release-manifest PILOT-RELEASE.json --experiment E1 --workers 3 --budget 540` once measured capacity allows, then `python campaign.py resume --release-manifest PILOT-RELEASE.json --workers 3 --budget 540` for remaining ready tasks. The exclusive queue lock prevents concurrent MG5 schedulers. Independent MG4 queue remains capped; adjust workers to keep system reserve. Run `python campaign.py audit --release-manifest PILOT-RELEASE.json` on drained checkpoints. Do not open confirmation or blind from this manifest.

First pilot admission drained 4/17,680, no failures; audited. Resume E1 growth with `python campaign.py resume --release-manifest PILOT-RELEASE.json --experiment E1 --kind growth --workers 3 --budget 540` within the stated cap and reserve, then E1 depth and all ready tasks. The first 4 states and associated raw data are retained.

Second new-pilot window drained at 47/17,680 (47 verified growth tasks, 17,633 pending); repeat capped E1 growth until 80/80, then E1 depth with the frozen manifest. All 47 files/states preserved by the checkpoint manifest.

E1 growth phase is complete (80/80); start the 752 depth tasks using the reviewed cached scheduler, after validating release: `python campaign_cached.py run --release-manifest PILOT-RELEASE.json --experiment E1 --kind depth --workers 3 --budget 540`. Repeated admissions skip verified states. [Operational addendum](OPERATIONAL-ADDENDUM-02.md) explains the unchanged worker/release and full audit. For all remaining E2–E7 jobs later use `--experiment all --kind all` with the same capped command. Historical current 702/1,984; separate history admissions continue.

First native E1 depth window drained: 12/752 depth, 92/17,680 total. Run the same cached E1 depth command; independently audit stored depth records with `python audit_e1_depth.py` after drain. Exact-prefix acceleration and larger-worker admission remain proposals pending review; do not silently change numerical method.

Current drained baseline 772/1,984 historical and 110/17,680 pilot (80 growth +30/752 E1 depth). Next admission trial uses **two** historical and **two** MG5 depth workers (existing caps/540s); see [operational addendum 03](OPERATIONAL-ADDENDUM-03.md). Prefix g7 was exact but slower; native worker remains selected.

Latest drained trial checkpoint: historical 791/1,984; E1 depth 41/752, new pilot 121/17,680 overall. Keep two capped workers in each queue and use `--budget 900` for next admissions. Actual task mix/timing remains part of resource review. No prefix activation.

Current drained baseline 821/1,984 historical, 141/17,680 pilot (80 growth, 61/752 depth). Use two historical capped workers/900s. For new aggregate queue use `python campaign_cached.py run --release-manifest PILOT-RELEASE.json --mode mixed --workers 3 --budget 900` with BLAS1 and 3 GiB VM cap, two E1 depth lanes and one E2/E3→E4 growth lane as headroom permits. See [operational addendum 04](OPERATIONAL-ADDENDUM-04.md). Keep full audits at drain.

First mixed checkpoint 229/17,680, 148 growth, 81/752 E1 depth. Repeat `python campaign_cached.py run --release-manifest PILOT-RELEASE.json --mode mixed --workers 3 --budget 900` under capped threads/VM. Independent historical two-worker queue continues. Use full state and depth audits at drain; retain E2/E3 growth labels and planned gmax denominators.

Second mixed checkpoint 310/17,680, 206 growth and 104/752 depth; historical 881/1,984. Repeat `python campaign_cached.py run --release-manifest PILOT-RELEASE.json --mode mixed --workers 3 --budget 900` with the same caps and historical two-worker 900s admission. E5 analysis-only improved estimator calibration proceeds independently; original frozen runtime remains in use.

Third mixed checkpoint 386/17,680, 261 growth and 125/752 depth; historical 911/1,984. Repeat `python campaign_cached.py run --release-manifest PILOT-RELEASE.json --mode mixed --workers 3 --budget 900` with same caps and historical two-worker 900s admission. Analysis-only synthetic improvements are proposed, not enabled in frozen runtime.

Fourth mixed checkpoint: 466/17,680, 321 growth and 145/752 depth; historical 941/1,984. Run a measured trial `python campaign_cached.py run --release-manifest PILOT-RELEASE.json --mode mixed --workers 4 --budget 900` under the same caps and historical two-worker 900s admission. See [operational addendum 05](OPERATIONAL-ADDENDUM-05.md); revert to `--workers 3` if aggregate progress or resource reserve degrades.

Four-worker trial checkpoint 585/17,680, 420 growth and 165/752 depth; historical 971/1,984. Continue `python campaign_cached.py run --release-manifest PILOT-RELEASE.json --mode mixed --workers 4 --budget 900` with existing 3 GiB VM cap/BLAS1, separately capped two historical workers. Revert to three if reserve/throughput degrades. Scratch g7 probe benchmark is independent; no real trace method amendment released.

Second four-worker checkpoint 706/17,680, 521 growth and 185/752 depth; historical 994/1,984. Continue `python campaign_cached.py run --release-manifest PILOT-RELEASE.json --mode mixed --workers 4 --budget 900` with established caps and historical 2/900s. Full scratch g7 benchmark measured 717.438 s under cap; independent exact-equivalence optimization work is synthetic only. No trace amendment released.

## Final paused handoff — 2026-12-20

Both queues drained normally; no admission is currently active. Historical 1,021/1,984 (963 pending); pilot 839/17,680 (16,841 pending), E1 depth 209/752 (543 pending), E2/E3 growth 614/656 (42 pending). Resume from this worktree using two separate shells with existing caps:

```bash
cd docs/material-time/mg-rel-04
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
python depth_historical.py run --scope full --workers 2 --budget 900
```

```bash
cd docs/material-time/mg-rel-05
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
python campaign_cached.py run --release-manifest PILOT-RELEASE.json --mode mixed --workers 4 --budget 900
```

Repeat admissions to completion, with full audits at each drain. The remaining E2/E3 growth tasks precede E4 grid growth in mixed mode. Retain the frozen release; do not activate the proposed trace or cache optimization without separate reviewed parity/calibration. [Analytical review](ITERATION-ANALYSIS-20261220.md).

## Handoff after PR 87

Use the [remaining work graph](REMAINING-FLOW-839.md) for the current queue split. The preceding mixed command covers E1 depth and E2/E3/E4 growth only. Switch to separate standard E5 growth and probe windows as shown in the graph document after mixed work drains. Both queues remain paused at this checkpoint.

## 2026-12-20 — active supervised continuation from 839

The historical and pilot queues have resumed. Check [user units and drain
instructions](WINDOWS-839.md) before running any manual commands. The first
pilot scheduler exited with code 143 before the planned drain. The supervisor
audited 893 computed rows and resumed pending IDs. Do not interpret an
outer COMPUTED flag as proof of a valid E6 gap. Confirmation and blind
remain unreleased.

The publication subset at 896 includes the three remaining E3 tasks.
Do not rerun them. E2/E3 growth is complete. Continue E1 depth and E4
through the existing supervisor. [Readout replay](e2-e3-readout/COMPLETE-PILOT-656-REVIEW.md)
needs no new admissions.

At the 1,069 publication, the independent queues both restarted
automatically. Inspect existing units before manual admission. The disjoint
pilot remainder at that snapshot was 8,227 mixed, 704 E5-only growth and
7,680 shared probes. Historical depth had 933 pending. See [supervisor
commands](WINDOWS-839.md) and [checkpoint hashes](MIXED-1069.sha256).

At 2,551 recorded pilot states the remaining split is 6,745 mixed,
704 E5-only growth and 7,680 shared probes. MG4 has 813 remaining.
Inspect both [existing supervisors](WINDOWS-839.md) before resuming.

For the published 1,201 historical tasks the remainder was 783.
Supervisors continue independently. Reproduce the separate exploratory
trials with [the replay script](replay_recovery.sh) on a disposable copy.
The [next test](RECOVERY-REPORT.md) separates local rewiring from shortcuts.

## 20 December 2026 · Audited snapshot at 4,513 pilot tasks

[Shortcut report and replay](SHORTCUTS-REPORT.md) covers REC04–05 and the Engine 09 sandbox. MG4 has 603 outstanding and MG5 has 13,167 outstanding at this cutoff. Check `systemctl --user status mgrel839-{history,pilot}.service --no-pager` before using the [drained restart commands](WINDOWS-839.md). Both supervisors were active at capture. Avoid duplicate writers. Finish E1 and evaluate power before confirmation. Next check common-slot feasibility across 2–4, 5–9 and ≥10 hops without reading gaps. Reserve new histories for a preregistered g6 challenge.

## 20 December 2026 · After the secondary transport analysis

Run `bash deduction/reproduce.sh` here for the [new analysis](deduction/README.md). It uses the published paths only. Keep the existing queues under their supervisors. Before any new distance experiment, check common-slot feasibility and support for comparable weighted cut sums across length bands without looking at gaps. Freeze a rank-independent coupling control alongside ordered-neighbor sampling. Keep the [conditional g6/g7 means](deduction/transport/RESULTS.md) separate from prospective active-gap forecasts. No new histories were released by this analysis.

## 20 December 2026 · NEXT-96 intake

From MG5 run `(cd flow-next && sha256sum --quiet -c SHA256SUMS && python dispatch.py && python -m pytest -q test_dispatch.py)`. Read [Q0](flow-next/Q.md#q0) and check `systemctl --user status mgrel839-{history,pilot}.service --no-pager` before assigning [A1](flow-next/A.md#a1), [B1](flow-next/B.md#b1) and [C1](flow-next/C.md#c1). The example status is synthetic. Preserve active queue writers. Q alone may admit further work after actual receipts and applicable releases.

## 20 December 2026 · after the coordinated one-hour run

[Final review and decisions](runs/NEXT-96/hour1/FINAL.md) with [verified queue status](runs/NEXT-96/hour1/QUEUE.md). Validate the completed evidence with `(cd runs/NEXT-96/hour1 && sha256sum --quiet -c FINAL.sha256)`. Reproduce the independent validated distance test via [A4r2 operations](runs/NEXT-96/hour1/A/A4r2/OPERATIONS.md), the canonical signed g9 contrasts via [B instructions](runs/NEXT-96/hour1/B/canonical/README.md), and the [independent return audit](runs/NEXT-96/hour1/C/replication-clock-audit/README.md).

Keep original production supervisors active; check `systemctl --user status mgrel839-{history,pilot}.service --no-pager` and follow [the existing drain/resume instructions](WINDOWS-839.md). The next independent geometry study should freeze a prediction using several low-conductance regions and their alternative paths rather than optimizing one cut. The g9 sampler gives a separate low-cost option for studying conditional memory beyond g9 after a new precision plan. Existing g10–g12 means are deterministic predictions only. Further grammar transfer, growing-graph propagation and quantum trials remain in the original staged plan.
