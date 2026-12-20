# Expected cost and conditional forecasts beyond g9

The compressed sampler needs about **437 terminal calls per archived start at g9**, averaged over the 64 starts, plus the initial joint allocation and fixed cut bookkeeping. An explicit g3→g9 continuation performs 2,015,496 replacements. A call and a replacement have different costs. This calculation counts operations and does not imply a corresponding wall-clock speed ratio.

## Terminal genealogy size

Fix m initial slots. For a single initial bridge slot, let L be the number of current terminal leaves in the [canonical genealogy](../canonical/PROOF.md). At m, L = 1. At size M, a uniformly selected edge is one of these leaves with probability L/M. Replacing such a leaf introduces two ordered leads and raises L by one. Other replacements do not change L. Therefore E[L] = A₁(m,M), where

    Aₐ(m,M) = ∏ (1 + a/j),  j = m,m+5,…,M−5
              = Γ((M+a)/5) Γ(m/5) / [Γ((m+a)/5) Γ(M/5)].

A complete binary tree with L leaves has L−1 internal vertices, so an unfolded traversal uses 2L−1 calls. For k slots in the **union** of the two original bridge sets, linearity gives an expected k(2A₁−1) calls. The trees need not be independent.

The [implemented recursion](../canonical/genealogy.py) returns two terminal offsets immediately if a slot has exactly one substitution below it, counting the substitution of that slot. Let C count those single-substitution vertices within the terminal genealogy. Each has six unreplaced children. The six-element sets are disjoint. Selecting a terminal leaf creates one such vertex. Selecting any child of an existing one destroys its single-substitution status. Both changes can occur together. Consequently

    E[C'] = (1−6/M) E[C] + E[L]/M,     C initially zero
    E[C]  = (A₁−A₋₆)/7.

Substitute the product recursion to verify the solution. Each such vertex saves two calls and one random split. Expected implemented calls per original bridge slot are 2A₁−1−2(A₁−A₋₆)/7. Expected nontrivial branch allocations are A₁−1−(A₁−A₋₆)/7.

For fixed m, A₁ grows proportionally to M^(1/5), while A₋₆ decays proportionally to M^(−6/5) when m>6. This follows by summing log(1+a/j) with square-summable remainders. Expected terminal traversal size is therefore O(k M^(1/5)) at fixed m. It also requires a joint allocation over m slots and aggregation of their volumes over the precomputed cut sides. With m=216 those are fixed-size operations. The scaling counts recursive calls and fixed-arity splits, assuming unit cost per such operation. It is not a bound on worst-case recursion depth, arbitrary-precision integer costs, floating-point sampling errors or execution time.

## Deterministic extrapolation

Let Δ mean long minus short and let ΔB₀ and ΔZ₀ denote the g3 signed bridge count and weighted-cut differences. The [passive forecast](../../../../../deduction/transport/PROOFS.md) gives

    E[ΔB/M] = A₁ ΔB₀ / M
    E[ΔU]   = [A₁₁ ΔZ₀ − (2M+1)A₁ ΔB₀] / (2M²).

These are expectations only. The table averages equally across the 32 archived histories and two roots. The original bridge union contains 1,360 slots across T starts and 676 across D starts. No new histories, intervention choices or g10–g12 trajectories were generated.

| Level | M | Expected ΔB/M × 10⁶ | Expected ΔU | Mean unfolded calls | Mean implemented calls |
|---|---:|---:|---:|---:|---:|
| g9 | 10,077,696 | −8.682151 | −22.457888 | 515.5 | 437.3 |
| g10 | 60,466,176 | −2.070648 | −32.136535 | 751.3 | 639.5 |
| g11 | 362,797,056 | −0.493839 | −45.986387 | 1,088.9 | 928.8 |
| g12 | 2,176,782,336 | −0.117778 | −65.805097 | 1,571.8 | 1,342.7 |

The [full table](forecasts.json) gives both roots, expected branch draws and gamma factors. The exact mathematics uses discrete uniform choices. The [g9 numerical sampler](../canonical/README.md) implements Dirichlet and multinomial choices with floating-point routines and independent root streams. Only the marginal signed contrast law is required for these means. A new coupling would be needed to reproduce correlations across roots or sizes. No claim follows for untreated geometry or propagation.

## Checks

The [calculation](project.py) evaluates gamma products with mpmath at 60 and 90 decimal digits and requires agreement at displayed precision. It checks direct products through g6, raw g3 counts and all six g9 targets. [Tests](test_project.py) enumerate 32,935 small paths of lengths one through four and check all three gamma recurrences at g9–g12. [Receipt](receipt.json).

From B under the original one-thread settings, run

```bash
python complexity/project.py
python -m pytest -q complexity/test_project.py
(cd complexity && sha256sum -c SHA256SUMS)
```
