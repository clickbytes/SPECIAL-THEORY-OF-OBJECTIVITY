# Independent E4 phase-analysis readiness review

**Date:** 2026-12-20
**Evidence class:** Synthetic source and fixture review only. No campaign state files, pilot artifacts, or outcome bundles were opened. No pinned runtime, ledger, protocol, or input file was edited.

## Scope and reproducibility

Reviewed [`PROTOCOL.md`](PROTOCOL.md), [`phase_analysis.py`](phase_analysis.py), [`pilot_geometry_review.py`](pilot_geometry_review.py), [`pilot_geometry_adapter.py`](pilot_geometry_adapter.py), [`scaling.py`](scaling.py), [`identity_root_memory.py`](identity_root_memory.py), and the existing synthetic tests `tests/test_phase_analysis.py`, `tests/test_pilot_geometry_review.py`, and `tests/test_scaling.py`.

Added independent synthetic counterexamples in [`tests/test_e4_phase_readiness_independent.py`](tests/test_e4_phase_readiness_independent.py). Command:

```bash
pytest -q docs/material-time/mg-rel-05/tests/test_e4_phase_readiness_independent.py \
  docs/material-time/mg-rel-05/tests/test_phase_analysis.py \
  docs/material-time/mg-rel-05/tests/test_pilot_geometry_review.py \
  docs/material-time/mg-rel-05/tests/test_scaling.py
```

Result: **39 passed**. One `scipy.optimize.OptimizeWarning` is emitted by the intentionally flat phase-surface control: covariance cannot be estimated for the smooth crossover fit. This is part of the diagnosed no-variation behavior, not a numerical campaign failure.

## Readiness findings

### Finite-size peaks and Binder crossings are not implemented

The protocol requires finite-size peak shifts and crossings before evaluating held-out g7/g8. Current E4 summary functions group root gaps, order means, variance and Binder cumulants by condition and generation. They do not locate pseudocritical peaks across q/epsilon, interpolate crossing points between sizes, compute their finite-size shifts, or return an explicit `NO_CROSSING`/`NO_PEAK` outcome. `pilot_geometry_review._finite_size` fits a scalar `y∞+c/N^β` value with one size held out; it is not a Binder crossing or peak-shift analysis. The separate `phase_analysis.compare_phase_models` compares four fitted surfaces on a held-out size but does not compute those preregistered finite-size observables.

**Concrete test required:** generate a grid of whole-history synthetic observables at sizes `L`, with a known pseudocritical peak `q_peak(L)=q_c+aL^-1/ν` and known Binder curves that cross at `q_c`. Assert recovered peak/crossing shifts and held-out size prediction within specified interpolation tolerance. Add monotone-no-crossing and flat-grid fixtures; both must return explicit unresolved statuses without inventing a crossing or peak. Retain the full bootstrap distribution for crossing locations, including cases with no crossing in the common q window.

### Flat/no-variation controls currently look like successful phase fits

Independent flat-surface control used four sizes `[100,200,400,800]`, nine q points from 0.1 to 0.9, and constant root-gap value 0.25. `phase_analysis.finite_size_fit` returned `COMPUTED` for all three β values with near-zero training and holdout errors. `compare_phase_models` likewise returned `COMPUTED`, and all four model rows had `DESCRIPTIVE_POINT_ERROR_ONLY` with near-zero point error. Its smooth fit emitted the covariance warning. A flat null therefore appears to be exceptionally good finite-size discrimination unless a caller checks variation before interpreting the fit.

Existing zero-variance handling is useful but narrow: `binder(zeros)` and `_tag_geometry_correlation` report unresolved/zero-variance, while a nonzero constant order parameter has Binder value 2/3 and no variance. There is no E4 phase-fit control ensuring that constant observables are reported as `NO_VARIATION` rather than evidence for a finite-size law.

**Concrete test required:** for each q slice, epsilon slice, and observable, feed a constant surface (including `m=0`, nonzero constant `m`, and constant root gap) into the full readout. It should retain the value, report zero between-history variance explicitly, and mark peak/crossing/model discrimination as unresolved. Also test a varying surface with a unique known peak and a near-flat surface where peak location is not identifiable. Keep the descriptive Binder result separate from the phase-fit status.

### Root memory is measured descriptively, but the phase comparison is not yet a controlled root-memory test

Both root initializations are grouped and paired, and `root0-root1` is preserved as a signed gap. This is the right raw pairing unit. `identity_root_memory.py` provides an exact finite-event expectation for the topology-free identity kernel, including absorbing `q=1` and `a+b=0` controls; the independent synthetic test confirms the finite product equals the expected paired-root gap at 0, 1, 7, 43 and 259 events.

However, `compare_phase_models` is not wired to the grouped E4 outputs. Its `analytic_root_memory_product` fit is `a*|2q−1|^p`, with a fitted exponent, and its inputs are only a size × q root-gap matrix. It omits epsilon/gate parameters, exact event counts, initial graph edge count, and the topology-dependent copy contribution. This is a descriptive heuristic, not the exact identity-kernel expectation and not an E4 candidate-kernel prediction. The exact helper covers identity only. The root-gap sign convention must also be handled explicitly: `phase_analysis` emits root0 minus root1, whereas `identity_root_memory` documents root1 minus root0 as positive.

