# Agent D — Integrity, statistics and independent review

See [shared coordination contract](THREE-AGENT-COORDINATION.md). External nodes are shaded; their owners retain execution and release authority.

```mermaid
flowchart TD
  U0["U0: Accepted historical reconstruction"]
  R0["R0: Resource and integrity preflight"]
  L1_01["L1-01: Historical full-depth continuation"]
  A_01["A-01: Snapshot and generator contract"]
  D_01["D-01: Scheduler release and recovery safeguards"]
  D_02["D-02: Statistical calibration and power"]
  L1_02["L1-02: Historical independent audit"]
  B_01["B-01: Sparse probe integration and calibration"]
  B_02["B-02: Phase and held-out analysis repair"]
  D_03["D-03: Independent end-to-end readiness audit"]
  L5_01["L5-01: Independent readiness review"]
  C_01["C-01: Scheduler recovery and pilot resource benchmark"]
  L2_04["L2-04: E3 historical replay and frozen graph interventions"]
  L2_05["L2-05: E2 and E3 new growth comparisons"]
  L3_02["L3-02: E4 full pilot map"]
  L3_03["L3-03: E5 training grammar pilot"]
  L2_03["L2-03: E1 pilot full G1"]
  L3_04["L3-04: Larger graph benchmarks"]
  L4_02["L4-02: E6 scales and coarse grouping"]
  L4_03["L4-03: E7 pilot propagation"]
  L5_02["L5-02: Pilot review, fixed densification and power"]
  C_03["C-03: Confirmatory release freeze"]
  L2_06["L2-06: E1–E3 independent confirmation"]
  L3_05["L3-05: E4–E5 independent confirmation"]
  L4_04["L4-04: E6–E7 independent confirmation"]
  L5_03["L5-03: Independent confirmation audit"]
  C_04["C-04: Blind release seal"]
  L5_04["L5-04: Independent blind validation"]
  L5_05["L5-05: Final independent reviewer"]
  C_05["C-05: Final integration"]
  U0 --> R0
  R0 --> D_01
  R0 --> D_02
  L1_01 --> L1_02
  A_01 --> D_03
  B_01 --> D_03
  B_02 --> D_03
  D_01 --> D_03
  D_02 --> D_03
  R0 --> L5_01
  D_03 --> L5_01
  L5_01 --> C_01
  L2_03 --> L5_02
  L2_04 --> L5_02
  L2_05 --> L5_02
  L3_02 --> L5_02
  L3_03 --> L5_02
  L3_04 --> L5_02
  L4_02 --> L5_02
  L4_03 --> L5_02
  L5_02 --> C_03
  L2_06 --> L5_03
  L3_05 --> L5_03
  L4_04 --> L5_03
  L5_03 --> C_04
  C_04 --> L5_04
  L5_04 --> L5_05
  L1_02 --> C_05
  L5_05 --> C_05
  classDef external fill:#dddddd,color:#222,stroke:#777
  class A_01 external
  class B_01 external
  class B_02 external
  class C_01 external
  class C_03 external
  class C_04 external
  class C_05 external
  class L1_01 external
  class L2_03 external
  class L2_04 external
  class L2_05 external
  class L2_06 external
  class L3_02 external
  class L3_03 external
  class L3_04 external
  class L3_05 external
  class L4_02 external
  class L4_03 external
  class L4_04 external
  class R0 external
```

## Owned deliverables

| Node | Completion criterion |
|---|---|
| U0 | 40/40 replica scientific cells exact; historical source manifests and small controls verified |
| D-01 | Bind code/task/data hashes, exclusive writer, real process interruption in temporary synthetic queue; validate corruption recovery and explicit blocked children |
| D-02 | Rename statistics module; equivalence and exact binomial power; complete families, history blocks, missing outcomes and coverage controls |
| L1-02 | Independent checks for newly computed original tasks, summary for full 1984 denominator and observed G1 status |
| D-03 | Synthetic growth→cheap→depth/probe→audit, schema and task coverage, release integrity, TD alias, separate family 52 blind minimum and versioned addendum |
| L5-01 | Power procedure, simultaneous paired bootstrap, Holm, missing-data policy, blind access plan and code review |
| L5-02 | All pilot outputs audited; 90% familywise power and 5% familywise error planning, minimum 32 whole-history blocks; report underpowered families |
| L5-03 | Paired blocks, simultaneous intervals, Holm, exact binomial bounds, separately recalculated counterexamples |
| L5-04 | Independent family 52 with >=32 blocks, sealed predictions, grammar C and withheld size/parameters; A/B execute assigned tasks through coordinator queue, D controls access and review |
| L5-05 | Independent estimators, counterexample reproduction, scope and novelty check; prepare H1-H7 U0-U4 status with uncertainty |
