# ARC-C1 · Short returns versus slow modes in archived REC05

20 December 2026. Exploratory diagnostic separate from NEXT-96 C5. This
uses existing [REC05](../../../../../recovery05/PROTOCOL.md) data only.
The gap results were already inspected. These return curves have not
been used here to fit or select an analysis. No new histories, releases,
clock generalization or confirmation are implied.

## Question and predictions

Can a common scalar dilation of probe time map local passive returns to
far passive returns? Near the source, expect a factor close to unity.
Predict a heat fit in [0.90,1.10] and normalized test losses below 0.10
for all three processes at each size. A near-unity fit may be
uninformative. Compare against unity and separately fitted clocks.
Independently predict a far/local slow heat ratio above one, with wave
oscillation ratio given by its square root. A common long-mode factor
cannot describe both if the gap differs. This is a mathematical constraint
of these operators. Check how large the observed separation is.

## Locked comparisons

- Read every passive local and passive far archive pair at g3, g4, g5,
  both roots and h=1..32. Use h=1..16 for fitting and h=17..32 for
  scoring only. These groups have already contributed to published gap
  summaries. Do not select or drop pairs. Verify edge hashes, graph
  sizes and common slots. Fail closed on missing values or numerical
  errors. Do not use any production or holdout input.
- For each history draw eight distinct vertex IDs from 0..173 using
  NumPy PCG64 SeedSequence([0x41524343,1,h]) and choice without replacement.
  Share all IDs across roots, arms and sizes. These trace the original
  g3 cohort through growth. They do not sample all later vertices.
- Follow the [C3.1](../C3/clock-plan.json) normalized Laplacian, source,
  walk interpolation, primary wave kappa=1, score ticks 2,4,6,8, factor
  grid j/40 for j=20..80, training loss, identifiability and tie rule.
  Compute source-averaged returns per history, root and tick. Fit a single
  local(alpha t) to far(t) factor per generation on heat training means
  across the eight sources, weighting all 16 histories, both roots and
  four times equally in squared loss. Save factors, all alternatives
  and hashes before scoring. Compare fixed unity and separate factors
  for walk, heat and signed wave displacement. Report signed residuals
  for every test pair and model. This is a return-only diagnostic.
- On the scoring group, report each process's normalized RMSE (RMS
  residual divided by RMS far response), common minus separate and common
  minus unity NRMSE. Probe the independent low-mode mechanism using the
  archived normalized gaps. Heat decay rate is lambda, lazy walk decay
  rate is −log(1−lambda/2), wave angular frequency is sqrt(lambda).
  Report geometric means of paired far/local rate ratios and heat
  minus wave factor differences. The wave comparison uses frequencies
  of modes, not a decay time. Treat training heat fits on a boundary
  or lacking the C3.1 separation as unresolved.
- Shared 20,000 paired block bootstrap draws of 16 scoring histories with
  replacement via PCG64 SeedSequence([0x41524343,2]), retaining roots,
  arms, sizes, sources and ticks together. Report 95% marginal and
  Bonferroni central (1−.05/39) percentile intervals for 13 quantities
  per generation (nine losses or differences and four low-mode summaries).
  Fixed training factors make these conditional intervals. Flag a
  prediction outside the range if the point estimate fails the stated
  bound. Mark interval evidence unresolved when a simultaneous interval
  crosses the bound. Improvement over unity requires the simultaneous
  upper bound on the loss difference below zero. No new p tests.
  A short-time match without improvement is insufficient evidence of
  transferable time. No physical or asymptotic conclusion.

## Efficient return evaluator

For S=I−L, compute source means of the diagonal of T_k(S) by sparse
three-term recurrence on localized source columns. On an eigenvalue
cos(theta) of S, T_k evaluates cos(k theta). The Fourier coefficients
of heat exp(−t+t cos theta) are exp(−t) I_k(t), doubled for k>0.
For wave displacement cos(sqrt(2)t sin(theta/2)), the coefficients
are J_(2k)(sqrt(2)t), doubled for k>0, by the even part of the exponential
series. Evaluate through degree 64 and require agreement with degree 48
within 1e−10 for all grid times. Evaluate lazy walks directly by
sparse multiplication and adjacent-tick interpolation. Compare all
three methods against dense spectral solutions on all C1 fixtures
before use (absolute discrepancy <=1e−10). All arithmetic FP64, one
BLAS thread and 3 GiB VM. Retain the slow-mode ratio separately from
the short-time optimizer. It is never a search-grid constraint.
