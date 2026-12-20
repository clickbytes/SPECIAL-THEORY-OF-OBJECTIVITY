# Agent A — Growth and historical evidence

See [shared coordination contract](THREE-AGENT-COORDINATION.md). External nodes are shaded; their owners retain execution and release authority.

```mermaid
flowchart TD
  R0["R0: Resource and integrity preflight"]
  L1_01["L1-01: Historical full-depth continuation"]
  A_01["A-01: Snapshot and generator contract"]
  A_02["A-02: Archive mechanism readout"]
  L1_02["L1-02: Historical independent audit"]
  B_01["B-01: Sparse probe integration and calibration"]
  B_02["B-02: Phase and held-out analysis repair"]
  L2_01["L2-01: Complete E1–E3 task integration"]
  D_03["D-03: Independent end-to-end readiness audit"]
  C_01["C-01: Scheduler recovery and pilot resource benchmark"]
  C_02["C-02: Pilot release freeze"]
  L2_02["L2-02: E1 fresh pilot growth and exact controls"]
  L2_04["L2-04: E3 historical replay and frozen graph interventions"]
  L2_05["L2-05: E2 and E3 new growth comparisons"]
  L2_03["L2-03: E1 pilot full G1"]
  L5_02["L5-02: Pilot review, fixed densification and power"]
  C_03["C-03: Confirmatory release freeze"]
  L2_06["L2-06: E1–E3 independent confirmation"]
  L5_03["L5-03: Independent confirmation audit"]
  R0 --> L1_01
  R0 --> A_01
  R0 --> A_02
  L1_01 --> L1_02
  A_01 --> B_01
  A_01 --> B_02
  R0 --> L2_01
  A_01 --> L2_01
  A_02 --> L2_01
  A_01 --> D_03
  L2_01 --> C_01
  C_02 --> L2_02
  C_02 --> L2_04
  C_02 --> L2_05
  L2_02 --> L2_03
  L2_03 --> L5_02
  L2_04 --> L5_02
  L2_05 --> L5_02
  C_03 --> L2_06
  L2_06 --> L5_03
  classDef external fill:#dddddd,color:#222,stroke:#777
  class B_01 external
  class B_02 external
  class C_01 external
  class C_02 external
  class C_03 external
  class D_03 external
  class L1_02 external
  class L5_02 external
  class L5_03 external
  class R0 external
```

## Owned deliverables

| Node | Completion criterion |
|---|---|
| L1-01 | All 1593 remaining original tasks measured or explicitly classified with solver evidence |
| A-01 | Version tags, ancestry, actual graph size, event schedule, alternate schedules and initial graphs; retain TD=A alias, original IDs and graph hash; deterministic small controls |
| A-02 | Analyze all 204 already replayed histories for interface scarcity, cancellation, age and drift; no rerun of verified tasks |
| L2-01 | Queue IDs, exact-size expansion and dependencies, native G1 diagnostics, replay and source tests ready |
| L2-02 | 80 branch histories through g7, hashes and all fixed controls |
| L2-04 | Use completed 204/204 archive replay and A-02 readout; finish frozen interventions and audit; no duplicate archive calculations |
| L2-05 | All asymmetric and absorbing variants and K+/K−/K0 matched shuffles, both roots |
| L2-03 | 752 fixed cells, all histories and observed/blocked statuses retained |
| L2-06 | All fixed rule/control histories, both roots; full G1 for E1, causal drift and matched age/composition comparisons |
