# MG-REL-05 — five-agent execution graph

2026-12-20. Operational dispatch plan for five research agent roles, using `gpt-6-luna` with `reasoning_effort=high`. The five roles are logical assignments. The present orchestration session permits four concurrently active agents including the coordinator, so launches are staggered and completed roles release slots. Model availability has been verified. A separate coordinator retains scientific decisions, statistical release, resource accounting, manifests and repository integration. No fresh scientific result is claimed by this plan.

## Assignment

| Role | Model / effort | Ownership | Principal output |
| --- | --- | --- | --- |
| L1 Historical completion | `gpt-6-luna` / `high` | MG4 remaining 1,593 cells; full scientific and stored-diagnostic audit | Complete 1,984-cell historical ledger and old G1 verdicts |
| L2 Growth and mechanisms | `gpt-6-luna` / `high` | E1–E3 local generator, exact replication, asymmetric drift, frozen interventions, age and exact-composition shuffles | Reproducible new branch histories, complete G1 cells and mechanism report |
| L3 Geometry and universality | `gpt-6-luna` / `high` | E4–E5 parameter map, finite-size model comparisons, independently calibrated dH/ds/dw, different grammars/schedules/roots | Phase map, held-out size results and grammar agreement matrix |
| L4 Scale and propagation | `gpt-6-luna` / `high` | E6–E7 independent scale diagnostics, coarse graining, static/dynamic walk/heat/wave probes | Scale estimates, convergence, conservation and front curves |
| L5 Statistics and independent review | `gpt-6-luna` / `high` | Frozen history-block analysis, power, multiple tests, independent counterexample checks, blind validation and literature | Power and confirmatory release proposal, uncertainty, final H/U decisions and review |

All agents use the same STO worktree and coordinate via a single task ledger. Each role owns only specified code/results, never modifies other laboratories or rewrites frozen historical files. One scheduler owns the new MG5 output namespace. L1's old queue is independent. Roles can prepare code, review and small controls without summoning additional large compute processes. The coordinator dispatches at most three active research agents at once in this environment. Five active Luna workers would require a session with sufficient agent slots. Five research agents never imply five simultaneous numerical solvers per agent.

## Graph (stage dependencies)

```mermaid
flowchart TD
  S["Start: U0 historical replication complete"] --> R["Resource audit + frozen baseline"]
  R --> H1["L1: resume 1593 MG4 cells"]
  H1 --> H2["L1: independent audit 1984/1984"]
  R --> A["L2: E1–E3 implementation integration"]
  R --> B["L3: scaling, alternate grammar/schedule, E4 estimator"]
  R --> C["L4: E6/E7 probes, exact small controls"]
  R --> D["L5: stats, power, blind-access and recovery checks"]
  A --> G["Coordinator: pilot release gate"]
  B --> G
  C --> G
  D --> G
  G --> E1["L2: E1 8 pilot blocks, 752 depth cells"]
  G --> E2["L2: E2/E3 asymmetry, replay, kernel/age controls"]
  G --> E4["L3: E4 full 125-point grid"]
  G --> E5["L3: E5 A/B training; g8/g9 benchmarks"]
  E5 --> E6["L4: E6 graph scales and coarse grouping"]
  E5 --> E7["L4: E7 static and growing propagation"]
  E1 --> P["L5: pilot audit, variance, power, predictions"]
  E2 --> P
  E4 --> P
  E5 --> P
  E6 --> P
  E7 --> P
  P --> F["Coordinator: freeze independent confirmatory release"]
  F --> C12["L2: E1–E3 confirm, ≥32 histories"]
  F --> C34["L3: E4/E5 confirm, all frozen contrasts"]
  F --> C56["L4: E6/E7 confirm"]
  C12 --> V["L5: verify, estimate uncertainty, test counterexamples"]
  C34 --> V
  C56 --> V
  V --> Z["Coordinator: seal estimates and blind predictions"]
  Z --> BL["L5: independent blind ≥32, grammar C/held-out size/params"]
  BL --> REV["L5: independent estimator / final review"]
  H2 --> FINAL["Coordinator: H1–H7 and U0–U4, manifest, publish"]
  REV --> FINAL
```

Arrows indicate scientific prerequisites. Independent ready tasks remain executable even while another branch is pending. Within E1, spectra and projectors may follow their own valid graph checkpoints without awaiting all histories. E4 may run alongside E1 after one scheduler has checked shared dependencies, but cells with identical task IDs are computed once. A missing or unresolved full depth cell remains in its denominator. Historical and new counts remain separate.

