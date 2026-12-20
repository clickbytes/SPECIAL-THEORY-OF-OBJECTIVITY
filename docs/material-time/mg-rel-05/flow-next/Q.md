# NEXT-96 · Q · Coordination and release

What is ready to run and what must wait?

Read [the operating rules](README.md), [registry](../../../../FINDINGS.md), [release](../PILOT-RELEASE.json) and [supervisor instructions](../WINDOWS-839.md). Q alone owns releases, common files and integration.

[Coordinator rules and handoff format](README.md) · [Atlas](output/pdf/atlas.pdf) · [Task definitions](plan.json)

## Start instruction

You own only Q tasks under NEXT-96. Read the common rules and the assigned row below. Verify every required receipt before work. Return one manifest and the artifact for that ID. Do not start a successor on your own.

## Dependencies

Solid arrows are required inputs. Dashed arrows show a handoff to another owner. A blocked input holds its descendants. Always send the blocker to Q.

~~~mermaid
flowchart TD
    Q0["Q0 · Verify the starting point"]
    Q1["Q1 · Approve the geometry design"]
    Q2["Q2 · Approve passive validation"]
    Q3["Q3 · Approve clock controls"]
    Q4["Q4 · Seal the g6 forecasts"]
    Q5["Q5 · Decide whether to extend"]
    Q6["Q6 · Authorize blind transfer"]
    Q7["Q7 · Review the quantum proposal"]
    Q8["Q8 · Publish the integrated review"]
    Q0 -.-> A1
    Q0 -.-> B1
    Q0 -.-> C1
    A3 --> Q1
    B2 --> Q1
    C2 --> Q1
    Q1 -.-> A4
    B2 --> Q2
    C2 --> Q2
    Q2 -.-> B3
    C3 --> Q3
    Q3 -.-> C4
    A4 --> Q4
    B4 --> Q4
    Q4 -.-> A5
    Q4 -.-> C5
    B3 --> Q5
    B5 --> Q5
    Q5 -.-> A6
    Q5 -.-> B6
    Q5 -.-> C6
    B6 --> Q6
    Q6 -.-> A7
    Q6 -.-> C7
    B7 --> Q7
    Q7 -.-> A8
    Q7 -.-> C8
    B8 --> Q8
    A1["A1"]:::handoff
    A3["A3"]:::handoff
    A4["A4"]:::handoff
    A5["A5"]:::handoff
    A6["A6"]:::handoff
    A7["A7"]:::handoff
    A8["A8"]:::handoff
    B1["B1"]:::handoff
    B2["B2"]:::handoff
    B3["B3"]:::handoff
    B4["B4"]:::handoff
    B5["B5"]:::handoff
    B6["B6"]:::handoff
    B7["B7"]:::handoff
    B8["B8"]:::handoff
    C1["C1"]:::handoff
    C2["C2"]:::handoff
    C3["C3"]:::handoff
    C4["C4"]:::handoff
    C5["C5"]:::handoff
    C6["C6"]:::handoff
    C7["C7"]:::handoff
    C8["C8"]:::handoff
    classDef handoff fill:#eff4fa,stroke:#7796ae,color:#173653
~~~

## Task cards

### Q0

**Verify the starting point**

Requires the pinned intake snapshot.

Read the registry and latest drained audits. Verify source hashes, free resources and both supervisors. Allocate separate scratch paths. Unlock archived and synthetic inputs only.

Write `Q/Q0/intake.json`. Hand off to [A1](A.md#a1), [B1](B.md#b1), [C1](C.md#c1).

**If blocked**  Mark missing inputs and keep the affected work closed.

### Q1

**Approve the geometry design**

Requires [A3](A.md#a3), [B2](B.md#b2), [C2](C.md#c2).

Check common-slot feasibility, Z overlap, costs, power and disjoint seeds. Commit matching, model families and g6 failure rules before new comparisons.

Write `Q/Q1/geometry-release.json`. Hand off to [A4](A.md#a4).

**If blocked**  Hold the distance branch. B and C may continue independently.

### Q2

**Approve passive validation**

Requires [B2](B.md#b2), [C2](C.md#c2).

Commit conditional predictions, continuation streams, precision budget and resource caps separately from the mixed pilot.

Write `Q/Q2/memory-release.json`. Hand off to [B3](B.md#b3).

**If blocked**  Hold B3 only. Report inadequate resources or precision.

### Q3

**Approve clock controls**

Requires [C3](C.md#c3).

Lock calibration inputs, source selection, training process, time normalization, alternative models and error limits.

Write `Q/Q3/clock-release.json`. Hand off to [C4](C.md#c4).

**If blocked**  Continue geometry and memory while the clock design is revised.

### Q4

**Seal the g6 forecasts**

Requires [A4](A.md#a4), [B4](B.md#b4).

Check prediction hashes, common support, missing data and software version before g6 access. Keep the clock calibration independent.

Write `Q/Q4/g6-seal.json`. Hand off to [A5](A.md#a5), [C5](C.md#c5).

**If blocked**  No g6 scores until the released comparison is reproducible.

### Q5

**Decide whether to extend**

Requires [B3](B.md#b3), [B5](B.md#b5).

Publish separate outcomes for passive memory, shortcuts and clocks. Register any subsequent local-rule design and controls with new IDs and seeds.

Write `Q/Q5/extension.json`. Hand off to [A6](A.md#a6), [B6](B.md#b6), [C6](C.md#c6).

**If blocked**  Preserve the negative verdict and report what can still be tested.

### Q6

**Authorize blind transfer**

Requires [B6](B.md#b6).

Verify all relevant pilot, independent power, release and calibration requirements. Seal forecasts, grammar, sizes, sources and untouched validation pool before access.

Write `Q/Q6/blind-seal.json`. Hand off to [A7](A.md#a7), [C7](C.md#c7).

**If blocked**  A missing external MG5 release cannot be inferred from this graph.

### Q7

**Review the quantum proposal**

Requires [B7](B.md#b7).

Assess whether a defined operator, matched baseline and falsifiable test justify a separate simulation. Freeze inputs and fail conditions before release.

Write `Q/Q7/quantum-release.json`. Hand off to [A8](A.md#a8), [C8](C.md#c8).

**If blocked**  End the classical report with quantum work marked NOT_RUN.

### Q8

**Publish the integrated review**

Requires [B8](B.md#b8).

Verify all reports and independent checks, append findings and project summary, reproduce cleanly and merge. Publish partial checkpoints independently even when downstream work is blocked.

Write `Q/Q8/publication.md`. Hand off to the project register.

**If blocked**  Retain the last verified state and record the precise resume command.
