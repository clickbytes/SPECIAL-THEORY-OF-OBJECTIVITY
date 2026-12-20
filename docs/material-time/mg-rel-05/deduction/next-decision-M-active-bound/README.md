# A coupling disagreement bound links active motif mismatch to memory

**Evidence status: exact upper bounds under specified coupling; finite verification in the companion check.** The paired graph histories have the same size, aligned ordered physical slots, same chosen slot at every event, same appended vertex labels and exact native TD patch order. Both graphs are connected and simple, with maximum degree three and M>1. Vertex labels and edge orientations are part of the coupling. Initially aligned slot tags and modified second endpoints are the matched-intervention setting. The result gives no sharpness, lower bound or sign.

## Exact oriented endpoint and tag updates

Let E count mismatching endpoint-coordinate occurrences across aligned oriented slots (an edge contributes zero, one or two), T count differing slot tags, and K count events with different birth motifs since an aligned post-intervention start with E=E₀ and T=0. Let e and a be the indicator that the selected parent slots' second endpoints and tags respectively differ, and b the indicator that the two birth motifs differ.

In a shared birth each parent endpoint survives as one corresponding child-coordinate occurrence, every new internal coordinate agrees, and swap-pop moves the same last slot in both arms. Thus E is unchanged. For unequal births, use native T and D ordered child arrays (u,v terminals, n the next new vertex):

    T: (u,n), (n,v),   (n,n+1),   (n+1,n+2), (n+2,n+3), (n+3,n+1)
    D: (u,n), (n,n+1), (n+1,n+3), (n,n+2),   (n+2,n+3), (n+3,v)

There are exactly five newly unequal coordinate positions other than the first terminal coordinate. The old second-terminal mismatch no longer occupies a corresponding position. Swapping the two arms leaves the count unchanged. All new vertices have labels greater than old endpoint labels, so accidental equality of an old terminal with a newly introduced vertex cannot occur. Therefore

    E' = E + (5−e)b
    T' = T − a + 6b.

These formulas use literal physical slot order. If child order or coupling changes, the coefficient must be derived again. It follows pathwise that

    E ≤ E₀ + 5K,    T ≤ 6K.

For passive matched replay K=0, E remains fixed and T stays zero. At an active event with common motifs but different tags on the parent, T can decrease while E is unchanged.

## Neighbor support and conditional source

Write x for the active T fraction and n for the uniform-parent mean of its neighbors' T fraction, using the candidate copy kernel. For each slot, its neighbor set is the union of incident slots at its two vertices excluding itself. A connected graph with M>1 has at least one such neighbor for every slot and at most four. The per-slot neighbor fraction lies in [0,1].

First set aside all slots with any unequal endpoint coordinate, at most E slots. For a remaining slot with equal endpoints, a neighbor set can differ only if some other slot j changes endpoint vertex membership. Each mismatching endpoint coordinate of j can remove membership at its old vertex and add membership at its new vertex. At each of those two vertices, at most two other slots with identical endpoints across arms can be adjacent, because the graph has maximum degree three and j occupies one slot in the corresponding arm. Thus changed membership affects at most 4E further slots. Among slots still unaffected, the neighbor sets agree; a difference of their neighbor tag averages then requires an adjacent slot with differing tag. Each such differing-tag slot has at most four neighbors in one arm, so this affects at most 4T further slots. Union bounds may overcount, which is permitted.

Consequently neighbor-fraction differences have support size at most 5E+4T, with each absolute difference at most one. For δ=n−x and signed right-minus-left contrasts,

    |Δn| ≤ (5E+4T)/M
    |Δx| ≤ T/M
    |Δδ| ≤ 5(E+T)/M ≤ (5E₀+55K)/M.

Trivial bounds by the allowed range can tighten these estimates. At q=.50 and ε=.25, the exact active candidate source uses Δp=0.75Δx+0.375Δδ. Hence

    |Δp| ≤ (15E+21T)/(8M) ≤ (15E₀+201K)/(8M).

The absolute direct topology term alone is bounded by (15E₀+165K)/(8M). The support bound only concerns neighbor averages. The ordered neighbor quantile coupling can yield differing actual motifs even when two averages are equal, as the earlier [exact active examples](../next-decision-M-active/README.md) demonstrate.

## Summed memory contribution

Use the [signed forced mean recurrences](../next-decision-M-active/README.md). Define f_j=E[Δp at size j] conditional on the initial paired graphs, and let K_j count discrepancies before that event. If E[K_j]=O(j^β) with 0≤β≤1, then |f_j|=O(j^(β−1)) as an upper bound. The same bound applies if f denotes just the expected direct topology term. The condition β≤1 always includes the trivial worst case because at most one disagreement occurs per replacement.

For j=m,m+5,...,M−5, write A_a(j+5,M) for the product of (1+a/k) over the remaining sizes. Uniformly for fixed starting m and large M the positive products are bounded above by a constant times (M/j)^(a/5). The source part of the expected B/M contrast is

    B_source/M = M⁻¹ Σ_j A_1(j+5,M) f_j.

Taking absolute values bounds it by a constant times M^(−4/5) Σ_j j^(β−6/5). Thus

| Expected disagreement growth | Upper order for absolute B/M source |
|---|---|
| 0≤β<1/5 | O(M^(−4/5)) |
| β=1/5 | O(M^(−4/5) log M) |
| 1/5<β≤1 | O(M^(β−1)) |

More generally E[K_j]=o(j) implies f_j→0 and the normalized B-source tends to zero, by splitting the weighted sum into a fixed initial part and a uniformly small tail. No power law is needed for that conclusion.

The Z-source term transported to U is bounded by

    |Z_source|/(2M²) ≤ C M^(1/5) Σ_j j^(β−11/5) = O(M^(1/5)),

because β≤1 gives a summable exponent. The B-source subtraction in U is of the bounded normalized B order above. Even the trivial bounded-source condition |f_j|≤1 gives O(M^(1/5)) for this absolute U correction. No equality, nonzero limiting coefficient or matching exponent follows; sign cancellations are possible.

For K=0 the bound on the candidate direct term *evaluated on common-birth paired states* is O(1/M), and the transported upper orders recover the passive memory exponents. The actual passive shared-birth source is identically zero because both arms receive the same motif; the counterfactual candidate-copy term need not vanish on those states. Under active growth the cumulative mismatch count can relax the bound on the source, potentially changing the normalized bridge-memory decay. This distinction motivates recording both actual motif disagreement and conditional source telemetry rather than treating unequal births as automatic mean forcing.

## Finite exact verification

The exact checks passed all 7,168 one-step and 13,440 two-step cases, and reproduced the output byte-for-byte. The largest observed affected support was 17 slots, largest absolute imbalance 1/16, largest support fraction of its bound 3/5, and largest imbalance fraction of its bound 1/24. These finite checks show the bound is conservative on the tested examples. [Results](results.json).

The prospective [frozen controls](PROTOCOL.md) at commit `05b693979d` check native child ordering, all 7×4 first-event choices for each of 128 shared slot tag assignments in two matched fixtures, and all 7×12×16 two-event paths for five prespecified patterns in each fixture. Exact fractions are used for neighbor averages and imbalance bounds. The [check](check.py) verifies the endpoint and tag formulas after each selected event, absolute and support bounds, and cumulative K bounds. The finite controls detect implementation errors but do not replace the proof.

```bash
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
ulimit -v 3145728
sha256sum -c FREEZE.sha256
python check.py | cmp - results.json
sha256sum -c EVIDENCE.sha256
```
