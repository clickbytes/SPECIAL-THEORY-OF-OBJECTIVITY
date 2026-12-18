# MIDDLEGROUND — does relational organization select intrinsic protected modes?
[Protocol](graph-symmetry-protocol.md) · [Results](graph-symmetry-results.json) · [Code](graph_symmetry.py) · companion to [joint graph/matter study](joint-dynamics-readout.md).

A common projected speed for several gapless fields is conditional on a symmetry of the surviving subspace (previous study). Can graph dynamics prefer intrinsic graph symmetries with similar protection? This is a deliberately weaker spatial toy test; not yet field species, propagating cone or a physical Lorentz group.

For all 9,060 connected labeled graphs on 6 vertices and m=6,9,12, quotient under S6 vertex permutations. 38 isomorphism classes (13,20,5). All orbit-stabilizer factors exact; no handpicked automorphism group. For each representative, let E be the eigenspace of the smallest positive combinatorial Laplacian eigenvalue λ1. Its degeneracy d is symmetry-protected (sufficient condition) if d≥2 and the dimension of all real symmetric forms commuting with its induced automorphism representation is 1. This implies any invariant symmetric quadratic perturbation restricted to E is scalar. More generally, under sufficiently small symmetry-preserving perturbations isolated irreducible eigenvalue multiplets retain multiplicity; verify finite perturbations without crossing in this fixture. This is a local-in-spectrum statement about spatial Laplacian modes, not propagation in physical time or a multi-species theory.

Seven protected classes, 360 labeled graphs in total. The group-averaged random edge perturbation kept all seven degeneracies (maximum split 2.67e-15); the unaveraged symmetry-breaking perturbation split them by 1.74e-4 to 2.71e-3 in Laplacian units. Maximum representation residual 2.29e-15. All edge weights positive.

Probability of a protected lowest spatial multiplet, using exact joint graph equilibrium of the previous study, including labeled multiplicities:

| m | uniform b=0 K=0 | b=.25 K=0 | b=.25 K=-1 | b=1 K=0 | b=1 K=-1 |
|---:|---:|---:|---:|---:|---:|
|6|.049180|.022611|.019121|.001015|.000908|
|9|.029323|.029558|.034670|.011576|.006531|
|12|.076923|.172440|.190608|.886201|.894333|

The action and spin coupling **can** favor nontrivial intrinsic protected spatial modes in certain density regimes, but do not uniformly favor them. In particular at low density the motif action strongly suppresses protected low multiplets even though the probability of some nontrivial automorphism approaches 1. Symmetry alone is too weak a criterion. At m=12, the highest-F protected class is K6 minus a perfect matching (octahedral graph), degree 4 with only six vertices and diameter 2. All graphs at m=12 have diameter <=2. Thus apparent symmetry selection may merely select dense compact structures, an explicit caution for the fundamental program. No escape from earlier geometry gate.

Next discriminating control: extend to larger graphs which maintain an extended metric (without preselecting graph axes), and require spectral gaps, delocalized eigenmodes, multiplet symmetry and the spatial scaling relation to survive jointly. Introduce a genuine internal field sector distinct from graph spatial modes; derive low-energy projected kinetic and gradient tensors from an explicit coherent local rule. Do not equate spatial multiplet degeneracy with multiple physical sectors, relativistic covariance or proper time. Repeat JSON byte-identical in the same execution environment. One regression test includes an independent n=4 check.
