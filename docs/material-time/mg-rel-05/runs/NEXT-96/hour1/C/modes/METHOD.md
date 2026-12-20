# What an ordered level and a projector measure

A positive eigenvalue lambda of the symmetric normalized Laplacian
governs heat decay exp(−lambda t) and signed wave oscillation
cos(sqrt(lambda)t) at unit stiffness. If all heat rates scaled by
the same number b, all wave frequencies would scale by sqrt(b).
For b different from one these are two different dilation factors.
Neither formula determines whether a source actually excites a mode.

## Does the gap predict the rest?

The [protocol](PROTOCOL.md) compares geometric mean far/local ratios
at the same ordered index. For k=2 through 8 it divides the k-th ratio
by the first. A ratio of ratios of 0.6 means the factor predicted by
the gap is too large for the k-th mode, even if both factors exceed
one. It says nothing about a particular matched eigenvector. The
first mode is the anchor because the previous [g6 check](../continuation/README.md)
had already measured it. None of the other seven modes enter its choice.

## Are the slow subspaces aligned?

The projection score is the mean squared cosine of principal angles.
Indeed, for two orthonormal bases X and Y, their projection matrices
are XXᵀ and YYᵀ. The trace of the product is the squared Frobenius
norm of XᵀY, the sum of its squared singular values. Thus sign choices,
permutations and arbitrary rotations inside a retained degenerate block
do not change the score. Comparing normalized modes uses the common
vertex IDs and degrees of both arms. We exclude the constant mode since
it is shared automatically. When a rank boundary cuts a numerically
unresolved block, no arbitrary tie-breaking can make the truncated span
canonical. We withhold that rank's paired mean, preserving the input
rows for other ranks and all ordered eigenvalues.

A high overlap can coexist with different rates. A low overlap can
also arise from a change of order or a rotation among nearly degenerate
modes. This is a geometric comparison in the specified vertex coordinates,
not an isomorphism search or a claim that one topology uniquely dictates
the shape of every eigenfunction.

## Numerical checks

The [main solver](solver.py) uses two shift-invert solves and distinct
initial directions. The [independent audit](audit.py) instead iterates
a block of 24 columns for the generalized problem (D−A)v=lambda Dv.
It subtracts the degree-weighted mean and orthogonalizes in the degree
inner product. Multiplication by sqrt(D) brings the resulting basis to
the symmetric coordinates for comparison. The audit checks the largest
squared sine of principal angles, which can detect a single missed
direction even if the average projector overlap remains close to one.
The preflight cycle has exact twofold degeneracies, so rank one must
be withheld while ranks two, four and eight must match.
