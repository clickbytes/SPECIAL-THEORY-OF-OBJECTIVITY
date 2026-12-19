# MG05 follow-up — signed coherent local graph switches

2026-12-19 · COMPUTED in stipulated finite cubic graph families. [Frozen protocol](signed-coherent-protocol.md) · [Code](signed_coherent.py) · [Results](signed-coherent-results.json). The question is whether local interference changes graph-state selection and whether the full labelled ground sector can still be recovered from normalized permutation-invariant orbit states, as in the positive-matrix model.

## 1. Sign, local symmetry and quotient sector

Use the parent graph-only operator H=D_unsigned−A_signed−bF. The unsigned graph adjacency A_U sums every valid path switch with weight one half per orientation. For C use sign (−1)^|N(b)∩N(c)| on the central edge b-c, which is not removed; the rewiring removes a from b and d from c and adds them to the opposite endpoints. Since both proposed new edges must be absent, neither a nor d was a common neighbor before or after, and all other common-neighbor incidences stay fixed. For E use sign −1 if closing edge a-d is present, and +1 otherwise. That edge is untouched. Both local signs are therefore the same for inverse and reverse path orientations. For G use (−1)^(T_old+T_new), the product of graph triangle-parity signs; this is pure diagonal gauge, and the graph-diagonal potential commutes with it. These definitions are invariant under vertex permutations.

Let C_ij sum signed move amplitudes from a representative of orbit i to all labelled graphs in orbit j. In normalized orbit states, A^q_ij=√(m_i/m_j) C_ij, with exact orbit multiplicities m_i. The signed integer relation m_i C_ij=m_j C_ji follows from symmetry and relabeling invariance, independent of sign cancellations. D_unsigned is the original unsigned full row degree, including paths whose signed sums cancel; substituting signed row degrees would define a different model. The numerical quotient operator is real symmetric and gives exactly the restriction to invariant orbit states. Unlike the parent stoquastic operator, it cannot be assumed to contain the full lowest energy. If vertex permutation is a gauge redundancy, the invariant sector may instead be stipulated as the physical Hilbert space; this is an independent physical choice.

## 2. Full labelled sign controls and sector failure

For each sign, count negative unordered full-support edges and unordered edges where signed amplitude magnitude falls below its unsigned value (including exact zero). Test cycle signs on nonzero full-support edges by propagating vertex signs on a spanning forest; an inconsistent edge plus its spanning-tree path witnesses a cycle of product −1. A pure diagonal gauge cannot change edge magnitudes or cycle products.

| n | Sign | Negative edges | Edges with magnitude loss | Sum of amplitude-magnitude losses | Negative cycle? |
|---:|:---:|---:|---:|---:|:---:|
|6|U|0|0|0|No|
|6|C|90|0|0|Yes, length 4|
|6|E|270|0|0|Yes, length 4|
|6|G|0|0|0|No|
|8|U|0|0|0|No|
|8|C|35,280|10,080|20,160|Yes, length 3|
|8|E|45,360|0|0|Yes, length 3|
|8|G|100,800|0|0|No|

Full matrix integer symmetry and exact G=diag(parity) A_U diag(parity) pass. For C and E at n=6 the explicit cycle in lexical labelled graph indices is [2,0,1,4,2]. At n=8 the witness for C is [1,0,2,1], and for E [43,0,52,43]. The machine-readable result supplies each cycle as labelled adjacency masks as well. These are configuration-space cycles and imply neither spacetime flux nor an experimentally measured phase.

Additional post-hoc discrimination between C and E: in the complete n=6 graph basis their edge magnitudes are equal and the product of their signs is cycle balanced, hence they are gauge-equivalent to each other at this particular n, although neither is gauge-equivalent to U. At n=8 their magnitude difference reaches 2 on an edge, and their common nonzero relative-sign support contains a negative triangle [1,0,2,1]. These are genuinely distinct rules at n=8. This supplementary control was not used to select the sign rules or alter the frozen criterion.

At b=0 a useful analytical check (DERIVED from the specified path rule) is the signed Laplacian quadratic form. For each directional transition path γ from state i to j of unsigned weight wγ and sign sγ,

    ψ†(D_unsigned−A_signed)ψ = (1/2) Σ_{i,j,γ} wγ |ψ_i−sγ ψ_j|².

The inverse path has the same sign and weight, so expansion proves nonnegativity exactly. A zero vector of that quadratic form would have to satisfy ψ_i=sγ ψ_j for every path. Opposite signs on two paths with the same endpoints force both amplitudes to vanish; a negative cycle forces the same conclusion at its vertices. On a connected unsigned transition graph, zero propagates to all states. A supplementary `connected_components(raw['U'], directed=False)` test on the full n=6 and n=8 bases gave one component each. Thus the C/E b=0 signed full operators have strictly positive lowest energies at those sizes by finite-dimensional positivity and the explicit frustration witnesses; G and U have zero-energy vectors related by the triangle-parity gauge. This standard quadratic-form argument does not bound the gap in the large-size or b≠0 regime.

