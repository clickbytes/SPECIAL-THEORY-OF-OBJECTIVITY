# NEXT-96 · Can the same deleted slots support all three lengths?

Only two of 32 archived histories support all three bands in both roots with the original REC05 slots. A redesigned search finds connected examples on all 64 untreated graphs. It changes the deleted set before matching the three arms. It leaves the degree of every vertex, the tag at every slot and the orientation of every first endpoint intact.

## Original slots

[Eligibility](eligibility.csv) uses all 64 untreated g3 graphs. Replaying REC05 stream 5 restores the original twenty slots. A compatibility graph on these slots joins i and j if exchanging their second endpoints gives both required untreated lengths with four distinct endpoints. A perfect matching is necessary. For each residual set, branch on a minimum-degree slot, try each partner and recurse after removing both. The empty set succeeds. Memoization retains the answer on every visited set. If all children fail there is no perfect matching even before considering connectivity. The [independent check](revision/recheck.py) branches on the first residual slot and uses a separate shortest-path computation.

| Required lengths for every insertion | Legal witness / 64 | Impossible even before checking connectivity |
|---|---:|---:|
| 2–4 | 64 | 0 |
| 5–9 | 12 | 52 |
| ≥10 | 64 | 0 |
| 10–19 | 54 | 10 |
| ≥20 | 0 | 64 |

A legal witness uses the same twenty oriented slots for ten exchanges. Every intermediate graph is simple and connected. The last two rows are stricter subranges of the far band. Absence of an entirely ≥20-hop matching allows individual ≥20-hop insertions. Histories 16 and 32 are the only complete paired triples. No resampling or alternative histories fill missing cells.

The [search](search.py) tries at most 128 complete matchings per band in forward and reverse order, also including the two original arms. Each accepted graph has exact Z = Σ(u+1)(v+1) over bridges, using pre-deletion degree sums with u+v=432. Let Z0 denote the untreated value. For each set of realized Z values take the smallest possible span across three witnesses divided by Z0. Enumerating all observed values as possible minima and taking the smallest eligible value in each band suffices. This uses actual witnesses rather than continuous interpolation. Even the smallest observed normalized span was 14.62%. The bounded search cannot exclude a closer match among untested legal orders. Runtime was 12.27 s on one thread.

## Archived redesign

[Redesign](revision/redesign.py) uses the same untreated controls, no outcomes. Five groups of four slots each support two short and two crossed middle switches. A far matching can connect across groups. Every arm still exchanges the same twenty slots. This differs from REC05 in how the slots are chosen and grouped. The [results](revision/revised.csv) are feasibility measurements. Algorithms were developed on this archive. There are no independent trials of prospective performance here.

The deterministic optimizer starts Python Random(5) afresh per graph. Short candidates are sorted by Z after the individual exchange. Each of at most 512 proposals samples lists using index floor(length × uniform^exponent), cycling exponents 1, 3, 4 and 6. From proposal 97, three out of each four proposals can reuse 2–4 groups from the incumbent. Each proposal gets at most 60 draws to form its groups. It considers at most three far matchings, retains the first strict improvement in triple span and stops early at zero. After selecting slots it adds at most 32 matchings per band to the incumbent and minimizes the span over those realized sets. All efforts are bounded. Failure to find a witness in this design need not imply impossibility. A group can share vertices with another group, while slots remain distinct and each individual switch requires four different vertices.

There were 16,261 proposals, of which 6,401 were feasible. The [receipt](revision/receipt.json) reports 43.49 s and 92,932 KiB peak RSS. The same Z does not imply the same cut profile or slow mode.

| Largest normalized span | T / 32 | D / 32 | Both roots / 32 |
|---|---:|---:|---:|
| Exactly zero | 13 | 28 | 9 |
| 1% | 22 | 30 | 20 |
| 5% | 31 | 32 | 31 |
| 10% | 32 | 32 | 32 |

The largest spread was 5.86% for h13 T. These descriptive cutoffs measure design support. They do not set an equivalence margin for gap effects. In particular, different Z values within the same band were found for only 40 short, 48 middle and 34 far cases. Only 27/64 showed any variation in all three bands, covering both roots in just two histories. Selection for cross-band agreement can reduce within-band variation. Keep the original negative feasibility result. The revised design can assess an association with insertion distance conditional on this selection procedure. It cannot identify a causal role of Z or guarantee a separate within-band intervention.

## Independent checks and replay

[Direct verification](revision/checks.json) recomputes Z by deleting each edge in turn, recomputes unweighted distances by Dijkstra, and traverses the full graph after every switch. It verifies all 194 fixed witnesses, 126 exact empty cases and 384 revised primary or alternative witness records, with 5,780 prefix checks. Alternatives may repeat the primary when only one Z was found. The A2 output is hashed for the dependency receipt only. No spectral values enter the selection code.

Run from MG5 after A1, A2 and B1. Outputs are checked against existing evidence before replacement.

~~~bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
dir=runs/NEXT-96/hour1/A/A3
python "$dir/fixed.py"
python "$dir/revision/redesign.py"
python "$dir/revision/recheck.py"
~~~
