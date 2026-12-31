# R03–04 · Count the branches before comparing speeds

[Plan](PLAN.md) · [code](springs.py) · [data](springs.json)

Three detectors can all observe the same low-frequency slope because two out of three modes have acquired gaps. That mechanism does not make three independent limiting speeds equal. A different construction in [periodic cells](CELLS.md) retains all three gapless modes.

## Relative springs at one site

Let the displacements be real, with unit inertia and spacing. Let D = diag(1,4,25), q = 2 sin(k/2) and L be the positive semidefinite unweighted Laplacian of a graph on the three fields. With g positive the frequency-squared matrix is

$$H(k)=g L+q^2D.$$

This follows from the quadratic sum of kinetic energies, nearest-neighbour gradient energies weighted by D and the within-site differences on the edges of L with stiffness g. Positive inertia and springs give stability. Integrating a linear equation here is unnecessary since the entire normal-mode problem is explicit.

At zero wave number the nullity equals the number of connected components. For the matrix P whose columns are their normalized indicators, the leading acoustic squared speeds are the eigenvalues of PᵀDP. Indeed, the complement is invertible at zero when nonempty. Its coupling to the null space is order q², so eliminating it gives a correction of order q⁴/g to squared frequency at fixed graph and positive g. The approximation is not uniform down to g=0.

| Edges | Graphs | Acoustic branches | Squared speeds as k tends to zero |
|---|---:|---:|---|
| None | 1 | 3 | 1, 4, 25 |
| Only 0–1 | 1 | 2 | 5/2, 25 |
| Only 0–2 | 1 | 2 | 4, 13 |
| Only 1–2 | 1 | 2 | 1, 29/2 |
| Connected | 4 | 1 | 10 |

For connected graphs the acoustic projector tends to the all-ones matrix divided by three. Each individual field therefore has weight 1/3 at this pole. The projector has rank one. Reading its diagonal alone hides that fact. Taking g to zero before taking k to zero restores all three bare speeds.

A distinct bare speed in every sector need not imply distinct projected speeds. D = diag(1,7,4) and edge 0–1 yield 4 and 4, with one mode gapped. Changing that 7 breaks the coincidence. This counterexample does not meet the three-branch criterion.

## Gradient springs

With H = q²(D+gL) there are three acoustic modes. All three speeds agree iff the real symmetric matrix D+gL is proportional to the identity, by orthogonal diagonalization. Any nonzero edge gives an off-diagonal entry. For zero edges D already has unequal entries. For general positive definite inertia M and positive symmetric stiffness S the condition is S = c₀² M by applying the same argument to the mass-normalized matrix. A perturbation of a single bare speed from 1 to 1.01 in the tuned equal case immediately gives a 0.01 speed range. The strict test fails in both families. This says nothing against a symmetry restricting the allowed perturbations or an interacting scale-dependent theory.

## Numerical checks

For each family 8 graphs × 5 strengths × 16 wave numbers = 640 settings. Bit order is (01,02,12). On-site output archives j = 1, 8, 16 and the last high-precision speed, with m denoting log₂ g. Gradient spectra are independent of j after division by q. Phase speed is ω/k, while ω/q removes the known lattice factor. Their limits here agree. For a normalized simple eigenvector u the group speed is sin(k) uᵀDu/ω in the on-site model. Centered differences checked it at j=2,4,6 away from crossings. Degeneracies within the optical sector do not enter the counting criterion.

* Maximum relative discrepancy from the projected acoustic limits at q=2⁻¹⁶, using 65 decimal digits internally, was 4.864 × 10⁻⁶ versus the 0.001 limit. Maximum binary64 versus high-precision difference was 1.109 × 10⁻⁶.
* Maximum absolute group derivative discrepancy was 9.036 × 10⁻⁸. These numbers measure truncation and arithmetic effects in lattice units. They are not physical error bars.

## Why this does not derive Lorentz boosts

Even assuming a common limiting speed c and linear, origin-preserving transformations, preserving the two oriented light rays in 1+1 dimensions allows independent positive scale factors on U=dt−dx/c and V=dt+dx/c. For a continuous rapidity group they have the form exp((1−b)χ) and exp(−(1+b)χ). Their product need not be one. Reflection symmetry of the same calibrated clock law sets b=0 in this family. This recovers the Lorentz form, not a derivation of the extra premise. [EUREKA R389](https://github.com/clickbytes/EUREKA/blob/b4cdeb2f17dfe840bc5a5fd47cd8c532ed4a8801/experiments/R389/NOTES.md) already derives and tests this example. We retain it as an input rather than counting a new result. For the wider Finsler context see [Gibbons, Gomis and Pope](https://arxiv.org/abs/0707.2174). The [earlier STO survey](../fundamental-scale-readout.md) also treats closure of collinear boosts and a velocity-flow model. The present models have an explicit time variable, spacing and rest frame. They provide no microscopic explanation of their own existence.