### Dense full n=6

The complete labelled basis has 70 states and two invariant graph classes. The dense numerical eigenvalues show **the true full signed ground energy lies below the invariant sector** for both C and E at every frozen b. The discrepancy is large relative to the 1e−8 numerical gate.

| b | E_full − E_invariant, C | E_full − E_invariant, E | Full ground rank C/E | Invariant ground rank C/E |
|---:|---:|---:|---:|---:|
|0|−0.090867381|−0.090867381|5|1|
|.25|−0.437591296|−0.437591296|5|1|
|1|−1.350889359|−1.350889359|5|1|
|4|−3.692544084|−3.692544084|5|1|

The U and pure gauge G controls agree with invariant ground energy to numerical tolerance and have full and invariant rank one. The signed C/E ground projectors are degenerate rank five; the unique invariant-sector ground state therefore does not represent their full ground state. As an additional post-hoc check, the traces of the full ground projector multiplied by vertex permutation operators for a transposition (01), a 3-cycle (012) and the 6-cycle (012345) are (−1,−1,0) to 1e−9 for both signed rules at each b. These nontrivial character values are stable over the frozen grid. We do not assign an irreducible representation label here. This result is an explicit counterexample to extrapolating the previous Perron–Frobenius argument to signed coherent graph dynamics.

### Sparse full n=8

Full numerical basis 19,320 labelled graphs. For b=0 and b=4, four smallest Ritz eigenvalues were requested for each sign, with a generic nonconstant initial vector. Ground energies match the invariant sector to tolerance in all eight comparisons. The code records the residuals and Ritz values; repetitions of degenerate eigenvalues in a sparse solver do not certify the complete rank. A Ritz value below the invariant minimum would suffice as a variational exclusion witness, but numerical equality does not prove that the full ground state is unique or that no missed lower eigenvalue exists. No larger full signed spectrum was attempted. Thus n=8 cannot justify erasing the n=6 sector counterexample or calling n=10–14 invariant results full-ground probabilities.

## 3. Complete invariant sectors through n=14

All four catalogue sizes (5,19,85,509 classes with exact multiplicities from the parent result) were processed. All 64 dense quotient solutions have ground rank one at the stated 1e−8 eigenvalue tolerance. Maximum eigensolver residual is 2.53e−13. Parent U probabilities agree bit-for-bit with the previous compensated L probabilities in these runs; G matches U to 4.44e−16 for graph probabilities and 1.28e−13 for the entire quotient energy spectrum. All exact integer signed-flux checks, signed relabeling checks, and Hermiticity and normalization thresholds pass. The largest full residual is 2.78e−12 in the n=8 sparse controls. The gauge probabilities and spectrum agreement are direct tests of preserving the orbit normalization and full unsigned row degree even when signed terms cancel.

The closing-edge sign E can initially give longer paths, but this increase disappears at n=14. The central-common-neighbor rule C gives shorter average distances than U at every size and b.

| n | Mean distance U at b=0 | C | E | TV(C,U) | TV(E,U) | E top class probability |
|---:|---:|---:|---:|---:|---:|---:|
|8|1.64286|1.61597|1.77462|.24559|.79116|.92160|
|10|1.88889|1.83700|2.02052|.31941|.68281|.50264|
|12|2.09215|2.02143|2.44243|.36068|.97513|.92967|
|14|2.27110|2.18595|2.23650|.38870|.31677|.01481|

At n=14 E also reduces mean diameter, 4.01196 vs 4.10879, and increases mean conductance, .20557 vs .19271, at b=0. The b grid shows the same reversal for every tested potential strength at n=14:

| n | E minus U mean distance, b=0 | b=.25 | b=1 | b=4 |
|---:|---:|---:|---:|---:|
|8|+.131758|+.136334|+.139959|+.035894|
|10|+.131633|+.131085|+.079359|−.019860|
|12|+.350283|+.354610|−.016214|−.030446|
|14|−.034593|−.043949|−.049334|−.051755|

The full graph probability and energy vectors are archived for every frozen cell. At n=14,b=4 both signed distributions are shorter than U, with mean distances C=2.18582, E=2.15616, U=2.20791 and TV differences .16741 and .36649. The n=14 signed quotient sums have 287 (C) and 1,341 (E) entries with reduced magnitude, including diagonal and directional aggregation in the orbit basis. These counts cannot be interpreted as full-basis edge cancellations; for example, E already has many quotient cancellations at n=8 with no full-basis cancellations. At zero temperature the near-purity of one graph class in a small quotient is insufficient as a geometry criterion.

### Supplementary topology diagnostic

Post-hoc inspection of the b=0 E highest-probability classes in the frozen catalogue:

