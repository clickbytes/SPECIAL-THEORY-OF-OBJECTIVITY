# MG-REL remaining work after PR 87

[Single-page graph (PDF)](MG-REL-flow-839.pdf) · [Evidence hashes](FLOW-839.sha256)

Planning snapshot, 2026-12-20, main 70adfaf4295b9f2dd0ad9f28769ecd3e4f66ec80.
Both queues are paused. This is a dispatch map for [three agents](THREE-AGENT-COORDINATION.md)
and one coordinator. It does not open a release. [Protocol](PROTOCOL.md) and
[release manifest](PILOT-RELEASE.json) govern execution.

## What is actually left

| Owner | Disjoint queue slice | Complete | Remaining | Total |
|---|---|---:|---:|---:|
| A | MG4 historical depth | 1,021 | 963 | 1,984 |
| A | MG5 E1-only growth | 16 | 0 | 16 |
| A | MG5 E1 depth | 209 | 543 | 752 |
| A | MG5 E2/E3 growth including shared rows | 614 | 42 | 656 |
| B | MG5 E4-only growth | 0 | 7,872 | 7,872 |
| B | MG5 E5-only growth | 0 | 704 | 704 |
| B | MG5 shared E5/E6/E7 probes | 0 | 7,680 | 7,680 |
| C | MG5 subtotal | 839 | 16,841 | 17,680 |

**17,804 pending IDs across two queues.** Work varies widely by ID.
This excludes audits, proposed methods, confirmation, blind validation and
follow-up experiments. No reliable completion date follows from ID counts.
[MG5 status](campaign-status.json), [MG5 audit](campaign-audit.json),
[MG4 audit](../mg-rel-04/depth-historical-audit.json), [handoff](ITERATION-ANALYSIS-20261220.md).
E2 has 28 remaining and E3 has 14. Four of those 28 also count toward
E4's 7,876 pending. E1's 64 shared growth rows are already counted in E2.
E5's 8,384 pending include all 7,680 probes, each also tagged E6 and E7.

## Dispatch graph

Arrows describe handoffs or scheduling order. C owns the sole MG5 writer.
A and B prepare inputs and review outputs. D audits independently. A0 and
the method reviews can progress while admissions are paused. The dashed
path is optional and cannot replace a frozen measurement without review.

```mermaid
flowchart TD
  C0["C0 Verify hashes, ledgers, disk and limits"]
  C1["C1 Resume authorized windows only"]
  C0 --> C1
  subgraph A["A · History and mechanisms"]
    A0["A0 Refresh E2/E3 readout from 706 to 839"]
    A1["A1 MG4 depth · 963"]
    A2["A2 E1 depth · 543"]
    A3["A3 E2/E3 growth · 28 + 14"]
    A4["A4 G1, root memory, order and topology"]
    A2 --> A4
    A3 --> A4
    A0 --> A4
  end
  subgraph B["B · Geometry, scale and propagation"]
    B0["B0 Scratch parity and memory tests"]
    B1["B1 E4-only grid · 7872"]
    B2["B2 E5-only growth · 704"]
    B3["B3 Shared E5–E7 probes · 7680"]
    B4["B4 Phase map and frozen refinement list"]
    B5["B5 Geometry, scale and front diagnostics"]
    B1 --> B4
    B2 --> B3
    B3 --> B5
  end
  subgraph D["D · Independent verification"]
    D0["D0 Recovery, calibration and literature"]
    D1["D1 Audit MG4 and reconcile U0"]
    D2["D2 Review trace and solver separately"]
    D3["D3 Audit pilot outcomes and missingness"]
    D4["D4 Power and sample sizes by family"]
    D0 --> D2
    D0 --> D3
    D3 --> D4
  end
  C0 --> A0
  C0 --> B0
  C0 --> D0
  C1 --> A1
  C1 --> A2
  C1 --> A3
  A1 --> D1
  A3 --> B1
  A2 --> C2["C2 Drain mixed mode and audit"]
  B1 --> C2
  C2 --> B2
  B0 --> D2
  D2 -.-> CX["C Review amendment or keep frozen baseline"]
  CX -.-> B3
  A4 --> D3
  B4 --> D3
  B5 --> D3
  D4 --> C3["C3 Freeze eligible confirmation families"]
  C3 --> A5["A5 Fresh E1–E3 histories"]
  C3 --> B6["B6 Fresh E4–E7 tests"]
  A5 --> D5["D5 Audit confirmation and counterexamples"]
  B6 --> D5
  D5 --> C4["C4 Seal predictions, code and holdouts"]
  C4 --> V["A + B execute blind tasks under C"]
  V --> D6["D6 Independent blind verdicts and replication"]
  D6 --> C5["C5 H1–H7 and U0–U4 report"]
  D1 --> C5
  C5 --> C6["C6 Clean replay, evidence, PR and merge"]
```

## Handoffs and stop conditions

1. **C0–C2**. Reconcile IDs, hash inputs, retain seeds and dependency order.
   Use [the last restart blocks](NEXT_RUN.md) for two MG4 workers alongside
   four MG5 workers only with measured headroom. Cap MG4 at three workers,
   3 GiB virtual memory each and one BLAS thread. Reserve two mixed lanes for
   E1 depth. Serve E2/E3 before E4 on growth lanes. Record progress every
   30 minutes and at each stage. Drain, run both audits and check failed,
   missing and corrupt files before repeating. Quarantine corrupt copies,
   document the cause, recover by stable ID and retest. Continue independent
   branches on failure. Never interpret a drained window as completion.
