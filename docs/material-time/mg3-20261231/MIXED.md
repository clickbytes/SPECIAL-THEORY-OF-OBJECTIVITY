# R03H–I · Equal limiting speeds for fields that genuinely mix

[Six-bond protocol](MIXED-PLAN.md) · [splitting protocol](CHIRAL-PLAN.md) · [exact doublets](DOUBLETS.md) · [tilt test](TILT.md) · [removing the exact quota](WALK.md)

## Why three modes survive

Consider a chain of three-component displacements uᵢ with unit inertia. Each bond adds energy (uᵢ₊₁−uᵢ)ᵀKᵢ(uᵢ₊₁−uᵢ)/2 with positive definite Kᵢ. Thus zero energy on a periodic cell requires a constant vector, giving exactly three zero modes. The compliance is Rᵢ=Kᵢ⁻¹. A constant flux j gives differences Rᵢj, so the static stiffness is the inverse of the mean compliance. This argument uses no pairwise commutativity.

Use three cyclic permutations of diag(1,1/4,1/25), and the same three conjugated by the reflection O=I−2vvᵀ/(vᵀv) with v=(1,2,3). Each set sums to 1.29 I, so the mean is rI with r=0.43 for any ordering. The matrices do not commute and their simultaneous commutant has dimension one. There is no single basis of independent local chains. Nevertheless the three long-wave speeds are exactly 10/√43. Replacing the three eigenvalues together by 1,2,6 in both cyclic triads keeps equality and changes the speed to 1/√3. Perturbing just the first entry of the first bond by +0.01 instead gives a mean with eigenvalues r+1/600,r,r. The slowest limiting speed becomes about 1.52204.

## Deriving the first split

Set λ=ω², n=6 and k=θ/n. For nonzero λ the displacement equation and the flux equation are equivalent. With forward difference D, K block diagonal and j=KDu, the equations are D* K D u=λu and D D* j=λRj. Distribute the twist uniformly in the second representation. The scalar spatial matrix L(k) has diagonal 2 and forward entry −exp(ik), with conjugate reverse. The constant spatial component has eigenvalue d(k)=4 sin²(k/2). On its orthogonal complement the inverse at zero is the scalar Green matrix G.

Eliminating the orthogonal component near zero leaves the three-dimensional equation

$$
d(k)I=\lambda r I + \lambda^2 [H + k H_1 + O(k^2+\lambda)]
$$

on the selected mode vector, with

$$
H=\frac1n\sum_{ij}R_iG_{ij}R_j,\qquad
H_1=-\frac1n\sum_{ij}R_i[G L'(0) G]_{ij}R_j.
$$

This notation denotes an eigenvalue equation, not equality on all vectors. The expansion follows from the Schur complement because the complement has a positive spectral gap at zero. For an eigenvalue h of H,

$$
\lambda=\frac{k^2}{r}-k^4\left(\frac1{12r}+\frac{h}{r^3}\right)+O(|k|^5).
$$

For a simple real eigenvector the imaginary antisymmetric correction has zero expectation. In a double eigenspace project H₁ before taking eigenvalues. If they are ±κ, the sorted pair's phase-speed difference divided by the common limiting speed starts with κ|k|³/r². An odd power of |k| for the sorted difference is consistent with reciprocal spectra.

## Census and checks

* [All six-bond classes](mixed.json) were checked at 60 decimal digits by [independent displacement and flux assemblies](mixed.py). The commutant rank and multiplicity tests use exact rational matrices. Of 720 labelled orders, quotienting by rotations and reversals leaves 60 classes. No H is scalar. There are 48 simple and 12 double spectra. The [prefix-sum replay](mixed_replay.py) independently found 19 characteristic polynomials.
* Across all orders represented, the largest eigenvalue disagreement between the two assemblies was below 1.0 × 10⁻⁵⁸ in lattice units. The first optical gap above the three acoustic modes exceeded 1.27 at both twists. On reducing θ from 0.1 to 0.01 the maximum error in the normalized speed correction fell from 0.005827 to 0.000564. It decreased in every class.
* [Projected derivative test](doublets.py) and [readout](doublets.json) give 3 positive splits and 9 zeros among the 12 doublets. The largest error in the normalized cubic speed split at θ=0.001 was below 2.76 × 10⁻⁸. The nine zeros alone would not prove equality. The [full determinant and reflection argument](DOUBLETS.md) establishes the exact pairing for this particular reflection. Its [sensitivity to tilting the orientation](TILT.md) preserves the common limiting speed while removing some of the pairings.

The assembly imposes translation-invariant kinetic energy, an integer lattice and the spatial mixture of bonds. The [orientation walk](WALK.md) replaces balance by a conditional stationary distribution. Neither example derives the microscopic symmetries of matter or relativistic boosts.
