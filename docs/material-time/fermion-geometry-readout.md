# MIDDLEGROUND MG06 screen — free fermions favor a bottleneck competitor

2026-12-19 · COMPUTED, with byte-identical same-environment replay. [Frozen protocol](fermion-geometry-protocol.md) · [Code](fermion_geometry.py) · [All results](fermion-geometry-results.json). STO parent revision `f958ecc3deb1ab7de682359d01733fb88bff01ce`. This is a fixed-family screening experiment using supplied graphs. Dynamic selection of geometries, physical clock and Lorentz emergence remain OPEN.

## Decision

**REFUTED within the preregistered comparison:** the hopping matter trace does not consistently favor the extended cubic honeycomb torus over its compact and bottleneck controls. It wins 84 of 120 directional comparisons and fails the all-comparisons criterion. A chain of cubic 18-vertex blocks wins against the extended control at every preregistered nontrivial screening temperature β=.5,1,2,4, in both the grand canonical and exact fixed-particle-number ensemble and at all three sizes. The input action F is identically zero throughout the cubic fixtures. The result remains a comparison of specified representatives and cannot estimate their full graph-family occupations.

**COMPUTED:** all nine conditioned random graph controls have lower hopping trace per vertex than the extended control at these screening points. Therefore the matter sector can discourage the sampled disordered graphs while still preferring a geometrically unwanted competitor. The exact zero-temperature energy ranking crosses the finite-temperature ranking at larger N. No further temperatures were selected after observing this.

## Model and controls

Every cubic fixture has N=2L² vertices, L=6,12,18, with fixed degree three, connectedness, no triangles, no four-cycles and bipartiteness independently checked. The sets are extended periodic L×L honeycomb, compact 3×(L²/3) honeycomb, a cyclic sequence of N/18 blocks with shifts 0,1,3 on 9+9 vertices, and three independently seeded simple connected square-free random bipartite cubic graphs. Their shortest cycles may differ in number at length six. No geometric axes enter the fermion hopping operator; the supplied control graphs do have known geometric construction. The random matching/rejection process needed between 57 and 3,309 attempts across all nine fixtures, below the frozen 10,000 cap.

The hopping spectrum ε=-λ(A) yields log Z_GC=Σ log(1+exp(-βε)); μ=0, exact average half filling by bipartite spectral symmetry. The fixed N/2 particle trace is the coefficient of u^(N/2) in ∏(1+u exp(-βε)), evaluated by a stable log-domain dynamic program. These calculations are exact finite-dimensional spectral formulas subject to floating-point rounding; no spin or graph Monte Carlo approximation enters either matter trace. The model conserves particle number; no extra gauge field, interactions or physical time calibration is supplied.

## Results

The table is log Z_GC/N minus the extended value at the same N and β. A positive entry favors the competitor (higher log trace, lower dimensionless free energy at fixed temperature). Random rows give the arithmetic mean across the three fixed fixtures, not a population-wide free-energy estimate. The exact canonical results follow the same directional ranking at all shown points.

| N | Competitor | β=.5 | β=1 | β=2 | β=4 |
|---:|---|---:|---:|---:|---:|
|72|compact axis|+0.000007|+0.000152|−0.000075|−0.010985|
|72|block ring|+0.000017|+0.000459|+0.003373|+0.005058|
|72|random mean|−0.000017|−0.000590|−0.008995|−0.050735|
|288|compact axis|+0.000007|+0.000152|−0.000054|−0.011679|
|288|block ring|+0.000017|+0.000459|+0.003394|+0.004361|
|288|random mean|−0.000023|−0.000772|−0.010805|−0.057956|
|648|compact axis|+0.000007|+0.000152|−0.000054|−0.011678|
|648|block ring|+0.000017|+0.000459|+0.003394|+0.004361|
|648|random mean|−0.000024|−0.000795|−0.011059|−0.059089|

Grand canonical and canonical directional results give 72/72 extended wins against random controls, 12/24 against compact axis, 0/24 against block ring. At β=4 and N=648 the block excess remains +0.004203 per vertex for the fixed-particle-number trace. The fixed-size spectra also give ground energies per vertex:

| N | Extended | Compact axis | Block ring |
|---:|---:|---:|---:|
|72|−0.781484|−0.776500|−0.785271|
|288|−0.786548|−0.778776|−0.786155|
|648|−0.787074|−0.778898|−0.786180|

The ground-state ranking between extended and block changes with N while the finite-temperature ranking is stable on the frozen grid. The sign of this sampled ground-energy difference can eventually dominate the log trace divided by β for fixed N as β→∞. This conclusion concerns these fixtures and finite N; a low-temperature crossover study would require a separately preregistered grid and finite-size analysis before drawing a conclusion. The β grid here was left unchanged.

## High-temperature mechanism check

**DERIVED:** for bounded degree, the first noncommon terms in log Z_GC at high temperature are closed-walk counts. Expansion through sixth order yields

```
log Z_GC = N log 2 + β² tr A² / 8 − β⁴ tr A⁴ / 192 + β⁶ tr A⁶ / 2880 + O(N β⁸).
```