2. **A0–A5**. Preserve historical RNG and both roots, balanced and identity,
   g6/g7 spectra and projector ranks. Reconcile 324 original plus 1,660 extension
   tasks and revisit unresolved discrepancies. Refresh [partial E1](e1-growth-readout/E1-PARTIAL-CHECKPOINT-839.md)
   from two complete histories to eight. Retain all eight arms, failed pairs,
   original six-history diagnostics and missing-as-failure denominators.
   Report G1, active and cumulative composition, F64, PR and plateaus under
   base and 10% rewiring. Test asymmetric and absorbing controls, copying
   drift, interface scarcity versus cancellation, paired kernels, age shuffle
   and fixed versus evolving topology. Identify analyses outside released IDs.
3. **B0 and D2**. Recheck [the fast probe](OPERATIONAL-ADDENDUM-07.md)
   across roots, perturbations, grammars and repeated timings. Compare all
   non-gap fields, independent small spectra, convergence, residuals, peak
   RSS, disk, concurrency and recovery. Reject divergence and retain baseline.
   Separately resolve the [trace worker review](E5-TRACE-WORKER-FOLLOWUP-INDEPENDENT-REVIEW.md)
   including metadata, calibration, uncertainty and release provenance.
   Neither method is active. C must version a change and preserve paired
   baseline evidence. Use fresh seeds for outcome-informed changes.
4. **B1–B6**. Keep zero-variance cells. Estimate root memory, Binder curves,
   correlations and finite-size shifts. Compare crossover, memory, analytic
   decay and critical fits on omitted sizes. Freeze refinement and far controls.
   Calibrate dH, ds and dw independently, test their residual and whole curves
   against alternative scaling laws. Compare motifs, schedules and initial
   graphs. Predict g8 before access and benchmark g9 before admission.
   Compare fixed, growing and absent scales under both coarse grainings.
   Test a second observable before assigning meaning to any scale.
   Compare walk, diffusion and waves across sources, thresholds, quantiles,
   tails, step sizes, conservation and alternate distances. Separate snapshots
   from event-by-event dynamics, still cost-blocked. Larger sizes, new controls
   and event dynamics need explicit cost and ledger coverage.
5. **D0–D6**. Recheck [literature and novelty](UNIVERSALITY-LITERATURE-REVIEW.md),
   recovery after interruption and corruption, independent estimators and
   nested statuses including E6 relaxation. A completed file can contain a
   failed metric. Use [power planning](E1-PRIMARY-POWER-PLAN.md) and
   [holdout draft](CONFIRM-HOLDOUT-PLAN-DRAFT.md). Target 90% power at
   familywise 5%, at least 32 new confirmation and 32 independent blind
   histories per main comparison. Freeze sizes before access. Report exact
   binomial bounds, at least 10,000 paired whole-history resamples, Holm
   results and simultaneous intervals. Flag inadequate power or resolution.
6. **C3–C6**. Release eligible families separately. Keep blocked families
   explicit. Seal numeric predictions, failure criteria, code and unseen
   histories, grammar, size and parameters before opening holdouts.
   Repeat counterexamples with a second estimator and new histories. Preserve
   original class verdicts. For U1 require G1 lower bounds above 2/3,
   minority at least 0.05, composition intervals within ±0.10 and mean F64
   benefit at least 0.10 with positive lower bound per root. Judge U2 separately
   with 5% exponent and 10% curve margins, U3 propagation and U4 criticality.
   Assess H3 and H6 separately. No physical units without external calibration.

## Scheduler handoff after mixed mode

After the mixed drain, check pending IDs by kind. Use separate standard
windows from this directory, one writer at a time, starting with one worker
for cost checks. Repeat each window and audit until its eligible IDs are
exhausted or a specific blocker is recorded. Respect per-row dependencies.
The following are future commands, not part of graph validation.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
python campaign_cached.py run --release-manifest PILOT-RELEASE.json --mode standard --experiment E5 --kind growth --workers 1 --budget 900
python campaign.py audit --release-manifest PILOT-RELEASE.json
# After growth reconciliation and resource review
python campaign_cached.py run --release-manifest PILOT-RELEASE.json --mode standard --experiment E5 --kind probe --workers 1 --budget 900
python campaign.py audit --release-manifest PILOT-RELEASE.json
```

## Final evidence package

At each checkpoint append [FINDINGS](../../../FINDINGS.md), update the
[project summary](../../material-time.md), [status](STATUS.md), restart
instructions, failure list and SHA256 evidence. Publish trial IDs, all
attempts, seeds, costs, missingness and independent audit, phase maps with
uncertainty, scaling and residual plots, front curves, compatibility matrix
and one-command replay. Lead with the universality verdict, include H1–H7
and U0–U4 tables with intervals and links, strongest counterexample,
simplest mechanism, MIDDLEGROUND and SEED implications and next decisive
experiment. Validate links, hashes, tests and clean replay before merging.
