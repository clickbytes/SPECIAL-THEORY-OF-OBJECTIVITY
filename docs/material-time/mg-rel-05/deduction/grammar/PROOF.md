# What TD substitution forces

2026-12-20. Analytical controls for the [exact motifs](../../../relational_growth_grammar.py)
and [ordered growth](../../mechanisms.py). Start with a single edge.
Each substitution identifies only the two terminals, with four fresh
internal vertices and six unit edges. After t events, N=2+4t, M=1+5t,
cycle rank M−N+1=t. The two original leaves remain leaves. Exactly 2t
vertices have degree two and 2t have degree three because old degrees
are unchanged. These identities survive degree-preserving switches.
The deductions below require connected graphs and no subsequent shocks.

## Bridge inheritance under arbitrary schedules

A bridge has no alternate path between its endpoints after deletion.
Replacing another edge by either connected patch preserves that property
in both directions by expanding or contracting paths. For the selected
edge with bridge bit b, the six child bits in source order are

* T gives (b,b,1,0,0,0).
* D gives (b,0,0,0,0,b).

Only the two terminal leads can inherit bridge status. Each is bypassed
exactly when the old edge was bypassed. T also attaches a triangle by
a stem, always a bridge. All internal cycle edges have a bypass.

Thus **B' = B + b + 1{T}** for the total bridge count. If the old bridge
separated a smaller side of size k, each inherited lead still separates
at least k vertices on either side. Each unaffected bridge has the same
monotonicity. Absolute large cut sizes can persist as their fractions
shrink. No assertion here requires independent tag choices.

For uniform parent slots, writing p_t for the unconditional probability
of T at event t, expectation gives

    E[B_(t+1)] = (1 + 1/M_t) E[B_t] + p_t.

If p_t tends to p then E[B_t/M_t] tends to p/4. Subtract p/4 from the
expected fraction. The new error equals (1−4/(M_t+5)) times the old
error plus (p_t−p)/(M_t+5). Old errors vanish by the divergent harmonic
sum. A tail with |p_t−p| ≤ ε adds at most ε/4 by convexity. This is
a statement about expectations conditional on the limit assumption.
For pure D, E[B_t] grows as Θ(M_t^(1/5)) by taking logarithms of
the product of (1+1/M_i), with summable quadratic remainders.

## Paired replay is a reinforced urn with dilution

Pair two arbitrary connected graphs with the same M and indexed slots.
At each event use the same uniform parent slot, swap-pop ordering and
identical motif in both graphs. Let P count slots that are bridges in A
alone, Q those in B alone, and Z all equal flags. On selecting a P slot
the counts increase by (1,0,4), on Q by (0,1,4), and on Z by (0,0,5).
These probabilities are P/M, Q/M and Z/M. The motif may depend on the
slot because the extra T stem has equal status across the pair. This
generalized Pólya urn requires shared future motifs, as in passive replay.
Condition on the initial graphs, not on a future motif sequence that
could reveal slot selections.