On each cubic girth≥6 fixture independently enumerated simple six-cycles satisfy tr A²=3N, tr A⁴=15N and tr A⁶=87N+12C6. Across all fixtures the largest absolute discrepancy from these integer identities is 3.64e−11, with the frozen tolerance 1e−6. Thus first difference in this expansion is β⁶ C6/240. For extended, compact-axis and block-ring controls C6/N=.5,2/3,8/9 respectively at every N. The difference in local hexagon abundance already predicts the sign of the first preference. The maximum absolute expansion remainder per vertex at β=.01,.025,.05,.1 is respectively 1.97e−16,3.06e−15,7.58e−13,1.93e−10. The last three are consistent with the leading eighth-order error over this grid, without fitting a coefficient. Matching F is insufficient to match the first matter-sensitive motif. It is not justified to attribute the full finite-temperature preference to C6 alone, since longer walks also change the trace.

## Supplied geometry diagnostics

| N | Fixture | Diameter | Mean distance | Normalized L gap | Spectral plateau (octaves) | Plateau median d_s |
|---:|---|---:|---:|---:|---:|---:|
|72|extended|8|4.704|.11808|0|—|
|72|compact-axis|12|6.310|.03023|.125|2.085|
|72|block ring|14|6.698|.01521|.25|2.057|
|288|extended|16|9.352|.03023|1.875|2.179|
|288|compact-axis|48|24.139|.00190|.75|2.113|
|288|block ring|50|24.570|.00106|.625|2.067|
|648|extended|24|14.012|.01349|3|2.142|
|648|compact-axis|108|54.108|.00038|1.875|1.009|
|648|block ring|110|54.546|.00021|.875|1.130|

Only the supplied extended N=648 control has a two-octave plateau under the frozen diagnostic. A long diameter alone would favor the block ring or compact-axis graph, whose mean ball volumes at r=16 for N=648 are 94.89 and 99, versus 409 for the extended graph. Spectral-sweep conductance at N=648 is .0514 extended, .0062 compact and .0031 block, so slow modes may reflect bottlenecks. The sweep is an upper bound on global conductance, dependent on the chosen numerical Fiedler direction. The normalized lowest-eigenspace projector inverse participation ratio times N is near one for these homogeneous or repeated block structures; the random graphs have values 1.90–3.14 across the grid. This diagnostic can detect certain localization patterns but not infer a dimension on its own. All random fixtures have zero plateau duration; their diameters 12–13 at largest size distinguish the short-distance competitor. All eigenvalues, shortest-path summaries and return diagnostics are retained in JSON. No heat-kernel time has physical time units.

## Cospectral negative control

The rook and Shrikhande graphs independently built from their adjacency definitions have identical adjacency spectra within 2.22e−15, and their maximum log trace discrepancies are 5.68e−14 in both ensembles across all β. Their triangle counts are both 32, so triangle count does not discriminate them (the protocol mentioned it as a candidate diagnostic). The maximum clique sizes are 4 and 3, confirming nonisomorphism. **DERIVED:** any free-fermion trace of the specified adjacency Hamiltonian is blind to such isospectral differences, even when particle number is fixed. The negative control is degree six and was not included in the cubic directional count.

## Entropy and limitations

The Gibbs weight on a fixed graph can be computed without ambiguity between the tested ensembles; neither its labeled multiplicity nor the entropy of compatible graph families is known from these fixtures. Treating three conditioned random samples as the partition function of random graphs, or equal weighting of the six fixture labels as the physical graph measure, would be incorrect. The earlier entropy obstruction ([MG03](mg-literature-2026-12-19.md)) also applies to a free-fermion sector at fixed temperature since each site's local occupation is binary and the hopping Hamiltonian has norm bounded by 3N for cubic graphs. The experiment provides no full-ensemble geometry selection or evidence of Lorentz invariance. The independent graph state and matter sector must be coupled dynamically to test emergence, and the absence of triangles and squares in this comparison does not fix the entire local graph distribution.

**Next action:** retain the negative gate. If pursuing this hopping mechanism, independently freeze a comparison controlling six-cycle density and a low-temperature grid around the finite-N energy/trace competition. The latter must account for the zero-temperature and large-N limit order. Alternatively proceed with a rule that changes coherent graph kinetics; inherited entropy, local-motif preference and cospectral degeneracies are mandatory controls. The larger geometry emergence gate is still OPEN.

## Reproduction and integrity

Two calculations completed in 4.68s and 4.73s (wall), Python 3.13.5, NumPy 2.2.4, SciPy 1.15.3, one BLAS thread. Both output files are byte-identical. An initial attempt to invoke `/usr/bin/time` failed because that utility was absent; the calculation was then timed via the shell built-in. The protocol and model were unchanged. From this directory:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 300 python fermion_geometry.py > /tmp/fermion-replay.json
cmp /tmp/fermion-replay.json fermion-geometry-results.json
sha256sum fermion-geometry-protocol.md fermion_geometry.py fermion-geometry-results.json
```

- Frozen protocol SHA-256 `1208989ba57459705887e3636b9f2d6d325ce50b023a4d9213bbe23e30dc376d` (recorded before implementation and embedded in result).
- Code SHA-256 `3ed51be08aed0936aa331f024fcf71c8a23c25341ef29fd77e7b41d9b046d1cf`.
- Result SHA-256 `b02a62f9567cae4325bf535eed217272f6159da9b766344fd578aab9bf3214a8`.

All geometric structure checks, numerical eigen residual checks, β=0 normalization, half filling, spectral-moment identities and cospectral trace tolerances passed; the geometry preference test failed on its frozen scientific criterion. The two replays share the implementation, so they do not constitute independent replication.
