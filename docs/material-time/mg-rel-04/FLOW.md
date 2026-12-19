# Iteration flow

```mermaid
flowchart TD
  A[Complete MG-REL-03 A4 spectral and projector cells] --> B[Freeze successor protocol and source manifest]
  B --> C[Four q/epsilon pairs, both root tags, six paired histories]
  C --> D[Candidate, balanced, identity, exact block-shuffle, pure D/T references]
  D --> E[All 204 branch histories g3–g6, 1632 rows]
  E --> F[Verify checkpoint hashes and grow all histories to g7, 408 rows]
  F --> G[Cheap gate and drift, root-gap, matched-composition summaries]
  G --> H{At least 4/6 cheap passes in both roots for branch/pair?}
  H -- No --> I[Record failed, unavailable and pending outcomes]
  H -- Yes --> J[Separate depth budget, unchanged A4 G1 with T/random controls]
  J --> K[Verify full geometry in each root class]
  K --> L[Interior geometry, common composition and matched F64 screens]
  I --> M[Append findings and immutable evidence references]
  L --> M
```

Every branch has the same predeclared growth schedule and diagnostic criteria. The cheap g7 stage covers every history regardless of the g6 results. Only the full stage is conditional. The candidate/balanced comparison identifies graph-dependent composition drift and the exact-count shuffle addresses growth ordering. Neither control replaces the geometrical gate.
