# NEXT-96 · B · Memory and predictions

How long does a change to the original graph matter?

Start with the [proofs](../deduction/transport/PROOFS.md), [forecast table](../deduction/transport/laws.json) and [composition bounds](../deduction/composition/README.md). Check the long-minus-short sign convention.

[Coordinator rules and handoff format](README.md) · [Atlas](output/pdf/atlas.pdf) · [Task definitions](plan.json)

## Start instruction

You own only B tasks under NEXT-96. Read the common rules and the assigned row below. Verify every required receipt before work. Return one manifest and the artifact for that ID. Do not start a successor on your own.

## Dependencies

Solid arrows are required inputs. Dashed arrows show a handoff to another owner. A blocked input holds its descendants. Always send the blocker to Q.

~~~mermaid
flowchart TD
    B1["B1 · Reproduce the memory laws"]
    B2["B2 · Seal bridge predictions"]
    B3["B3 · Check fresh continuations"]
    B4["B4 · Challenge the explanation"]
    B5["B5 · Audit the held-out scores"]
    B6["B6 · Freeze transfer predictions"]
    B7["B7 · Judge transfer independently"]
    B8["B8 · Review the quantum comparison"]
    Q0 --> B1
    B1 -.-> A3
    B1 --> B2
    B2 -.-> Q1
    B2 -.-> Q2
    B2 --> B3
    Q2 --> B3
    B3 -.-> Q5
    A4 --> B4
    B2 --> B4
    B4 -.-> Q4
    A5 --> B5
    B4 --> B5
    C5 --> B5
    B5 -.-> Q5
    B5 --> B6
    Q5 --> B6
    A6 --> B6
    C6 --> B6
    B6 -.-> Q6
    B6 --> B7
    A7 --> B7
    C7 --> B7
    B7 -.-> Q7
    B7 --> B8
    C8 --> B8
    B8 -.-> Q8
    A3["A3"]:::handoff
    A4["A4"]:::handoff
    A5["A5"]:::handoff
    A6["A6"]:::handoff
    A7["A7"]:::handoff
    C5["C5"]:::handoff
    C6["C6"]:::handoff
    C7["C7"]:::handoff
    C8["C8"]:::handoff
    Q0["Q0"]:::handoff
    Q1["Q1"]:::handoff
    Q2["Q2"]:::handoff
    Q4["Q4"]:::handoff
    Q5["Q5"]:::handoff
    Q6["Q6"]:::handoff
    Q7["Q7"]:::handoff
    Q8["Q8"]:::handoff
    classDef handoff fill:#eff4fa,stroke:#7796ae,color:#173653
~~~

## Task cards

### B1

**Reproduce the memory laws**

Requires [Q0](Q.md#q0).

Replay the composition envelope and weighted bridge recurrence. Independently check B, U and Z against direct deletion on small graphs. Verify the source records and the sign convention long minus short.

Write `B/B1/law-check.json`. Hand off to [A3](A.md#a3), [B2](B.md#b2).

**If blocked**  Resolve any count or sign mismatch before releasing targets.

### B2

**Seal bridge predictions**

Requires [B1](B.md#b1).

Condition on g3. Record predicted differences in B/M and U at g6 and g7, paired sampling plan, uncertainty and failure rule. Separate Monte Carlo error from variation across the original 32 histories.

Write `B/B2/targets.json`. Hand off to [B3](B.md#b3), [B4](B.md#b4), [Q1](Q.md#q1), [Q2](Q.md#q2).

**If blocked**  If desired precision is unaffordable, mark it underpowered before simulation.

### B3

**Check fresh continuations**

Requires [B2](B.md#b2), [Q2](Q.md#q2).

Use new continuation streams at archived g3. Pair uniform parent slots and untreated births across long and short arms. Compare g6 and g7 means to targets with intervals. Report both roots without counting replays as new histories.

Write `B/B3/continuations.csv`. Hand off to [Q5](Q.md#q5).

**If blocked**  Report mismatches between common births or parent slots. Never silently omit a pair.

### B4

**Challenge the explanation**

Requires [A4](A.md#a4), [B2](B.md#b2).

Independently verify A’s topology contrasts. Fit constant, smooth and step alternatives on training sizes only. Compare distance with weighted cuts, test rank versus quantile coupling and submit numerical g6 predictions.

Write `B/B4/models.json`. Hand off to [B5](B.md#b5), [Q4](Q.md#q4).

**If blocked**  If bands do not identify a threshold, predict uncertainty explicitly.

### B5

**Audit the held-out scores**

Requires [A5](A.md#a5), [B4](B.md#b4), [C5](C.md#c5).

Recompute contrasts and uncertainty from graph-level data. Keep histories paired. Check correction families, raw p values, missingness and the adverse cases. Compare one clock against separate process times.

Write `B/B5/audit.json`. Hand off to [B6](B.md#b6), [Q5](Q.md#q5).

**If blocked**  Report a failed prediction with the original rule and score intact.

### B6

**Freeze transfer predictions**

Requires [B5](B.md#b5), [Q5](Q.md#q5), [A6](A.md#a6), [C6](C.md#c6).

Compare shared versus separate exponents and functions on training data. Lock predictions for the omitted grammar, parameters and size, decision margins and analysis hash. Challenge age and composition effects.

Write `B/B6/blind-plan.json`. Hand off to [B7](B.md#b7), [Q6](Q.md#q6).

**If blocked**  No blind access until Q checks power, calibration and the signed scope.

### B7

**Judge transfer independently**

Requires [B6](B.md#b6), [A7](A.md#a7), [C7](C.md#c7).

Score the frozen forecasts with paired intervals and an independent implementation. Separate H1–H7, U0–U4, bridge and clock decisions. Preserve the full-class verdict if later restricting scope.

Write `B/B7/verdict.csv`. Hand off to [B8](B.md#b8), [Q7](Q.md#q7).

**If blocked**  Mark missing or unresolved decisions explicitly. Do not tune against blind data.

### B8

**Review the quantum comparison**

Requires [B7](B.md#b7), [C8](C.md#c8).

Check conservation, source matching, interference and localization against classical controls. Identify which result depends on the chosen operator and what independent observation could falsify the model.

Write `B/B8/review.md`. Hand off to [Q8](Q.md#q8).

**If blocked**  Keep physical claims open without a calibrated independent prediction.