| n | Top probability | Triangles in top graph | Disjoint induced K4 minus edge blocks | Top graph diameter | Top graph conductance | Allowed move degree |
|---:|---:|---:|---:|---:|---:|---:|
|8|.92160|4|2|3|1/6|16|
|10|.50264|4|2|4|1/6|28|
|12|.92967|6|3|4|1/6|24|
|14|.01481|3|0|4|2/9|57|

At n=8 and 12, these are rings of two and three densely connected four-vertex components (each a diamond graph K4 minus one edge). The n=10 highest-probability graph retains two diamonds and two additional vertices. At n=14 the top graph has no induced diamond and the distribution no longer localizes strongly on one class. The evidence suggests local motif locking when graph size permits a compatible tiling, rather than robust extension. This interpretation is a HYPOTHESIS based on the supplementary diagnostic. A planned test would compare sizes admitting and forbidding diamond-ring tilings and matched noncompact controls using an independently frozen discrimination rule. It cannot itself be inferred from larger graph size or diminished conductance. In particular, n=14 is too small to serve as an asymptotic proof, and its sign of change suffices only to reject persistence across the tested four sizes and fixed grid.

The same post-hoc check gives top-orbit diagonal matrix elements H_E(ii)=D_unsigned(i)−A_E(ii) of 8, 18, 12, 44 at n=8,10,12,14, respectively, compared with invariant lowest energies 6.848286, 12.005913, 10.846868, 13.329872 at b=0. At n=8 and 12 these dominant single orbits already yield low variational energies, while the top n=14 orbit is far above the ground energy and the state is distributed over classes. This supports investigating localized kinetic trapping. It does not by itself prove why the selected distributions change with n.

## 4. Decision and handoff

The mechanisms C and E are genuinely beyond a pure gauge transformation of unsigned local switching, as established by full sign-cycle or cancellation controls. Their invariant-sector ground distributions differ substantially and reproduce the expected U/G controls. The explicit n=6 full-sector exclusion is important: signed coherent local dynamics demands a separate physical justification of any permutation gauge projection, or access to nontrivial permutation representation sectors. The n=8 sparse equality cannot justify that assumption globally. This is a new bounded counterexample to relying on the unsigned ground-state argument for a sign-changing rule.

The observed E distance increases at smaller sizes fail the n=14 sensitivity check, while C gives consistently shorter mean distances. The graph-only extension mechanism remains unresolved; the geometry gate stays OPEN. No spacetime metric, physical critical point, clock duration or Lorentz symmetry follows. Propagate only the finite-sector counterexample and signed model sensitivity with their actual scope and retain both sign alternatives in the model genealogy. If further experiments use a physical permutation-invariant state restriction, state this explicitly as an assumption and test it separately from graph geometry.

## 5. Reproduction

Run from the STO `docs/material-time/` directory:

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python signed_coherent.py > signed-coherent-results.json
```

First run completed in approximately 204 s (n=8 full control 6.534 s; n=10 quotient 2.067 s; n=12 quotient 16.301 s; n=14 quotient 178.581 s). Python 3.13.5, NumPy 2.2.4, SciPy 1.15.3, STO base `f958ecc3deb1ab7de682359d01733fb88bff01ce`. Small full n=6 dense and all quotient controls deterministic; n=8 sparse starts from explicit seed 20261219. The parent catalogue [coherent-size-results.json](coherent-size-results.json) SHA256 `e3d1baecadb029b990fea8df6466d99231b277429272939caf7cd261a80e0e05`, [canonicalization code](coherent_size.py) SHA256 `5432fae75bf9afd5e6cd1cd52661aeda5bdd09918b4af732348f526b6d6f1216`.

Frozen protocol SHA256 `042c64a9805d08b542a2ca5acbde445bf00bcf48540df0f3b5a61f9ad537c94f`, implementation SHA256 `3c9324abb50daf48e3bfd487815d69be47e0e3b84c270f809a4a8592795dec94`, result SHA256 `c08ed238ca4d8b0004cb4939974f5666aa42e41ee80be22c480a6f21cc91cb22`. Second complete replay took approximately 200 s and returned byte-identical JSON (`cmp`, matching SHA256). The additional post-hoc controls can be reproduced without altering the frozen main script: invoke `make_operators` on the full sorted n=6 or n=8 graph basis with unit multiplicities and identity canonicalizer, compare `abs(raw['C'])-abs(raw['E'])`, and apply `balance_witness(raw['C'].multiply(raw['E']))`. For permutation traces on n=6, build the full H, diagonalize, form P from eigenvectors within 1e−8 of lowest energy, and sum P_{i,R(i)} over the permutation R induced by `relabel_graph`. For the diamond motif check, enumerate four-element subsets and count those having exactly five induced edges, on the top graph in the inherited catalogue.
