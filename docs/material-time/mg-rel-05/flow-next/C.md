# NEXT-96 · C · Dynamics and computation

Can one time factor predict more than one process?

Start with [E7 controls](../E7-SYNTHETIC-PROPAGATION-INDEPENDENT-REVIEW.md), [the isolated runner](../engine09/README.md) and [the resource envelope](../E4-E7-RESOURCE-ENVELOPE.md). Reuse frozen production workers only through the coordinator.

[Coordinator rules and handoff format](README.md) · [Atlas](output/pdf/atlas.pdf) · [Task definitions](plan.json)

## Start instruction

You own only C tasks under NEXT-96. Read the common rules and the assigned row below. Verify every required receipt before work. Return one manifest and the artifact for that ID. Do not start a successor on your own.

## Dependencies

Solid arrows are required inputs. Dashed arrows show a handoff to another owner. A blocked input holds its descendants. Always send the blocker to Q.

~~~mermaid
flowchart TD
    C1["C1 · Build numerical controls"]
    C2["C2 · Measure safe capacity"]
    C3["C3 · Design the common-clock test"]
    C4["C4 · Calibrate independent probes"]
    C5["C5 · Test transfer across processes"]
    C6["C6 · Compare growth and probe time"]
    C7["C7 · Run sealed transfer probes"]
    C8["C8 · Compare unitary and classical motion"]
    Q0 --> C1
    C1 --> C2
    C2 -.-> Q1
    C2 -.-> Q2
    C2 --> C3
    C3 -.-> Q3
    C3 --> C4
    Q3 --> C4
    C4 --> C5
    A5 --> C5
    Q4 --> C5
    C5 -.-> B5
    C5 --> C6
    Q5 --> C6
    A6 --> C6
    C6 -.-> B6
    C6 --> C7
    A7 --> C7
    Q6 --> C7
    C7 -.-> B7
    C7 --> C8
    A8 --> C8
    Q7 --> C8
    C8 -.-> B8
    A5["A5"]:::handoff
    A6["A6"]:::handoff
    A7["A7"]:::handoff
    A8["A8"]:::handoff
    B5["B5"]:::handoff
    B6["B6"]:::handoff
    B7["B7"]:::handoff
    B8["B8"]:::handoff
    Q0["Q0"]:::handoff
    Q1["Q1"]:::handoff
    Q2["Q2"]:::handoff
    Q3["Q3"]:::handoff
    Q4["Q4"]:::handoff
    Q5["Q5"]:::handoff
    Q6["Q6"]:::handoff
    Q7["Q7"]:::handoff
    classDef handoff fill:#eff4fa,stroke:#7796ae,color:#173653
~~~

## Task cards

### C1

**Build numerical controls**

Requires [Q0](Q.md#q0).

Use small paths, cycles, grids and branched graphs. Check diffusion mass, wave energy and slow modes against exact solutions. Keep probe time, integrator step and growth index distinct.

Write `C/C1/fixtures.json`. Hand off to [C2](C.md#c2).

**If blocked**  Stop an inaccurate solver and retain residuals and the failing fixture.

### C2

**Measure safe capacity**

Requires [C1](C.md#c1).

Measure time, RSS, disk and solver error on scratch g6/g7 cases. Test interruption and recovery away from production. Estimate separate costs for passive continuation, distance and clock tests.

Write `C/C2/costs.csv`. Hand off to [C3](C.md#c3), [Q1](Q.md#q1), [Q2](Q.md#q2).

**If blocked**  Reduce concurrency or use sparse operators. Do not replace a frozen worker.

### C3

**Design the common-clock test**

Requires [C2](C.md#c2).

Specify random walk, heat diffusion and waves on the same graphs. Learn one time factor from one training process and predict the others. Freeze sources, radii, thresholds, losses and an independent distance measure.

Write `C/C3/clock-plan.json`. Hand off to [C4](C.md#c4), [Q3](Q.md#q3).

**If blocked**  Reject a design that fits a new time factor to each test curve.

### C4

**Calibrate independent probes**

Requires [C3](C.md#c3), [Q3](Q.md#q3).

Check step halving, wave stiffness and discretization with approved calibration cases. Measure arrival times, 50/90/99% radii and early tails. Save a reproducible negative control with incompatible timescales.

Write `C/C4/calibration.json`. Hand off to [C5](C.md#c5).

**If blocked**  If the test cannot detect its control, withhold clock conclusions.

### C5

**Test transfer across processes**

Requires [C4](C.md#c4), [A5](A.md#a5), [Q4](Q.md#q4).

On the same g6 graphs compare one frozen time factor against independent factors and a no-rescaling baseline. Report uncertainty, residuals and failures separately for each process.

Write `C/C5/clock-scores.csv`. Hand off to [B5](B.md#b5), [C6](C.md#c6).

**If blocked**  A repeated mismatch rejects that clock model only.

### C6

**Compare growth and probe time**

Requires [C5](C.md#c5), [Q5](Q.md#q5), [A6](A.md#a6).

Check growing versus frozen propagation with a fixed event order and state transfer. Measure volume, return, displacement and fronts. Admit g8 then g9 only after separate cost and accuracy reviews.

Write `C/C6/dynamics.jsonl`. Hand off to [B6](B.md#b6), [C7](C.md#c7).

**If blocked**  Record blocked sizes and isolate energy jumps caused by graph updates.

### C7

**Run sealed transfer probes**

Requires [C6](C.md#c6), [A7](A.md#a7), [Q6](Q.md#q6).

Apply the frozen transforms to A’s blind snapshots. Run the predeclared sources and controls without retuning. Send B immutable curves, errors and exit statuses.

Write `C/C7/blind-probes.jsonl`. Hand off to [B7](B.md#b7), [C8](C.md#c8).

**If blocked**  Stop if the forecast hash or solver contract differs.

### C8

**Compare unitary and classical motion**

Requires [C7](C.md#c7), [A8](A.md#a8), [Q7](Q.md#q7).

On Q-approved inputs compare quantum walks with classical propagation. Check Hermiticity, norm, time-step error, interference and localization against exact small cases. Record simulated observables only.

Write `C/C8/quantum.csv`. Hand off to [B8](B.md#b8).

**If blocked**  A failed norm or reference check blocks interpretation.