For H=P−Q (signed count difference) or H=P+Q (number of disagreement
slots), E[H' | current information] = (1+1/M)H. Dividing H by the
cumulative product of those deterministic multipliers gives a martingale.
The expected fraction obeys

    E[H_final/M_final | initial] = (H_initial/M_initial)
                                × product_m (m+1)/(m+5).

From 216 initial edges the multiplier is 0.238864 at 1,296 edges and
0.056983 at 7,776 edges. It scales as Θ((M_initial/M_final)^(4/5)).
The signed count alone does not determine the increment law. For example
at H=P−Q=0 one may have P=Q>0 or no disagreement at all. The formula
for signed H cannot be applied to |P−Q|. Active branches may have
different future motif choices and need a separate transition analysis.

## Same bridge flags, different bottlenecks

Use pure T, zero-based slot sequences (0,3,6) and (0,3,8). Both give
N=14, M=16 with exactly the same bridge slots (0,1,2,7,12). The
respective smaller sides in that order are (1,1,3,3,3) and (1,1,3,7,3).
One graph has a half-graph bridge and the other has none. Their
disagreement urn remains identically zero under every passive continuation.
Even full slot-wise bridge flags cannot recover the cut size profile.
For a bridge separating degree volumes a and b, a two-valued test
function gives normalized gap at most 1/a+1/b by the Rayleigh quotient.
This upper bound illustrates why the degree volume of each cut matters.
It need not be tight and does not rank two graphs by itself.

## Synchronous counterexample at fixed degree histogram

In this section **all** existing edges receive the same patch in each
round. The common type may vary across rounds. This is a separate control
class, not an assumption about asynchronous MG5. Write t and d here for
the numbers of T and D rounds with g=t+d. Then

    M=6^g,  L=2^t 4^d,  R=2^t 3^d,

where L is original terminal hop distance and R is original terminal
resistance. Indeed a T has a two-edge path with a pendant triangle
branch at constant potential. A D has two unit terminal leads and two
length-two paths in parallel in between. Expanding one level therefore
multiplies L by 2 or 4 and R by 2 or 3. Equivalently, on the outer motif
every edge is replaced by the identical remaining word. This argument
does not exchange the order of the actual graphs.

The diameter lies between L and 10L. For the upper bound let U be
maximum graph distance from any vertex to either prescribed terminal.
For a nonempty word with tail quantities U', L', travel first to an
endpoint of the tail copy containing the vertex and then along at most
five outer edges. Thus U ≤ U'+5L' ≤ 10L' ≤ 5L by induction from the
single edge. Routing through a common terminal bounds the diameter.

For the symmetric normalized Laplacian, letting λ be the first positive
eigenvalue, the uniform estimate for g≥2 is

    1/(72 M R) ≤ λ ≤ 144/(M R).

To see this, use energy E(f)=Σ_edges (f(u)−f(v))² and degree-weighted
variance V(f)=min_c Σ_v degree(v)(f(v)−c)². The substitution of
sqrt(degree) times f into the normalized Rayleigh quotient gives
λ=min E/V over nonconstant f. The minimum energy for a unit terminal
potential difference is 1/R. This follows by minimizing quadratic energy
over internal vertices, yielding harmonicity and hence the electrical
series and parallel reductions above. In particular every copy of a
tail word satisfies (f(left)−f(right))² ≤ R' E_copy(f).

For any vertex x and prescribed terminal z, prove by induction
|f(x)−f(z)| ≤ 6 sqrt(R E). The initial single edge suffices as base.
Route to an endpoint of x's tail copy at cost at most 6 sqrt(R' E)
by induction. On a simple outer path of at most five edges the total
variation of endpoint values is at most sqrt(5 R' E) by Cauchy–Schwarz
and disjoint edge sets. Since 6+sqrt(5) ≤ 6 sqrt(2) and R≥2R', the
bound follows even when the path revisits the first copy. Setting
c=f(z) yields V ≤ 72 M R E.

For the opposite inequality use the harmonic unit terminal potential.
The two outer leads each drop 1/2 or 1/3 of the total potential.
Following the lead adjacent to each original terminal for two levels
therefore gives two vertex-disjoint descendant copies of M/36 edges
each. Their potentials lie within 1/4 of the respective terminal
values by harmonicity (each interior value is an average of neighbors).
Each copy has degree mass at least 2M/36. Their weighted means are
separated by at least 1/2. For every c the sum of squared deviations of
those two means from c is at least 1/8. Hence V ≥ M/144 and E=1/R,
as required.

In particular, for pure synchronous T the exponent of 1/λ against M is
1+log(2)/log(6), while for pure D it is 1+log(3)/log(6). The respective
diameter exponents are log(2)/log(6) and log(4)/log(6). More generally a
limiting fraction of D rounds interpolates linearly between each pair
of exponents. Schedules with equal limiting fractions can still have
different finite-size corrections. The bounds disprove universal gap
and diameter exponents across **all** homogeneous synchronous schedules,
even at identical degree counts. They do not prove a specific ball-volume
dimension, spectral dimension, walk dimension, scaling function, or
anything about unrestricted mixed asynchronous schedules.

## Reproduction

[Deterministic verifier](verify.py) · [outputs](results.json) ·
[hashes](SHA256SUMS). From this directory use one thread.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
sha256sum -c SHA256SUMS
python verify.py
```

The verifier checks 554 transitions through three events, including
the two bottleneck examples, and enumerates one-step paired transitions
after deliberately reindexing one graph to create both disagreement
colors. It uses direct edge deletion and exact rational dilution factors.
For all 30 synchronous words through g4 (N≤1,038), it also checks
distances, grounded linear solves and direct small dense spectra against
the inequalities. Floating-point details can vary. These checks are
finite controls and add no random histories or physical observations.