**Concrete tests required:** first, synthetic identity data at multiple `(q,a,b,M0,g)` must match the exact finite product and pass a held-out-generation prediction without refitting. Second, candidate data with injected topology-dependent drift must not be declared explained by the identity control merely because a free exponent fits. Third, reverse the root labels and assert the oriented gap changes sign while the magnitude and paired uncertainty remain unchanged. Preserve both roots and paired histories in every resample.

### Centered spatial correlation and shared ancestry are separate quantities

`scaling._tag_geometry_correlation` computes centered edge-tag correlation at exact line-graph distance, normalized by tag variance. It samples source edges and bounds pairs per distance; zero tag variance is explicitly unresolved. This is a spatial graph-distance measure. It does not condition pairs on event genealogy or common ancestor.

The snapshot schema carries event parent endpoints and birth arrays, and `scaling._ancestry_summary` separately computes sampled vertex genealogy distances from birth-event ancestry. These implementations do not currently produce centered tag correlation versus shared ancestry depth or common ancestor. The new synthetic test supplies identical graph/tag arrays with different genealogy summaries and confirms `phase_analysis.summarize_growth_metadata` returns identical spatial correlations; genealogy is not an input to that function.

**Concrete test required:** construct a small deterministic tree-growth fixture with recorded event parents and tags assigned by a known ancestral split. Compute pairwise centered tag covariance by (a) line-graph distance and (b) genealogy distance/common-ancestor depth. Include a negative control that randomizes tags within the same graph while preserving the graph and ancestry. Assert the two axes remain distinct, each bin reports pair counts, and zero/undersampled bins are censored instead of imputed.

### Held-out size prediction exists only as a point diagnostic

The existing known-correction fixture checks `y=2+3/N` and predicts the largest size after fitting the other three. This verifies basic leakage separation for that scalar case. `compare_phase_models` also excludes one entire size row for its training fits. Both return point errors only; neither supplies whole-history uncertainty, familywise intervals, size-by-size residual checks, or an out-of-range/degenerate fit status. The flat fixture shows that near-zero held-out error alone is not a discriminator.

**Concrete test required:** use synthetic whole-history blocks from (1) exact `1/N^β` correction, (2) smooth crossover with a known held-out size, (3) transition-like peak shift, and (4) constant/no-variation null. Fit only training sizes, bootstrap complete history blocks, and test that the held-out size is untouched by beta/model choice. Require recovery of known prediction uncertainty and a nonzero failure/unresolved status for the flat null. Repeat holding out each size and explicitly mark any model that predicts by extrapolation beyond the training domain.

## Current conclusion

The available code supports descriptive centered order summaries, paired root gaps, Binder values, growth-only spatial tag correlations, and basic scalar held-out corrections. It is not yet ready to make an E4 transition/criticality decision: finite-size peaks and Binder crossings are missing; no-variation surfaces can receive apparently excellent fit scores; the root-memory comparison is not the exact E2 identity control; and shared-ancestry-conditioned correlations are not computed. The existing outputs should remain descriptive until these synthetic controls and explicit unresolved statuses exist. No live result inference is made here.

## Reviewed source and fixture hashes

SHA-256 at review time:

| File | SHA-256 |
| --- | --- |
| `phase_analysis.py` | `51d6d3d9e9a55ab84473f76d8852be13a151f62499e8fb49cff5a515b09ea315` |
| `pilot_geometry_review.py` | `8b08062568d5aa08b3c31192c77685621fb5034f802aee8ef065101b4877316d` |
| `pilot_geometry_adapter.py` | `47933972be56dfeb8ae11a832edbca7c8aa1da3778c09378af4e42be2de9b6f6` |
| `scaling.py` | `aacf161eb1c44f1cf2a88f0f2799c82d5bbb2e6850b1130f4d95203ebae12020` |
| `identity_root_memory.py` | `24bc19312504f1854628b9319cf4b328308f68510c0a74b1d036ade6e424ef57` |
| `PROTOCOL.md` | `0d7cedba76dc0d1a3113264c11e76c0e295e5c3a3d4806827694800e146ef1ce` |
| `tests/test_phase_analysis.py` | `fe71214245c64551a25b58f4e4a5c40d57f8fec9a3f8f9fda1631a147690b472` |
| `tests/test_pilot_geometry_review.py` | `889d6e93e5365936a3a327b298a436e4d92860f35ea2118ef26580a30269acbd` |
| `tests/test_e4_phase_readiness_independent.py` | `55782f92431b1d37314c8cf57630a411c92508447d1967e0abb89957cda9d857` |

**Next unresolved question:** whether preregistered Binder crossings and peak shifts distinguish transition, crossover, and exact root-memory controls on held-out sizes with whole-history uncertainty while preserving the zero-variation and boundary cases.
