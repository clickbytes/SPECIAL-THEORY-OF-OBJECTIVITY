# MIDDLEGROUND MG06 follow-up — low-temperature reversal in the free fermion trace

2026-12-19 · DERIVED / COMPUTED, with byte-identical same-environment replay. [Frozen protocol](fermion-thermodynamic-protocol.md) · [Code](fermion_thermodynamic.py) · [Results and complete quadrature ladder](fermion-thermodynamic-results.json). STO parent revision `f958ecc3deb1ab7de682359d01733fb88bff01ce`. Parent [finite fixture hopping test](fermion-geometry-readout.md), whose directional gate remains REFUTED. No claim of full ensemble geometry selection.

## Decision

The supplied extended two-dimensional honeycomb has lower free-fermion ground energy per vertex than both supplied compact-axis and bottleneck-ring families in their respective thermodynamic limits. **COMPUTED:** the block ring still wins at the original β=.5,1,2,4, but at newly preregistered β=8,16,32,64,128 the extended honeycomb wins against both alternatives by a resolved margin in the tested quadrature. Numerical crossover brackets for these fixed-family free-energy densities are β∈[6.5,6.515625] (block) and [1.9375,2] (compact). This is a genuine distinction between finite-temperature and ground-state rankings of the specified graph families. A preferred matter contribution at low temperature cannot by itself compensate for the all-graph entropy obstruction. The mechanism selecting an extended graph phase remains OPEN.

## Bloch derivation and finite-density equivalence

**DERIVED:** the prior three periodic graph constructions admit exact Bloch reduction. For honeycomb,

```
φ(kx,ky)=1+exp(−i kx)+exp(−i ky)
A(k)=[[0,φ],[φ*,0]], ε±=∓|φ|.
```

For extended L×L both Fourier grids become continuous in [0,2π). For the compact family retain the three transverse values kx=2πj/3 and integrate ky over the circle. For the block ring the original 9+9 shifts 0,1,3 define C_ij=1 whenever (j−i) mod9 belongs to {0,1,3}; only C_00 is replaced by exp(iq), corresponding to the A(0)–B(0) connection to the next unit. The Hermitian adjacency block [[0,C],[C†,0]] has eigenvalues ±s_j(q), j=1,…,9, the singular values of C. This incorporates the explicit inter-block edge rather than a dispersion approximation. Choice of sign of q just reverses the integration direction.

For all three families let ⟨·⟩ be uniform average over the allowed momentum and positive-half-band indices, including zero singular values. A paired single-particle eigenenergy ±s contributes 2 log(2 cosh(βs/2)) to log Z at μ=0. Thus the exact limiting intensive quantities are

```
ℓ(β)=lim log Z_GC/N=⟨log(2 cosh(βs/2))⟩,
f(β)=−ℓ(β)/β  (β>0),
e0=−⟨s⟩/2.
```

The limits exist mathematically via Riemann sums because the finite Bloch matrices are continuous and bounded, and singular values and the trace integrands are continuous. Quadrature numerical errors are assessed by two grids and their successive resolutions below. The averages are over the exact graph-specific bands, not an externally assumed continuum dispersion.

**DERIVED, canonical/GC equivalence for these traces:** in the grand canonical free gas the single-particle occupation numbers are independent Bernoulli variables. For a paired energy ±s the occupation probabilities p and 1−p sum to one. The total occupation X of this pair, centered by one, has P(X=−1)=P(X=1)=a=p(1−p)≤1/4 and P(X=0)=1−2a. Its characteristic function is 1−2a+2a cos θ, nonnegative for all θ. This includes degenerate zero modes whose probabilities are p=1/2, by assigning each pair of zero modes to the ± list. For N/2 pairs the centered total characteristic function remains nonnegative and real. Fourier inversion gives for integer m

```
P(N_particles=N/2+m) = (1/2π)∫_{−π}^π χ(θ) cos(mθ) dθ ≤ P(N_particles=N/2).
```

The central probability is therefore a mode among N+1 possible occupations and is at least 1/(N+1). The canonical partition function at fixed N/2 equals the grand canonical partition function times this central probability at μ=0. Consequently,

```
0 ≤ log Z_GC − log Z_can ≤ log(N+1).
```

The bound holds uniformly in β for paired finite spectra at half filling. In the thermodynamic limit the difference per vertex vanishes, and at fixed positive β the free-energy densities coincide. At β→∞ the canonical half-filling ground energy is the sum of all negative energies with any remaining particles placed into the zero modes; this agrees with the μ=0 grand canonical ground energy. Ground-state degeneracy can differ between the ensembles but cannot spoil the intensive energy result. More general non-bipartite/interacting systems need a separate equivalence argument. This is a conditional mathematical derivation based on exact noninteracting occupations, not a statistical assumption.

## Numerical verification

Nine comparisons with the parent finite graphs (three sizes × three deterministic families) use their exact momentum grids. All adjacency-to-Bloch spectrum, log trace, and ground-energy tests passed ≤1e−8; the largest absolute discrepancy over any of these quantities was 9.10e−13. This validates the Fourier block formulas against the independent dense finite matrices in [parent results](fermion-geometry-results.json), computed in an earlier calculation.

Extended resolution 96,192,384,768,1536 per axis. Compact long axis and block momentum resolutions 128,256,512,1024,2048,4096. Both periodic grids and the simultaneous half-step shifted grids were evaluated. All frozen convergence gates (absolute difference ≤1e−6 final vs previous unshifted and final shift vs unshifted) passed, including ground energy. The largest finite β log trace difference over all families and grid comparisons required by the gate was 3.56e−14. Ground-energy grid differences are larger due to potential nonanalytic behavior at band zeros:

| Family | e0 | Final vs penultimate | Final shifted vs unshifted |
|---|---:|---:|---:|
| Extended honeycomb | −0.7872986184 | 2.55e−9 | 4.25e−10 |
| Compact-axis honeycomb | −0.7789279918 | 2.09e−8 | 1.05e−8 |
| Block ring | −0.7861818152 | 0 | 1.12e−16 |

The displayed constants are dimensionless per-vertex energies in the fixed convention t=1. The ground energy gap per vertex between block and extended is +0.0011168032, between compact and extended +0.0083706266. These are resolved relative to the declared grid-consistency margin; there is no certified interval arithmetic integration bound.

## Temperature dependence

The table is the difference of limiting log traces per vertex ℓ_competitor−ℓ_extended. Positive favors the competitor at fixed β. A magnitude ≤1e−6 is explicitly unresolved for directional preference, even if the quadrature itself converges. The canonical thermodynamic log density has the same differences by the preceding inequality.

| β | Compact-axis delta | Block-ring delta |
|---:|---:|---:|
|0|0 (analytic)|0 (analytic)|
|.25|+0.000000152 (unresolved)|+0.000000359 (unresolved)|
|.5|+0.000007060|+0.000017431|
|1|+0.000151835|+0.000458715|
|2|−0.000053746|+0.003393725|
|4|−0.011678462|+0.004360924|
|8|−0.050432798|−0.002535954|
|16|−0.124315304|−0.014030554|
|32|−0.262728881|−0.033938701|
|64|−0.533074241|−0.070910242|
|128|−1.070097801|−0.142876320|

**COMPUTED:** the refined block crossover numerical bracket is [6.5,6.515625], endpoint differences +1.39023e−5 and −1.38387e−5. Bisection stopped at midpoint 6.5078125, difference 2.87929e−8, inside the diagnostic unresolved band. For compact the bracket is [1.9375,2], endpoint differences +5.12939e−5 and −5.37463e−5, stopped at midpoint 1.96875 with difference 9.363998e−7. The brackets are based on final numerical grids and the preregistered sign procedure; multiple crossings outside or inside these brackets are not excluded. They characterize a fixed family trace crossover, not a thermodynamic phase transition of a dynamical graph ensemble.

The finite fixture screen's conclusion is preserved: at every original β∈{.5,1,2,4} the block ring beats the extended fixture. The new fixed-family thermodynamic calculations retain that preference at the original β and establish a reversal at lower temperatures on the new grid. In expectation, extensive matter energy can discriminate certain families, but one still must account for the relative count of available graph configurations and their graph Hamiltonian. For the labeled graph space with all connected cubic graphs, the earlier [hyperfinite entropy bound](hyperfinite-entropy-bound.md) excludes finite-temperature occupation of the uniformly decomposable geometries at fixed β and extensive energy width, even if those graphs have a slightly lower matter free energy per vertex. A graph-regularized ensemble, explicit preparation, variable temperature/couplings, or another independent mechanism would require its own assumptions and tests.

## Independent review of reversible-preparation entropy constraint

I independently checked [relational-state-entropy-bound.md](relational-state-entropy-bound.md) within its stated assumptions. The min-entropy bound follows from spectral norm preservation and rank, and the Ky Fan statement sharpens it. The relative-entropy bound follows by the binary projection, and the finite reservoir conclusion by additive initial entropy deficit and unchanged target rank fraction; the same-diagonal coherent-state control and its convex mixture formula are algebraically valid. The scope condition that the accessible graph basis includes the counted states and uses the stated rank fractions remains essential. Edge cases f_n=0 imply p=0 immediately, and f_n=1 makes the quotient bound vacuous (these cases were implicit in the asymptotically vanishing f_n family). No correction to the nontrivial result is required. This review is a symbolic verification, not a new experiment or a claim that the specified physical initial state is established.

## Reproduction

Both runs completed in 3.63s and 3.44s (wall), byte-identical, Python 3.13.5, NumPy 2.2.4, SciPy 1.15.3. From this directory:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 300 python fermion_thermodynamic.py > /tmp/fermion-thermodynamic-replay.json
cmp /tmp/fermion-thermodynamic-replay.json fermion-thermodynamic-results.json
sha256sum fermion-thermodynamic-protocol.md fermion_thermodynamic.py fermion-thermodynamic-results.json
```

- Frozen protocol SHA-256 `aa8831ee9c119f257345bee36e68f794f4d744fdbae9d8061487438f85fb0178`, recorded before code and calculation.
- Code SHA-256 `6dcb01aebfe25dc2921853364510a624dd4fb9ea05f5e3978e954ab6b1ca5f0a`.
- Results SHA-256 `2f744a683af41059d100bfe4dfd7bb93cc8fb0e633c4907bf5662d2a84338864`.
- Parent fixture results SHA-256 `b02a62f9567cae4325bf535eed217272f6159da9b766344fd578aab9bf3214a8`.

All predeclared numerical validation and convergence gates passed. The two executions test reproducibility of the same solver. The finite dense fixture versus Bloch validation uses distinct calculations. The thermodynamic integral numerical estimates do not establish a physical continuum, dimension generation or eigenmode Lorentz symmetry. Next experiment should use the energetic preference solely as a candidate term in explicitly registered dynamic graph model comparisons, independently accounting for state entropy and preparation, while retaining the existing compact/motif and cospectral controls.
