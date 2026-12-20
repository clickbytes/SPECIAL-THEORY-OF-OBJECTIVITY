# MG-REL-05 — three coordinated Luna High agents

2026-12-20. This dispatch revision replaces the five-role allocation for future execution and retains its scientific dependencies and hypotheses. Based on merged checkpoint `7bf3af69e26c2c23098e43eab4f5fa71879f7724` ([iteration review](ITERATION-REVIEW.md)). Three `gpt-6-luna` agents with high reasoning occupy the three child slots alongside the coordinator. No new scientific measurements were produced by this revision.

## Assignment and ownership

| Agent | Exclusive code and evidence scope | Receives | Delivers |
|---|---|---|---|
| 1 — A: growth and historical evidence | MG4 historical queue; MG5 `mechanisms.py`, `runner.py`, `replay.py`, `diagnostics.py`, generator tests and schema addendum draft | Frozen tasks, seeds, resource admission | Graph snapshots with tags/ancestry/event metadata, original and fresh G1, E1–E3 controls and archive mechanism readout |
| 2 — B: geometry and propagation | `scaling.py`, `phase_analysis.py`, dedicated scale/propagation/phase tests and reports | A's versioned snapshot contract and verified task inputs | E4–E7 measurements, finite-size model fits, scaling and propagation curves, withheld predictions |
| 3 — D: integrity and statistics | `campaign.py`, scheduler tests, statistical utilities, independent audits and literature reports | A/B manifests, frozen contrasts and complete outcomes | Recovery and release audit, independent historical audit, power, uncertainty, sealed blind review |
| Coordinator C | Shared ledger generation, numbered protocol addenda, release files, scheduler process, integrated reports and Git publication | All three agent deliverables | Admission decisions, common task IDs, H1–H7/U0–U4 register, checkpoint manifest and merge |

## Common dependencies

```mermaid
flowchart TD
  R["Coordinator: baseline and resource check"] --> A["A: history + graph schema + mechanism readout"]
  R --> D["D: scheduler recovery + statistical calibration"]
  A --> B["B: sparse geometry + phase + propagation"]
  A --> I["D: independent end-to-end audit"]
  B --> I
  D --> I
  I --> P["Coordinator: frozen pilot release"]
  P --> AP["A: E1–E3 pilot"]
  P --> BP["B: E4–E7 pilot"]
  AP --> DP["D: power and pilot review"]
  BP --> DP
  DP --> C["Coordinator: confirmatory freeze"]
  C --> AC["A: confirmation"]
  C --> BC["B: confirmation"]
  AC --> V["D: confirmation audit"]
  BC --> V
  V --> S["Coordinator: seal blind predictions"]
  S --> T["D: blind validation; A/B execute assigned jobs"]
  A --> H["D: full historical audit"]
  H --> F["Coordinator: integrated verdict and publication"]
  T --> F
```

The detailed DAG is [THREE-AGENT-FLOW.json](THREE-AGENT-FLOW.json). Its 36 nodes and 60 edges retain all 29 original nodes and all original prerequisite edges, adding seven concrete prerequisites discovered in the last iteration. The above diagram is an overview; independent historical admissions and archive analysis start immediately while readiness work proceeds. The three individual graphs are [A](FLOW-AGENT-A.md), [B](FLOW-AGENT-B.md), [D](FLOW-AGENT-D.md).

## Dispatch contract

Each agent reads AGENTS.md, the frozen protocol, the iteration review, this contract and its individual flow before editing. Each dispatch names ready node IDs and exclusive file paths. All three send a status update at a drained checkpoint with task IDs, actual denominators, artifact hashes, commands, numerical residuals, failures, memory/time measurements and next ready nodes. D reviews claims independently without changing A/B result files. Shared FINDINGS.md, STATUS.md, DECISIONS.md, NEXT_RUN.md and protocol/task releases have one writer, the coordinator. Agent reports supply append-only findings drafts and their evidence paths. Failed or missing data remain in the original denominators.

A publishes the schema contract before B integrates. It specifies base/10 snapshot path, n/M, ordered edge/tag alignment, graph hash, genealogy, event time and transfer semantics; new metadata are versioned separately from original graph hashes. B independently verifies the snapshot and numerical contracts. D runs a process interruption and corruption control using a synthetic temporary queue, checks the entire real-format pipeline and reviews the proposed addendum. Coordinator commits the accepted release and directs one MG5 scheduler. TD and A share the existing baseline IDs; additional schedules and initial graphs require distinct frozen IDs. Grammar C uses only separately sealed family 52. This revision does not modify the scientific task ledger.

## Admission and handoff

- A resumes the 1,422 pending historical cells using the existing capped MG4 queue. D audits all historical outputs independently and can audit completed batches before the final historical node closes.
- A/B/D prepare their independent prerequisites in parallel; B can develop exact synthetic controls before the final metadata contract is ready. Coordinator handles resource checks and preflight; D owns the scheduler implementation, coordinator owns the running scheduler. Do not start competing MG5 schedulers.
- Historical maximum three workers, each 3 GiB virtual memory, BLAS/OMP/MKL one thread. New numerical execution starts with one benchmark worker; increase within measured CPU/RAM limits and reserve at least 5 GiB system memory. Pause admissions, then drain and checkpoint if limits are approached.
- Pilot remains 0/10,640 at baseline, with the original 8 history blocks and 204 completed archive replays. Gate C-02 requires synthetic integration, numerical calibration, corrected phase/geometry/scheduler/power methods, complete versioned task additions and documented release hashes. Any unresolved measurement stays explicit; independent tasks continue as their gate permits.
- D calculates power from pilot histories only; C-03 freezes at least 32 confirmatory blocks and the statistical families. C-04 seals numerical predictions before independent family 52 (minimum 32) and grammar C. D controls the blind access and audit; A/B execute only fixed assignments through the coordinator without adapting the frozen analysis. C-05 requires final accumulated historical audit and independent review, with remaining concrete blockers explicitly reported.
- At approximately 30-minute checkpoints, capture completed artifacts, audit, append findings and project summary, validate hashes and publish merged checkpoints. Short admission windows are not completion conditions.

## Validation and resume

Run `python build_three_agent_flow.py` in this directory to reproduce the frozen allocation and verify acyclicity, retained scientific prerequisites and denominators. [Validation output](three-agent-flow-validation.json). The script is a snapshot builder for the 562/1,984 baseline; later results go in STATUS and new checkpoint manifests, rather than overwriting this plan's baseline. Actual computation commands are in [NEXT_RUN.md](NEXT_RUN.md). Dispatch all three agents in parallel when execution is requested, using their independent scopes and shared dependency graph.
