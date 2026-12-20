# Independent E7 synthetic propagation review

**Scope:** static synthetic graph controls, scaling tests and source review only. No campaign output, pilot state, confirmation, blind or family51/52 data was opened. No runtime source was changed.

## Protocol coverage

The E7 protocol calls for discrete walks, continuous normalized heat and symmetric normalized waves; source classes; conservation checks; timestep halving and κ variation; quantile radii; threshold detection and tails; front slopes; and separate shortest-path and ancestral-genealogy distances. It also distinguishes static probes from growth-event time and requires operator-jump energy accounting for evolving graphs.

The current static job has useful components: sparse normalized heat, leapfrog waves at κ 0.5/1/2 and dt 0.125/0.0625, heat degree-weighted mass, wave quadratic-energy values, wave energy quantile radii, amplitude threshold radii/tails, and coarse/fine field differences at common times. Existing synthetic tests verify the exact K2 heat solution, a fine-step cycle eigenmode solution, heat degree-weighted mass on a cycle, local energy-density summation, and a basic synthetic heat-arrival censoring helper.

The calibration coverage is still incomplete. There is no E7 synthetic calibration report with expected accuracy/tolerance summaries at the production κ and dt grid. Current tests check many values are finite but do not define an acceptable energy or mass residual, or assert a convergence rate at the production steps. The test that compares wave fields to an exact eigen solution uses dt=0.0005, not the production 0.125/0.0625 pair. `_arrival_curve` is connected to the heat output only; no wave arrival-time curve is emitted or calibrated. Wave threshold radii are snapshots, not first-passage times. No E7 front-slope comparison against 1, 0.5 and free is computed. Static propagation uses shortest-path distance only; E6 ancestry summaries do not provide a per-vertex genealogy distance paired with E7 fronts. Growing-graph dynamics remain blocked at event level; generation-snapshot transfer is not a substitute for the protocol's stated growth-event schedule.

## Capped synthetic control check

I called only `scaling.propagation` on synthetic K2, cycle-16 and star-16 graphs. On K2 with the production κ/dt grid, degree-weighted heat mass drift was below `4e-16`. The exact wave solution's maximum relative field errors at dt 0.125 versus 0.0625 were about `0.00109/0.000273` (κ=.5), `0.00180/0.000450` (κ=1), and `0.00668/0.00165` (κ=2), consistent with second-order field convergence. However, the reported relative energy residuals at those steps were `5.83%/2.88%`, `8.58%/4.33%`, and `12.49%/6.23%`, respectively. Wave degree-weighted mass drift was below `7e-15` in this control, but that invariant is not emitted by `propagation`.

The energy residual deserves a time-alignment review before it is treated as physical conservation error. The solver stores `v=(x_new-x_old)/dt`, a staggered half-step velocity, together with the new-time field `x_new`; it then evaluates `vᵀv + κ xᵀLx` against the initial full-time energy. That mixed-time diagnostic can show a sizeable oscillatory offset even when the field converges accurately. Add either a same-time centered velocity energy or the appropriate discrete leapfrog invariant, retain the current quantity under a clear staggered label, and compare both against exact eigenmodes at the production dt grid.

## Source and distance semantics

`_source_vectors` obtains a deterministic distance-rank score from at most 32 vertex IDs selected by `linspace(0,N−1,...)`; central and peripheral use the score extrema. Its `uniform` source is `sample[0]`, a single deterministic source, not a uniform-source average. On large graphs this can couple the source choice to vertex-ID/birth order. Clarify whether “uniform” means a localized uniformly sampled start or a uniform field. For a localized source estimand, use a frozen seed-based sample independent of ID order, record all selected sources and uncertainty; for an ensemble estimand, aggregate the prescribed source set. Keep shortest-path front distance separate from any genealogy distance.

Heat uses the symmetric normalized Laplacian, so the conserved mass is `sqrt(degree)·field`; ordinary field sum is not conserved on irregular graphs. This weighted heat invariant is recorded and tested. The wave equation has the same zero mode, so `sqrt(degree)·field` should also be checked and reported; it currently is not. For threshold fronts, record right-censored vertices at the last observation time and treat reported sampled-time arrivals as interval-censored between samples. Add corresponding wave arrivals, preserve no-hit counts, and include a synthetic case with no crossings.

## Recommendations

1. Keep all probes static and mark the growth-event E7 component `BLOCKED` until event-level semantics, old-field transfer, newborn zero state, and operator-jump mass/energy checks are implemented under the stated event schedule.
2. Add production-step exact eigenmode tests for every κ and both dt values. Report field error, weighted wave mass drift, time-aligned energy error and coarse/fine convergence ratio with declared numerical tolerances.
3. Add a synthetic path/line front with known shortest-path arrival, a no-hit censored threshold, and an irregular graph where shortest-path and genealogy distances differ. Calibrate both distance outputs without substituting one for the other.
4. Fix and document the `uniform` source semantics and test source selection under vertex relabeling. Report whether central/peripheral ranks use all vertices or a fixed approximation sample.
5. Update the implementation report: its statement that threshold arrival curves are wholly absent is stale because heat arrival summaries now exist, while the wave-arrival and slope gaps remain.

## Evidence identity

- `scaling.py` SHA256 `aacf161eb1c44f1cf2a88f0f2799c82d5bbb2e6850b1130f4d95203ebae12020`.
- `tests/test_scaling.py` SHA256 `fac9863f4bf2ef59289b7046b0644800416d06d602804d0773f3a9d77c0ef1b6`.
- Prior implementation report `L4-SCALE-PROPAGATION-IMPLEMENTATION.md` SHA256 `d81f0d58fbc1059276e7b8ea7a1184812806d73973ed765d861f5ad201033faf`.
- Frozen E7 protocol source `PROTOCOL.md` SHA256 `0d7cedba76dc0d1a3113264c11e76c0e295e5c3a3d4806827694800e146ef1ce`.
