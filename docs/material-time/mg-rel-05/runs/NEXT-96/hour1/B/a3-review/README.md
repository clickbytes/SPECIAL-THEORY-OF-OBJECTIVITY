# Independent review of the archived three-band search

The [A3 finding](../../A/A3/README.md) survives independent verification. The original REC05 twenty deleted slots admit all three bands in both roots only for histories 16 and 32. The redesigned slots admit witnesses on all 64 graphs. These are separate designs.

## Exact failures

For a fixed starting graph, make each of the 20 deleted slots a vertex. Join two slots when they have four distinct endpoints and exchanging their second endpoints gives both required lengths in the untreated graph. A valid ten-switch treatment would be a perfect matching of this compatibility graph. Consider a subset R of slots. Every odd connected component after removing R must match at least one of its vertices with a distinct member of R. More odd components than members of R therefore proves impossibility, without any further connectivity or simplicity tests.

The [audit record](audit.json) stores an explicit R and the list of odd components in each of 126 impossible cases. These certificates need only elementary counting. Successful fixed-slot witness counts were 64 short, 12 middle, 64 far, 54 entirely at 10–19 hops and zero entirely at ≥20. Absence of an all-≥20 matching says nothing about whether one very long insertion can occur in a mixed matching.

## Revised witnesses

The [independent check](check.py) recomputes distances by breadth-first search, verifies each switch and every connected simple prefix, and recomputes B and Z by iterative low-link traversal. It verifies all 194 successful original and 384 revised primary or alternative witness records, covering 5,780 prefixes. Alternative records can repeat the primary when no distinct Z was found. All original input hashes match the respective receipts.

In all 41 revised primary triples with identical Z across bands, B was also identical. Nine histories have this property for both roots. By the [exact passive law](../../../../../deduction/transport/PROOFS.md) these triples have equal predicted means for both bridge fraction and U at every later size. Equal expected values need not imply equal individual trajectories or equal relaxation rates. This check also does not show that equal Z forces equal B in other designs.

The 1%, 5% and 10% span cutoffs cover 20, 31 and 32 complete paired histories respectively. However, the supplied alternatives differ in Z across every band on only 27 graphs and both roots of only two histories. Selection for tight cross-band agreement can leave little variation for an independent within-band test. The reported minimum normalized span in the original bounded search was 14.62%. We did not independently optimize the choices or certify that minimum globally. No prospective yield, gap effect or causal mechanism follows from this administrative feasibility check.

[Protocol](PROTOCOL.md) and [receipt](receipt.json). From B, run `python a3-review/check.py` with one BLAS thread and the 3 GiB VM cap. No additional growth or intervention trials are needed.
