# NEXT-96 · A · Geometry and exceptions

Why does a long link sometimes slow relaxation?

Start with the [exact reversals](../deduction/transport/RESULTS.md), [slot design](../recovery05/PROTOCOL.md) and [raw paired rows](../deduction/transport/rec05-contrasts.csv). Preserve the distinction between root 0 (T) and root 1 (D).

[Coordinator rules and handoff format](README.md) · [Atlas](output/pdf/atlas.pdf) · [Task definitions](plan.json)

## Start instruction

You own only A tasks under NEXT-96. Read the common rules and the assigned row below. Verify every required receipt before work. Return one manifest and the artifact for that ID. Do not start a successor on your own.

## Dependencies

Solid arrows are required inputs. Dashed arrows show a handoff to another owner. A blocked input holds its descendants. Always send the blocker to Q.

~~~mermaid
flowchart TD
    A1["A1 · Reconstruct histories 12 and 20"]
    A2["A2 · Locate the exceptions"]
    A3["A3 · Test comparable rewiring"]
    A4["A4 · Run the frozen comparison"]
    A5["A5 · Test the distance prediction"]
    A6["A6 · Test local self-organization"]
    A7["A7 · Generate sealed transfer graphs"]
    A8["A8 · Prepare matched quantum inputs"]
    Q0 --> A1
    A1 --> A2
    A2 --> A3
    B1 --> A3
    A3 -.-> Q1
    A3 --> A4
    Q1 --> A4
    A4 -.-> B4
    A4 -.-> Q4
    A4 --> A5
    Q4 --> A5
    A5 -.-> B5
    A5 -.-> C5
    A5 --> A6
    Q5 --> A6
    A6 -.-> B6
    A6 -.-> C6
    A6 --> A7
    Q6 --> A7
    A7 -.-> B7
    A7 -.-> C7
    A7 --> A8
    Q7 --> A8
    A8 -.-> C8
    B1["B1"]:::handoff
    B4["B4"]:::handoff
    B5["B5"]:::handoff
    B6["B6"]:::handoff
    B7["B7"]:::handoff
    C5["C5"]:::handoff
    C6["C6"]:::handoff
    C7["C7"]:::handoff
    C8["C8"]:::handoff
    Q0["Q0"]:::handoff
    Q1["Q1"]:::handoff
    Q4["Q4"]:::handoff
    Q5["Q5"]:::handoff
    Q6["Q6"]:::handoff
    Q7["Q7"]:::handoff
    classDef handoff fill:#eff4fa,stroke:#7796ae,color:#173653
~~~

## Task cards

### A1

**Reconstruct histories 12 and 20**

Requires [Q0](Q.md#q0).

Read REC05 for both roots at g3–g5. Verify the 20 deleted slots, endpoint roles, degrees and connectivity. Recover active and passive pairs with their hashes.

Write `A/A1/pairs.csv`. Hand off to [A2](A.md#a2).

**If blocked**  Quarantine a mismatched graph. Never substitute another history.

### A2

**Locate the exceptions**

Requires [A1](A.md#a1).

Check the six h12 D inequalities by rational inertia. Contrast h20 D and the two T roots. Map bridge sides, alternate paths, cycles and the support of the slowest mode. Compare eigenspaces near ties.

Write `A/A2/cuts.csv`. Hand off to [A3](A.md#a3).

**If blocked**  If ordering fails, stop its interpretation and send the discrepancy to B.

### A3

**Test comparable rewiring**

Requires [A2](A.md#a2), [B1](B.md#b1).

On archived graphs or synthetic fixtures only, search the same 20 oriented slots for 2–4, 5–9 and ≥10 original hops. Keep degrees, tags and connected intermediate graphs. Tabulate overlap in Z without reading gaps.

Write `A/A3/eligibility.csv`. Hand off to [A4](A.md#a4), [Q1](Q.md#q1).

**If blocked**  Report missing bands and failed attempts. Seek a revised block design before new runs.

### A4

**Run the frozen comparison**

Requires [A3](A.md#a3), [Q1](Q.md#q1).

Use fresh approved histories, both roots, untreated control and active/passive arms. Compare bands at similar Z and different Z within bands through g5. Retain all failures and log the shared quantile and neighbor-rank controls.

Write `A/A4/training.jsonl`. Hand off to [A5](A.md#a5), [B4](B.md#b4), [Q4](Q.md#q4).

**If blocked**  Do not replace missing arms or inspect g6. Send a partial manifest to Q.

### A5

**Test the distance prediction**

Requires [A4](A.md#a4), [Q4](Q.md#q4).

Open only approved g6 geometry after the prediction freeze. Score graded, step and constant alternatives. Include within-band distances and both roots. Deliver graph IDs, residuals and adverse cases to B and C.

Write `A/A5/transfer.csv`. Hand off to [A6](A.md#a6), [B5](B.md#b5), [C5](C.md#c5).

**If blocked**  If intervals overlap the decision boundary, report unresolved.

### A6

**Test local self-organization**

Requires [A5](A.md#a5), [Q5](Q.md#q5).

Compare local history, congestion and alternate-route rules with matched random, identity and shuffled controls. Ban global shortest-path or gap targets in growth. Vary starts, grammars and schedules on training histories.

Write `A/A6/growth.jsonl`. Hand off to [A7](A.md#a7), [B6](B.md#b6), [C6](C.md#c6).

**If blocked**  Reject a rule that uses global information. Preserve failed rules in the comparison.

### A7

**Generate sealed transfer graphs**

Requires [A6](A.md#a6), [Q6](Q.md#q6).

Generate only the assigned blind graph IDs for the reserved grammar, size, parameters and initial states. Hand immutable snapshots, event logs and missing cells to C without viewing scores.

Write `A/A7/blind-graphs.jsonl`. Hand off to [A8](A.md#a8), [B7](B.md#b7), [C7](C.md#c7).

**If blocked**  Stop on any seed overlap or graph contract change.

### A8

**Prepare matched quantum inputs**

Requires [A7](A.md#a7), [Q7](Q.md#q7).

Supply frozen graphs and matched classical baselines, vertex measures, adjacency conventions and source locations. Verify equal graph identities before handing operators to C.

Write `A/A8/operators.json`. Hand off to [C8](C.md#c8).

**If blocked**  Withhold comparison if normalization or the graph set changes.
