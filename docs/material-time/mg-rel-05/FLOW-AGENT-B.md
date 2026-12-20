# Agent B — Geometry and propagation

See [shared coordination contract](THREE-AGENT-COORDINATION.md). External nodes are shaded; their owners retain execution and release authority.

```mermaid
flowchart TD
  R0["R0: Resource and integrity preflight"]
  A_01["A-01: Snapshot and generator contract"]
  B_01["B-01: Sparse probe integration and calibration"]
  B_02["B-02: Phase and held-out analysis repair"]
  L4_01["L4-01: Implement scale and propagation probes"]
  L3_01["L3-01: Implement independent scaling and E4 measurement"]
  D_03["D-03: Independent end-to-end readiness audit"]
  C_01["C-01: Scheduler recovery and pilot resource benchmark"]
  C_02["C-02: Pilot release freeze"]
  L3_02["L3-02: E4 full pilot map"]
  L3_03["L3-03: E5 training grammar pilot"]
  L3_04["L3-04: Larger graph benchmarks"]
  L4_02["L4-02: E6 scales and coarse grouping"]
  L4_03["L4-03: E7 pilot propagation"]
  L5_02["L5-02: Pilot review, fixed densification and power"]
  C_03["C-03: Confirmatory release freeze"]
  L3_05["L3-05: E4–E5 independent confirmation"]
  L4_04["L4-04: E6–E7 independent confirmation"]
  L5_03["L5-03: Independent confirmation audit"]
  A_01 --> B_01
  A_01 --> B_02
  R0 --> L4_01
  B_01 --> L4_01
  R0 --> L3_01
  B_01 --> L3_01
  B_02 --> L3_01
  B_01 --> D_03
  B_02 --> D_03
  L3_01 --> C_01
  L4_01 --> C_01
  C_02 --> L3_02
  C_02 --> L3_03
  L3_03 --> L3_04
  L3_03 --> L4_02
  C_02 --> L4_02
  L3_03 --> L4_03
  C_02 --> L4_03
  L3_02 --> L5_02
  L3_03 --> L5_02
  L3_04 --> L5_02
  L4_02 --> L5_02
  L4_03 --> L5_02
  C_03 --> L3_05
  C_03 --> L4_04
  L3_05 --> L5_03
  L4_04 --> L5_03
  classDef external fill:#dddddd,color:#222,stroke:#777
  class A_01 external
  class C_01 external
  class C_02 external
  class C_03 external
  class D_03 external
  class L5_02 external
  class L5_03 external
  class R0 external
```

## Owned deliverables

| Node | Completion criterion |
|---|---|
| B-01 | Read actual base/10 snapshot; integer seed words; sampled localized sources, no dense N×N; endpoint MSD, exact heat/wave, energy, arrival and ancestry controls; benchmark RSS |
| B-02 | Active edge share, actual sizes, condition grouping, normalized holdout index, fixed windows, competing models and curve equivalence |
| L4-01 | Exact small controls, conservation, step halving, coarse-graining and growth state-transfer tests |
| L3-01 | Sparse estimators, alternate schedule/roots, motif enumeration, calibration and fixed grid analysis tests |
| L3-02 | 125 points, 8 paired histories per point, all controls and edges, overlap deduplicated |
| L3-03 | A/B, multiple schedules and starts, full curves and independent dH/ds/dw, g3-g7 |
| L3-04 | g8 benchmark; g9 only after measured capacity; actual size, memory, time, failures; explicit unavailable sizes |
| L4-02 | Graph scale vs size comparisons, two grouping methods and independent-observable predictions |
| L4-03 | Walk, heat and wave probes, static and growing; source/radius/threshold checks and convergence |
| L3-05 | All frozen cross sections, neighbors, alternatives and A/B size tests; no exclusion based on outcomes |
| L4-04 | Independent scale tests and propagation curves/controls within frozen scope |
