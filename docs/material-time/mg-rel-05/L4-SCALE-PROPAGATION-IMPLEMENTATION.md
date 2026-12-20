# L4 E6/E7 implementation report

Date: 2026-12-20. Status: implementation-only exact-control checkpoint; no campaign probe jobs, pilot, confirmation, or blind measurements were run.

## Code and reproduction

Extended `scaling.py` while preserving `job(task,g,tag)` and the existing result path/API. Sparse normalized-L heat and symmetric leapfrog wave operators are available to campaign jobs. Reproduce checks with `pytest -q docs/material-time/mg-rel-05/tests/test_scaling.py` (9 passed) and `python -m py_compile docs/material-time/mg-rel-05/scaling.py` (passed).

SHA-256: `scaling.py` pending final hash; `tests/test_scaling.py` pending final hash; report pending final hash.

## Measure status

- **E6 maximal matching contraction:** implemented, exact deterministic cycle-8 structural control passes.
- **E6 tag correlation length:** blocked; snapshots contain no vertex/edge tag field, only aggregate `D_count`. Base/10 tag names describe graph perturbation, not vertex state.
- **E6 transport change point:** implemented two-segment log-log least-squares with four points per segment and a BIC-like improvement penalty against one segment. Current legacy walk job has six declared probe times; this fit returns unresolved when fewer than eight positive points are present, so denser probe times are needed for campaign use.
- **E6 relaxation:** sparse `eigsh` estimate of the positive normalized-L spectral gap and reciprocal relaxation time. Exact cycle-8 gap control passes. Tiny or failed eigensolves retain explicit unresolved/failed statuses.
- **E6 ancestral birth-gadget grouping:** grouping code remains marked `PROXY_NOT_ANCESTRAL`. Snapshots store graph edges and vertex count, but not vertex-parent links. The runner's in-memory `vertex_birth` is birth time, not an ancestral parent tree. No ancestry evidence is inferred from ID blocks.
- **E7 static heat:** sparse `expm_multiply` normalized heat; K2 uniform-source exact control passes. Source classes are deterministic all-vertex distance-rank means (uniform/central/peripheral). Each class uses its maximum-weight vertex as radius origin, recorded in output. Heat ordinary sum and conserved degree-weighted mass `sqrt(d)·x` are recorded.
- **E7 normalized wave:** sparse symmetric normalized Laplacian and leapfrog steps at κ={0.5,1,2}, dt={0.125,0.0625}; K2 exact structural/numerical smoke control passes. Job output includes fields, graph-distance energy quantiles 50/90/99%, threshold radii and tail fractions at 1e-3/1e-4/1e-5, relative quadratic-energy residuals, and paired dt-halving relative L2 field differences at common probe times.
- **E7 discrete walk:** existing job retains the L3 random-walk return/MSD computation and API. Its existing MSD is based on BFS ball-distance averages rather than endpoint displacement, so it is not a propagation radius result.
- **Thresholds/radii:** implemented as per-field graph-distance energy quantiles, outermost vertex exceeding each absolute field threshold, and energy fraction below threshold. These are endpoint summaries at fixed probe times, not an arrival-time curve or causal front.
- **Growing-graph propagation:** blocked. Snapshots at growth indices preserve vertex IDs but do not encode a probe-time event schedule or an initial field across the full sequence. Operator-jump energy accounting is not implemented.
- **Negative controls:** exact K2 stationary uniform heat and cycle-8 degree-weighted heat conservation/gap controls pass. Central/peripheral source classes produce finite output. Existing cycle, torus and branching-tree geometry controls still pass. No campaign-level negative-control results exist.

No physical units, light-speed, or Lorentz interpretation is supported. Before pilot release, add threshold arrival curves and denser transport probe times; retain tag-correlation and ancestry as blocked until required metadata exists; define growing-graph probe/event semantics if that measure is required. No stochastic campaign jobs were admitted in this checkpoint.