Before pilot release the scheduler must implement and exercise growth/depth/probe/replay dispatch, checkpoint recovery and resource benchmark; no confirmation or blind data. Before confirmatory release, the whole pilot decision, sample-size power analysis, calibrated estimator, selected-by-rule densification and fixed code/data hashes must be saved. If a valid estimator cannot resolve the predeclared margin, mark the corresponding inference inconclusive. Before blind release, seal predictions, normalizations and analysis hashes and prohibit refitting to C or held-out data. The reviewer can record contradiction/inconclusive without holding independent tasks. Final integration requires completed or explicitly classified scopes and independent audit; no deletion of failed cells.

## Dispatch waves under the actual slot and numerical limits

1. **Start** L1, L2, L3. L1 begins the native historical queue. L2 completes the MG5 release blockers and E3 replay linkage. L3 builds independent geometry/criticality methods. All work in one campaign with task-level logs. When L2 or L3 reaches a stable deliverable, release that slot for L4 to complete probe controls, then L5 to finish the statistical analysis and pilot readiness check. The coordinator may continue independent code/audit work while these agents are active.
2. **Pilot release** only when E1–E7 task interfaces, recovery tests, calibrations, seed manifest, code freeze, resource benchmark and evidence status check are complete. L1 continues its own queue. L2, L3 and L4 own scientific subtrees but submit through one MG5 scheduler. The coordinator rotates L5 in for result-blind statistical code review and checks at each 30-minute checkpoint. Execute all fixed pilot cells, in the order E1/E3, E2/E4, E5–E7 when independent prerequisites permit. This priority is operational and does not change the protocol or exclude outcomes.
3. **Confirmation** L5 estimates power from whole pilot histories. The coordinator commits at least 32 new independent histories, calibrated acceptance criteria and predictions before releasing the family 51 outputs. L2–L4 execute their fixed scope and L5 independently reviews. If a method is unresolved, record its state and do all remaining independent work. This is not a permission to silently reduce the required sample size.
4. **Holdout and review** L5 owns the sequestered family 52 and grammar C analysis after the coordinator seals training/confirmatory predictions. L2–L4 may execute specified blind tasks without reading their results or changing parameters, and independently regenerate counterexamples under the frozen rules. No result or subset may redefine the original class. L1 archives final historical coverage separately.

### Compute admission

- Actual workstation 16 logical cores and about 30 GiB RAM. Keep at least 5 GiB system reserve. Recheck available memory/CPU/disk at each admission wave; do not terminate unrelated host processes.
- L1 retains three workers at most, 3 GiB virtual-memory ceiling each, BLAS/OMP/MKL=1. MG5 starts with a single benchmark worker and raises to at most three initially only after measured RSS, time and disk allow. Never treat five Luna roles as an allocation of five solver pools.
- New scheduler holds the exclusive MG5 output queue and tracks graph task dependencies. Historical queue uses its own files. All computations use stable IDs, atomic data+status checkpoints, deterministic seeds, source and snapshot hashes, failure logs and explicit missing statuses.
- Each 30-minute checkpoint drains admitted tasks at a stable boundary, appends findings and all negative or unresolved outcomes, updates `STATUS.md`, `NEXT_RUN.md`, evidence manifests, current U/H decisions, and validates before commit/push/merge. Then automatically admit next authorized batch. A budget expiry is not a campaign termination condition.

Current measured-cost bounds: MG4 1,593 pending cells ≈21.46 CPU-hours (ideal 7.15 wall hours for three workers). E1 pilot 752 depth tasks ≈10.14 CPU-hours (ideal 3.38 hours), minimum E1 confirm+blind depth ideal ≈27.04 hours at three workers alone. The 10,640 unique pilot tasks also include 8,608 growth and 1,280 probe tasks. New compute cost needs benchmark, not extrapolated precision. See [execution budget](execution-budget.json), [staged allocation](EXECUTION-PLAN.md), [task ledger](tasks.jsonl), [next run](NEXT_RUN.md).

The full machine-readable dependency graph, including separate release gates and evidence outputs, is [AGENT-FLOW.json](AGENT-FLOW.json). Run `python validate_agent_flow.py` before dispatch to validate role count, model settings, node IDs, gate dependencies, acyclicity and checkpoint denominators. Each role has a concise dispatch prompt in [AGENT-BRIEFS.md](AGENT-BRIEFS.md).
