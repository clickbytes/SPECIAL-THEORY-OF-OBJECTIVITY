# N03 exact-residual sparse inertia certificate attempt

20 December 2026. Start after N02 recorded numerical brackets.
This is a distinct, bounded rigorous index check on h201 family50
root0 base at g6 and g7, selected in advance for feasibility, not
a scientific outcome comparison. No g8, no native release and no
held-out data. Preserve N02 numerical evidence independently.

For each exact binary64 threshold t in the N02 first bracket,
construct the exact integer generalized Laplacian B Bᵀ and degree D
from the verified unweighted simple graph. The exact pencil is
A = B Bᵀ − t D, interpreted over rational numbers. The sparse floating
factorization uses MMD_AT_PLUS_A, symmetric mode, equilibration off,
no numerical pivot threshold. Require valid equal row/column
permutations, finite nonzero pivots, finite unit lower triangular L.
Let P be that explicitly checked permutation and d the exact
binary64 diagonal of U. Reconstruct the residual E = P A Pᵀ −
L diag(d) Lᵀ with exact Fraction arithmetic, one sparse row at a time,
using the original integer graph diagonal/offdiagonal and the exact
binary64 factor values. Never construct a dense graph operator.
The exact reconstruction does not assume the computed LU is accurate.

For C=(I−|L−I|)^(-1), the finite nonnegative Neumann series of the
strictly lower triangular |L−I| bounds |L^(-1)| entrywise. Choose a
positive dyadic diagonal R with r_i²|d_i|>=1, explicitly verified by
Fraction arithmetic. Then the congruence by R L^(-1) P transforms
A into R diag(d) R + F with
|F| <= R C |E| Cᵀ R entrywise. Bound its maximum row sum by:

1. Solve z=Cᵀ R 1 with nonnegative triangular recurrences. Each row
   sum is exact Fraction arithmetic on binary64 inputs and previously
   upper-rounded elements. Convert to an upward binary64 bound and
   verify exact Fraction(candidate)>= exact row value.
2. Compute v=|E| z one sparse row at a time, with exact Fraction
   factor product/row residual/weighted sum. Upward-round and verify
   each positive element.
3. Solve y=C v with the same checked upward triangular procedure.
   Compute max_i r_i*y_i exactly as Fractions, giving a rigorous
   upper bound b on ||F||_2 by symmetry and the row-sum bound.

If b<1, every sign of the diagonal R diag(d) R is separated from
zero by at least 1, and Weyl plus Sylvester's law of inertia certify
the negative count of the exact rational pencil. This does not rely
on a numerical pivot-size heuristic, eigenvalue residual or random
action test. Any invalid permutation, non-unit pivot factor, overflow,
subnormal positive rounded bound, nonfinite value, uncertain rounding,
resource error or b>=1 is held. Require IEEE binary64 layout and a
checked nextafter conversion; exact Fraction comparisons make rounding
direction explicit. Exact thresholds certify their own finite graph
bracket, no asymptotic inference.

Exact small controls: K2, path17, cycle24, star32, barbell24 and single D,
thresholds 0,.1,.5,1,1.5,2 and 1±1e-8 times first positive level,
plus both historical D near-pole binary thresholds. Compare each
certified count with independent exact Fraction inertia. Any wrong or
singular certified answer halts the large attempt; holds are retained.

On g6 and g7 root0 base, try first the N02 relative half-width 1e-4.
A bracket requires both endpoint certificates, exactly one negative
below, at least two above. If a valid finite bound simply exceeds
1 at either endpoint, try the fixed wider widths 1e-3 and 1e-2 in
order; no wider or other source selection. A factorization exception,
timeout or resource failure stops that fixture. One process, one BLAS
thread, 3 GiB VM, nice 10, resource admission identical to N02.
Endpoint timeout 180 seconds, total budget to 23:10 CET. Record exact
rational bounds and threshold ratios, runtime, RSS, held reasons,
and remaining measurements. No force-success rule.
