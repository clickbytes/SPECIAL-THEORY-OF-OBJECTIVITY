# MIDDLEGROUND — growth schedule changes an imposed harmonic transport exponent

2026-12-19 · COMPUTED, with byte-identical same-environment replay. [Frozen protocol](grammar-transport-protocol.md) · [Code](grammar_transport.py) · [Results](grammar-transport-results.json). STO parent revision `f958ecc3deb1ab7de682359d01733fb88bff01ce`. Parent [grammar growth](relational-growth-grammar-readout.md) and [growth schedule bounds](relational-growth-grammar-bounds.md). Conditional transport screen only, no MG07 promotion or physical time calibration.

## Decision

The same fixed graph replacement gadget with different growth schedules produces substantially different finite-size scaling under the same imposed harmonic wave equation. The path control reproduces the expected z≈1 proxy. Synchronous diamond D approaches this proxy over the fitted sizes; held-out asynchronous diamond trajectories instead give mean z=1.521±.044 (trajectory SE). Synchronous dangling-cycle T gives z=1.771; its held-out asynchronous trajectories give 2.107±.055. Neither geometry nor wave dynamics was derived here. The numerical results demonstrate dependence of the supplied wave spectrum on the grown graph and update schedule. The negative terminal-exponent gate of the parent geometry study is unchanged. No inference of physical dynamical criticality, common limiting speed, Lorentz symmetry or intrinsic clock follows.

## Model, checks and uncertainty

Use the normalized Laplacian L=I−D^(-1/2)AD^(-1/2) on every supplied graph. The imposed scalar law d²φ/dτ²=−Lφ has modes with dimensionless ω_j=sqrt(λ_j); τ is a parameter of this equation and not an independent physical clock. The measured proxy is z=−slope of log sqrt(λ1) vs log sampled mean graph geodesic distance, using the last three sizes. The first positive global mode is a gap and may be influenced by bottlenecks, some of which are inherited from the graph replacement topology. The scalar propagation rule and graph dimension are not conclusions from this model. In particular a finite low-mode scaling can be tested without defining plane waves, momentum, or a cone.

For both D and T compare the frozen synchronous construction with three fresh asynchronous trajectories (seeds 21,22,23). Also include a standard path at matched vertex counts. All 36 graph cases were evaluated at n=174,1038,6222,37326. Each case used two independent sparse shift-invert starts and 12 Ritz values, an analytical zero vector sqrt(degree)/sqrt(total degree), residual checks, a numerical grouping test for the first positive multiplet, and overlap of subspaces from the independent starts. The largest zero mode residual is 2.74e−16; largest Ritz residual across all computed eigenvalues 2.76e−12, lowest independent-start overlap fraction .9999999999999836, largest absolute gap difference 5.64e−18 (relative max 4.37e−13). The smallest ratio of positive λ1 to the backward error scale of its eigenpair and zero mode is 3.54e6, above the frozen factor100. Every row reports one resolved first positive mode within these numerical tolerances. Independent starts and resolved multiplet boundaries mitigate incomplete eigenvector convergence; this is a numerical test rather than a theorem proving exact degeneracy or excluding every unobserved eigenmode.

The path eigenvalue formula λ_j=1−cos(πj/(n−1)) is established for its normalized Laplacian. For j=1,2 the maximum absolute difference in all path controls is 1.64e−16. The exact mean path distance (n+1)/3 and λ1∼π²/[2(n−1)²] yield limiting z=1 under the imposed harmonic law. Path resistance equals n−1 to reported precision. The sampled-distance fit z=1.0230 passes the frozen tolerance .1; using exact mean distances gives z=1.00052 at these finite sizes.

All mean distances use 32 independently selected source vertices without replacement, not the two extra terminal sources. Source SE is sample standard deviation over source means divided by sqrt(32); omission of finite-population correction is slightly conservative. Fitted OLS slope SE uses only three data points (one residual degree of freedom). The 1000 source-resampling bootstrap estimates uncertainty induced by these 32-source measurements within each size. It does not account for the choice of finite-size law, model, graph ensemble or any physical uncertainty. Across the three held-out growth trajectories, the reported mean and SE describe the slope variation of those trajectories only.

## Conditional harmonic scaling fits (g=4,5,6)

| Graph | Schedule/rep | z proxy | OLS SE | Source-bootstrap 95% interval | Terminal R exponent | Terminal commute exponent |
|---|---|---:|---:|---|---:|---:|
| Path | control |1.0230|.0014|[.9916,1.0522]|1.0230|2.0460|
| Diamond D | sync |1.0650|.0051|[1.0339,1.0967]|.8096|2.1301|
| D | async21 |1.4428|.0459|[1.3656,1.5276]|1.2702|3.4456|
| D | async22 |1.5234|.0094|[1.4494,1.6062]|.6686|2.9295|
| D | async23 |1.5968|.0300|[1.5286,1.6723]|.4735|2.8803|
| Dangling T | sync |1.7707|.0106|[1.6730,1.8725]|.9878|3.5413|
| T | async21 |2.2170|.1562|[2.0121,2.4608]|.3120|4.0077|
| T | async22 |2.0449|.1728|[1.9248,2.1900]|1.0556|4.4616|
| T | async23 |2.0592|.0585|[1.9358,2.2019]|.7996|4.2783|

