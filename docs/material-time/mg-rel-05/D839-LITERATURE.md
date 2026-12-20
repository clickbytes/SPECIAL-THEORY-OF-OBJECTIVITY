# D839-L — Independent literature check

20 December 2026. **Novelty remains open.** This targeted update to the
[earlier review](UNIVERSALITY-LITERATURE-REVIEW.md) checked primary
abstracts, publication records and method documentation. It covers the
mechanism, geometry and gap questions. It is neither an exhaustive priority
search nor a verification of every theorem or all prior E7 references.
The [campaign protocol](PROTOCOL.md) remains unchanged.

## E2 and E3 — What can produce an apparent attractor?

- **Two-colour replacement.** Renlund's [arXiv:1002.3716](https://arxiv.org/abs/1002.3716)
  studies limiting fractions in generalized urns using stochastic
  approximation. This is a closer comparison for uniform parent selection
  with identity copying than a fixed-population voter process. In MG5 the
  parent leaves the active set and six children enter. For identity the
  [conditional drift](mechanisms.py) is
  `6(1−q)[a−(a+b)x]/(M+5)`. For q below one and positive a+b its zero
  is forced by the mutation rates. This mean calculation supplies no
  geometric exponent and no general almost-sure limit theorem. A proof
  would need to check the replacement assumptions including removal,
  random child counts by type and endpoint cases.
- **Asymmetric noise.** Kudtarkar's [Phys. Rev. E 109, 024139](https://doi.org/10.1103/PhysRevE.109.024139)
  analyzes first-passage times with unequal spontaneous switching rates.
  That mechanism can bias outcomes independently of network geometry.
  Compare MG5's identity trajectory with the other kernels at fixed a+b
  and retain absorbing endpoints. The prior first-passage result cannot
  supply the distribution of tags on an expanding edge set.
- **Network dependence.** Carro, Toral and San Miguel's
  [arXiv:1602.06935](https://arxiv.org/abs/1602.06935)
  ([DOI](https://doi.org/10.1038/srep24775)) uses an annealed approximation
  for uncorrelated networks. Basu and Sly's [arXiv:1501.03134](https://arxiv.org/abs/1501.03134)
  couples rewiring and opinion changes on dense random graphs. Neither
  supplies an exchangeability assumption for MG5's bounded-degree
  local growth. In particular, if the two conditional copying flows U and V
  balance, the innovation gate still leaves
  `(1−a)U−(1−b)V = (b−a)U`. Test the paired interventions on identical
  snapshots and repeat under independent growth and age-stratified shuffle.
- **Transition versus crossover.** Peralta et al.
  [arXiv:1803.06861](https://arxiv.org/abs/1803.06861)
  ([DOI](https://doi.org/10.1063/1.5030112)) treat nonlinear collective
  rates exactly for complete coupling and approximately on random networks.
  Llabrés, San Miguel and Toral [arXiv:2505.11358](https://arxiv.org/abs/2505.11358)
  now list a [related publication DOI](https://doi.org/10.1103/6xdk-2cjy).
  Their canonical voter mappings concern specified transition rates,
  symmetry and noise. A shared Binder crossing in a growing graph cannot
  establish that mapping. Retain the analytic memory decay and smooth
  crossover competitors for held-out sizes.

## H4 — How much geometry transfers?

- Hambly and Kumagai's [diamond-lattice study](https://doi.org/10.1007/s00220-009-0981-3)
  concerns the scaling limit of a critical percolation cluster on a
  hierarchical substrate. MG5 would need its own limit construction for
  coupled asynchronous tag and motif growth.
- Hwang et al. [arXiv:1006.4005](https://arxiv.org/abs/1006.4005)
  ([DOI](https://doi.org/10.1103/PhysRevE.82.056110)) analyze return and
  spectral dimension on hierarchical scale-free networks with shortcuts.
  A further comparator is Yakubo, Shimojo and Yamamoto
  [arXiv:2407.16183](https://arxiv.org/abs/2407.16183)
  ([DOI](https://doi.org/10.1103/PhysRevE.110.064318)), where bifractal
  scale-free networks admit distinct local spectral dimensions. MG5 has
  bounded degree, so importing hub asymptotics would be unjustified.
  Keep both uniform and stationary source measures. Examine age and
  degree sensitivity before interpreting a pooled curve as universal.
- Lee [arXiv:2007.06548](https://arxiv.org/abs/2007.06548)
  ([DOI](https://doi.org/10.1007/s00039-023-00654-7)) studies exponent
  identities for unimodular random networks. No corresponding infinite
  limit law, resistance scaling or exponent existence has been established
  here. Estimate the three exponents separately and test the finite-window
  residual `ds − 2 dH/dw` with paired uncertainty. A small residual alone
  cannot establish transfer across grammars or common scaling functions.

## E6 — Numerical method and novelty boundary

The [ARPACK Users' Guide, chapter 3](https://doi.org/10.1137/1.9780898719628.ch3)
and [SciPy eigsh reference](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.linalg.eigsh.html)
describe shift-invert targeting. In normal mode, largest transformed
magnitude orders eigenvalues by proximity to the shift through
`1/(λ−σ)`. For a connected normalized Laplacian and a negative shift,
the first two targets are zero and the gap. This is an established numerical
method. A small residual certifies proximity to *an* eigenvalue without
identifying its rank. The [D839 control](e5-trace-scratch-d839/REVIEW.md)
demonstrates the local indexing failure in the original direct search.
Two shifts check numerical stability but share an implementation.
Retain the independent generalized eigenproblem on small controls and
review null-mode and residual checks before any release. The project's
thresholds and measured speedups are local evidence, outside the scope
of the cited solver documentation.

## Decision

The strongest candidate for a distinct contribution is a successful
out-of-sample transfer test across matched bounded-degree grammars after
separating copy flow, mutation and ancestry. Its empirical outcome and
priority are unresolved. Search further under random graph substitution,
multitype urns with dependent replacements and evolving line graphs
before claiming priority. No hypothesis or universality level changes.
