# R03J · How sector agreement can appear without balanced counts

[Protocol](WALK-PLAN.md) · [simulation](walk.py) · [summary](walk.txt) · [seeded statistics](walk.jsonl)

Can a local spatial rule lead to three equal acoustic speeds without fixing the proportions in each sample? **Yes, under a specific restriction on how the rule depends on the current state.** Here changing the probabilities of individual rotations need not change the limiting speed. Changing where the chain lingers can split it.

![Distribution of the relative speed spread across four spatial rules](walk.svg)

## The exact part

Use the vector lattice of [R03H](MIXED.md), now with a random sequence of orientations. At link i the compliance is Rᵢ = gᵢ B gᵢᵀ, where B is a fixed positive definite three-by-three matrix. The next orientation is gᵢ₊₁ = gᵢ hᵢ. The independent increments hᵢ are chosen from identity and three right-handed quarter turns about coordinate axes. The group consists of the 24 proper signed permutation matrices. This rule chooses spatial order along the chain, not time evolution of matter.

Each right multiplication permutes the 24 states. Any state-independent mixture is doubly stochastic. When the support generates the group, there is a unique uniform stationary law. Holding makes the kernels used here aperiodic. The finite-state ergodic theorem gives the same limiting occupation fractions from any initial orientation. No quota is imposed on a finite realization.

The limiting mean compliance is the group average. Half-turns cancel the off-diagonal entries and axis permutations equalize the diagonal entries. The trace is fixed, hence

$$
\bar R=\frac{\operatorname{tr}B}{3}I,
\qquad c_1=c_2=c_3=\sqrt{3/\operatorname{tr} B}.
$$

The result holds throughout the positive probability simplex with generating support and for every fixed positive B. The chain is a construction with one unit of inertia per site and a specified spatial group action. Varying the inertia matrix independently would change the test. The uniformity of long-run occupation is derived from the update rule. Its symmetry still comes from the chosen group and the side on which it acts.

For B equal to the reflection-conjugated diag(1,1/4,1/25), all three limiting speeds are 10/√43. Changing the eigenvalues to (1,2,6) gives 1/√3. The proportions of commanded turns may be unequal. The limiting speeds depend on the trace in lattice units and do not determine the physical value of c.

## Two precise ways to break the result

* Keep only identity and x rotations. Only four states are reachable from identity. Rotation around x leaves one axis distinguished. The tested B has a different x component from the mean of the other two. Thus at least two speeds differ.
* Keep all rotations but accept a proposed step at identity only with probability p, counting every rejected step as a link. The other states always accept. The stationary mass is proportional to the reciprocal acceptance probability, since the nontrivial flux out of each state is then uniform. Writing r = tr(B)/3 and h = 1/p−1 gives

$$
\bar R_p = \frac{24r I + h B}{24+h}.
$$

For non-scalar B and any 0<p<1 the anisotropic part is nonzero, even for p arbitrarily close to one. The tested hold has p=1/4. The graph of accessible orientations still connects every state. Equal limiting speeds are robust to biased commands in this family, yet sensitive to orientation-dependent waiting. State dependence need not always break the argument. Any irreducible transition matrix preserving uniform occupation still works.

## What was measured

For each finite sample first form its periodic-cell long-wave limit. Only then take the many-link limit. The calculation does not commute those operations, establish a fixed-frequency propagating state in an infinite random medium, or measure front speed. In particular localization and finite-frequency scattering have not been tested.

The relative speed spread is (maximum minus minimum) divided by mean, computed from the inverse square roots of the three compliance eigenvalues. The mean-square check is for the Frobenius distance from each law's **own** limiting tensor, so this error can become small even if the limiting speed spread stays positive. For a stationary start write Δᵢ = R(i)−E R and let P be the transition matrix. The reference mean squared error for n links is

$$
\frac{n C_0 + 2\sum_{k=1}^{n-1}(n-k) C_k}{n^2},
\quad C_k=\sum_{ij}\pi_i(P^k)_{ij}\operatorname{tr}(\Delta_i^T\Delta_j).
$$

The formula is exact. The code evaluates the centered matrix series in floating point and checks lengths one through five by direct path enumeration. The output stores for each statistic its mean, estimated standard error, and 5th, 50th and 95th percentiles across 1,024 independent chains. Lengths inside one chain are nested. The comparison to the exact finite mean square is confined to the stationary runs. The limits say nothing about physical electrons or clocks.

## Numerical outcome

The eight runs cover 8,192 chains and 536,870,912 link assignments including the first link per chain. The table shows starts at identity. The stationary starts and quantiles are in [walk.txt](walk.txt).

| Rule | Mean spread at 16 | Mean at 65,536 | SE at 65,536 | Exact limiting spread |
|---|---:|---:|---:|---:|
| Equal commands | 0.30109 | 0.004598 | 0.000048 | 0 |
| Skew commands (50/44/5/1 percent) | 0.53313 | 0.011524 | 0.000165 | 0 |
| x subgroup | 0.56182 | 0.478128 | 0.000018 | 0.477344 |
| Hold at identity | 0.80877 | 0.120811 | 0.000274 | 0.120448 |

All eight endpoint checks met the predeclared 0.05 tolerance. The largest absolute deviation in the 28 stationary finite-size mean-square checks was 2.09 estimated standard errors. This is a diagnostic across dependent lengths, not a simultaneous significance test. Agreement in the first two infinite-size limits follows from the proof, not from accepting a null on these data.