The resistance and commute exponents use the same three sizes and denominator log sampled mean graph distance; these are finite fits with no separate success thresholds. Terminal commute exponent is not required to equal 2z because the global spectral gap and terminal hitting time probe different properties. The apparent closeness for sync fixtures is a computed finite relation, not a derived identity of these observables in arbitrary graphs. Across both synchronous trajectories the finite λ1 ratios per generation are near 1/(E r) (D≈1/18, T≈1/12), compatible with the supplied hierarchical rules; no all-generation spectral decimation proof is made.

## Largest-size transport and geometry

| Graph | Schedule/rep | λ1 | Sample mean distance | Terminal distance | Terminal R | Terminal commute (million random-walk steps) |
|---|---|---:|---:|---:|---:|---:|
| Path | control |3.54218e−9|12263.07|37325|37325|2786.3113|
| D | sync |2.39161e−7|1297.80|4096|729|68.0244|
| D | async21 |1.52693e−6|151.87|76|46.6654|4.3544|
| D | async22 |2.32751e−6|141.77|100|40.9920|3.8250|
| D | async23 |1.62587e−6|136.19|40|24.5834|2.2939|
| T | sync |9.57067e−7|101.62|64|64|5.9720|
| T | async21 |1.67027e−6|63.39|4|4|.3732|
| T | async22 |2.70938e−6|65.46|9|9|.8398|
| T | async23 |2.84667e−6|62.21|25|25|2.3328|

**ESTABLISHED:** for a finite connected undirected graph with unit conductance on each of its M edges, the expected discrete-step simple-random-walk commute time between two terminals is C=2M R (see Chandra, Raghavan, Ruzzo, Smolensky, Tiwari, [The electrical resistance of a graph captures its commute and cover times](https://homes.cs.washington.edu/~ruzzo/papers/resist.pdf), §2). This is an exact identity for the stipulated Markov walk, not a physical wave transit interval. The table evaluates it using the numerically computed unit-current resistance from the grounded combinatorial Laplacian; the maximum linear solve residual across all cases is 9.10e−13. Dangling subgraphs carry no terminal DC current but contribute to the random-walk volume M and to wave modes. The equality R=terminal distance in the T fixtures contrasts with their very different global gaps relative to the short terminal path. Resistance alone therefore omits trap occupancy, and shortest paths omit the probability of taking detours. The imposed harmonic exponent, random-walk commute count and geometric distance are conceptually and mathematically distinct. Arrays for all four sizes, source samples and full low-spectrum controls are in the result.

## Next decision

These findings leave the graph grammar's emergent geometry gate OPEN. The supplied update schedule changes distance scaling and the resultant imposed scalar spectrum. Choosing a particular harmonic operator and a schedule that returns z≈1 would not independently derive either. Synchronous D's near-one finite z is tied to its hierarchical input, and asynchronous D/T's larger values demonstrate this sensitivity. The next stages must first explain acceptable geometry, then compare independent matter sectors and operationally measured spatial propagation, with a physically justified kinetic law. No shared quantized light cone is inferred from a single global Laplacian gap. Preserve the parent negative terminal-scaling evidence.

## Reproduction

All 36 numerical transport/eigen cases completed under the resource cap, Python 3.13.5, NumPy 2.2.4, SciPy 1.15.3, one BLAS thread. Both executions were byte-identical (6.986s and 6.968s wall). No fit was unavailable. From this directory:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 240 python grammar_transport.py >/tmp/grammar-transport-replay.json
cmp /tmp/grammar-transport-replay.json grammar-transport-results.json
sha256sum grammar-transport-protocol.md grammar_transport.py grammar-transport-results.json
```

- Frozen protocol SHA-256 `4079db06fd42f32acdabb96f01d962ab7a9d919d29c017859c1f8f6e8c8cf4d9`, recorded before implementation and calculation.
- Code SHA-256 `19d4c041e4d04fd26ef5a6ba4f0fb0d42f06c23e696c2dc52e0b977fd1e3cc36`.
- Result SHA-256 `f57d3bb39751c876c775f8d26291e4671c00f98dda6725e9dd99846026abb2a4`.

The two runs check same-implementation repeatability. Independent starts and known path spectra offer numerical controls; independent scientific review remains pending. The use of a shared sparse factorization for the two starts does not independently reproduce the factorization itself.
