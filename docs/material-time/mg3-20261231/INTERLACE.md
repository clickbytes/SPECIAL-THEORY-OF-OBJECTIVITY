# R05H · The sampled values can agree exactly while a logarithm accumulates

[Plan](INTERLACE-PLAN.md) · [First finite-grid result](MESH.md) · [Calculation](interlace.py) · [Output](interlace.json) · [Matching upper order](GRADIENT.md)

Fix one dimension, light and heavy rest energies 1 and 2, the two nets and coverage certificates of R05G. Take $h=1/N$ for even N at least 10. Let $\alpha=10^{-6}$ and use the capped function

$$
w(x)=\alpha h^2\log(1+\min(x,N)^2),\qquad x\ge0.
$$

Use both signs of momentum and velocity. On the nonnegative axis sample momenta at $ih$ from zero through 1. Include velocity zero. For $z=j+1/2$, j a nonnegative integer and $zh\le8/3$, sample velocity $zh/\sqrt{4+(zh)^2}$. These samples cover the velocity interval through 4/5 to within h, since the heavy reference velocity has slope at most 1/2 and the last unused momentum interval is shorter than h.

## Build the branches

For a=1,2 add a correction to $S_a(P)$ with the following prescribed values and vanishing first and second derivatives at the nodes.

| Momentum node | Correction for either branch |
|---|---|
| $ih$ | $w(i)$ |
| $azh/2$ | $w(z)$ |

The second row uses the reference stationary momentum for the particular branch. Within each branch the two types of positive nodes never coincide. Heavy nodes are half-integers in step units, light nodes are quarter or three-quarter offsets. Consecutive nodes have spacing at least h/4. Zero is shared consistently. Extend evenly and take the correction constant beyond the last node.

Interpolate between consecutive nodes by the quintic $10t^3-15t^4+6t^5$ in local coordinate t from zero to one. The second derivative has magnitude below 6. Consecutive prescribed values differ by less than $3\alpha h^2$. Indeed the capped log without the prefactor is 1-Lipschitz. At the second type of node its argument changes from the physical coordinate in step units to at most twice that, at cost at most log 4. Consecutive physical coordinates are within one step. If both are of the second type their arguments are themselves one step apart.

The interpolated curvature is therefore at most $288\alpha$ in magnitude. Both reference curvatures on $|P|\le8/3$ exceed 0.04. Outside the last knot of each branch the correction is constant. Either adding or subtracting this entire construction preserves strict convexity, twice continuous differentiability, rest energy, slope, rest inertia and limiting speed. The speed at P=1 is unchanged. For $|P|=4$ the two speeds are already greater in magnitude than 4/5, which verifies the stationary momentum certificate.

## Why both gaps pass

At fixed sampled momentum the two corrections coincide. For a sampled velocity the stationary momenta stay exactly at their reference nodes because both derivative corrections vanish there. They are unique, so the changes in the two lag minima are equal too. At $P=1/2$ the deviation of each energy is nevertheless

$$
w(N/2)=2\alpha h^2\log(1/h)+O(h^2).
$$

Opposite signs give two indistinguishable records with twice this separation. The model family changes with grid resolution. This is a worst-case lower bound for a permitted sequence of designs. It does not show the same rate for every design, a single nonstandard model at all resolutions or the same ambiguity under a uniform fourth-order prior. Coinciding nodes in other designs can impose incompatible prescriptions.

## Verification

The calculation constructs piecewise Bernstein polynomials directly from the value and derivative constraints for six grids, N from 10 to 2048. It verifies spacing and curvature, then solves for the stationary momentum from the velocity using a bracket unrelated to the knot positions. There were 9,190 positive velocities across the grids, each checked for two branches and both signs. The worst absolute discrepancy of the computed lag shift from the prescribed value was below $7\times10^{-16}$. At N=2048 the deviation at 1/2 was about 90.91% of its leading expression. The exact node argument establishes equality beyond numerical resolution.
