# NEXT-96 · Reconstructing the exceptional cases

The D start in history 12 slows under long exchanges even though fewer bridges separate typical vertices. The same exchanges reroute the slowest mode through a region with alternative paths.

[Reconstruction](../A1/pairs.csv) verified 60 archived graphs, including 12 untreated controls. The 48 treatment graphs and 24 comparisons use two selected histories, two roots, three sizes and two growth variants. At g3 the variants are duplicates. Passive replay holds future births fixed. Active growth allows responses to the rewiring. The [exact sign test](../../../../../deduction/transport/certificate.py) was repeated with reversed vertex numbering to change the pivot tie breaks. In h12 D, both growth variants at g3, g4 and g5 gave exactly one eigenvalue below the given threshold in the short arm and two in the long arm, including the shared zero. The [numerical checks](cuts.csv) give a minimum relative separation of 24.39% between the first two nonconstant modes. The largest slow-mode residual was below 6.54e−15. No near tie required a higher-dimensional projector.

## Passive g5 comparison

| History, root | Long / short gap | U short → long | Slow-mode energy on bridges | Squared overlap of slow modes |
|---|---:|---:|---:|---:|
| 12 T | 4.692 | 21.00 → 7.39 | 62.74% → 10.24% | 0.640 |
| 12 D | 0.885 | 4.75 → 3.93 | 6.82% → 2.30% | 0.515 |
| 20 T | 6.149 | 14.74 → 7.04 | 42.54% → 10.15% | 0.534 |
| 20 D | 1.051 | 5.59 → 6.25 | 9.38% → 25.86% | 0.070 |

Use a generalized eigenvector f with (D−A)f = λDf and fᵀDf = 1. The energy fraction of edge xy is (f(x)−f(y))² / λ. For h12 D none of the 20 changed links is a bridge in either passive g5 graph. The highest energy moves from slot 4 (2.35%, shortest bypass 73) to unchanged slot 90 (vertices 8 and 74, 6.40%, shortest bypass 64). A single cut is a poor description of the long mode. The largest squared projection onto a centered, normalized bridge-side indicator falls from 0.405 to 0.131. The largest smaller-side fraction remains 0.10076. At h20 D this projection instead rises from 0.851 to 0.962 while the largest side shrinks from 0.455 to 0.222. Counting or weighting bridges alone does not determine the gap ordering.

[Bridge sides](bridge-sides.csv) records the smaller-side endpoint in each indexed edge, stationary volume before deletion, sum of degree-weighted squared amplitudes on that side and squared projection. The side is recovered by traversing from this endpoint after deleting that slot. [Bypasses](bypasses.csv) gives shortest alternative lengths and cycle lengths for the exchanged leads and the highest-energy edge. Empty bypass means a bridge. The exchanged lead follows the second terminal after every substitution. The cycle rank M−N+1 is fixed at each size.

## Accounting for the sign

For passive graphs let f and h be the short and long modes, D their common degree matrix and L the combinatorial Laplacian. Choose signs so fᵀDh is positive. Then

    (λlong / λshort) − 1 = fᵀ(Llong − Lshort)h / (λshort fᵀDh).

Expand each edge contribution as (f(x)−f(y))(h(x)−h(y)). Common edges cancel. The [five block terms](passive.csv) refer to the original REC05 four-slot groups. In h12 D g5 they contribute −61.65, +52.50, −8.58, +5.17 and +1.01 percentage points. The net change is −11.55%. Block 0 contributes negatively at all three sizes. Block 1 offsets much of that contribution. These signed terms use both final modes, so they cannot predict the effect of performing a single block in isolation. The identity can be ill-conditioned at low overlap, especially h20 D. Each sum agreed with the gap ratio minus one to within 1e−8. No frequencies or population effects follow from selecting two unusual histories.

Run the invocations in the [A1](../A1/receipt.json) and [A2](receipt.json) receipts in order from the MG5 directory under a 3 GiB virtual memory limit.
