# Independent E5 estimator calibration review

**Scope:** review of synthetic calibration outputs only. No campaign, pilot, confirmation, blind or family51/52 outcome was opened, and no runtime source was changed.

## Findings

The fixed 32-source × 32-walk design gives 1,024 endpoint paths per replicate. Its main weak point is spectral return (`d_s`) and the return curve. On the synthetic cycle, the Monte Carlo `d_s` RMSE relative to the exact finite-window fit on each replicate's observed mask is 0.0504 (range of replicate error −0.0222 to +0.1198); return-curve relative RMSE has median 0.108 and maximum 0.137, with only 4/8 replicates under 10%. On the synthetic 512² torus, same-mask finite-window `d_s` RMSE is 0.1303 (error range −0.2056 to +0.2438); return-curve relative RMSE has median 0.351 and maximum 0.463, with 0/8 replicates under 10%. The exact finite-window references are 0.98776 for cycle `d_s` and about 1.975–1.976 for torus `d_s` depending on whether the observed mask has 12 or 13 points; comparing stochastic fits only with continuum values would conflate finite-window bias and estimator noise.

At torus `t=512`, exact return probability is 0.0012422. With 1,024 independent endpoint paths this predicts only 1.27 return hits and about 88.6% pointwise relative binomial standard error. Roughly 80,400 independent endpoints would be needed for 10% pointwise relative standard error at that probability, before accounting for source heterogeneity, repeated-time covariance, or whole-curve inference. This is a scale estimate, not a proposed new fixed budget.

The cycle and torus are vertex-transitive, so they do not test source-sampling variance on irregular graphs. The tree is useful as a finite branching negative control, but its dH window has zero points and its d_w window only three; the outputs correctly leave those estimates unresolved. Eight replicates are enough to expose large imprecision, not enough to establish coverage for either the 5% exponent margin or 10% curve margin.

## Estimator options and recommendations

1. **Increase return-path and source precision in a separately calibrated variant.** Benchmark a predeclared grid of larger source counts and walk counts against exact finite return curves. The torus calculation shows why the present 1,024 endpoint budget cannot support a 10% pointwise return tolerance at late times. Keep source-uniform and degree-stationary results separate because they estimate different source measures.
2. **Estimate uncertainty by source and walk clusters.** Each sampled source supplies 32 walks and every trajectory contributes at several times. Pointwise Bernoulli errors omit source-selection variation, while ordinary OLS fit intervals treat correlated time points as regression residuals. Use a hierarchical bootstrap over sampled sources and within-source walks, retaining full trajectories across time; report covariance-aware finite-window slope uncertainty. For stationary starts, resampling degree-weighted source clusters must retain their sampling weights.
3. **Calibrate source measures on irregular synthetic controls.** The current report does not include `stationary_weighted` output despite `scaling.job` emitting it. Add exact finite-graph references for both uniform-source and degree-stationary return/MSD on a heterogeneous graph. Verify source measure, expectation and cluster uncertainty separately. The sparse heat implementation is a useful independent cross-check, but continuous-time heat and discrete-time walk estimates must remain separately named and calibrated.
4. **Freeze windows and separate finite-size bias from Monte Carlo error.** Record the exact finite-reference slope and mask, then compare Monte Carlo fits on that same mask. For deployed graph fits, retain the protocol thresholds and report the resulting mask; do not extend windows after inspecting outcomes. If an observed threshold mask changes by replicate, report the selection and test its bias on controls rather than treating slope variation as pure MC noise.
5. **Keep the preregistered margins unchanged.** Synthetic returns do not resolve `d_s` to 5% or curves to 10% at 32×32. This supports an `INCONCLUSIVE` method-adequacy outcome for those diagnostics under the current estimator. It does not justify widening the margins or changing windows. A new estimator variant needs its own synthetic calibration and a versioned preregistration before it can support H4.
6. **Keep calibration RMSE distinct from H4 transfer.** The synthetic 10% RMSE is measured against same-graph exact curves on reference masks. H4 requires training-only global prefactors and held-out rule transfer over a common range. The present calibration does not establish that transfer criterion.

`scaling._slope` is called with `expected=None`, so successful numerical slopes are labeled `NOT_IDENTIFIABLE`; the report properly explains that this label is not an estimator failure. Treat its OLS standard error as a finite-curve fit diagnostic, not as calibrated Monte Carlo uncertainty.

## Evidence identity

- `scaling.py` SHA256 `aacf161eb1c44f1cf2a88f0f2799c82d5bbb2e6850b1130f4d95203ebae12020`.
- Synthetic driver `e5_stochastic_resolution.py` SHA256 `ab97031fb969f4d705ff92a7b72b5261dfd90338d0588f2c7e808c397dd23433`.
- Synthetic result `e5-stochastic-resolution.json` SHA256 `8b428cc013c361a13251e92f2c5c60bb91d6af858da4f92f28bc5cce442f2bac`.
- Raw replicate table `e5-stochastic-resolution-raw.csv` SHA256 `1da2029d46a1a486745686f41bb8ab331270104ec5d090d095a497ad319ed78b`.
- Source scope is the report's three synthetic fixtures: cycle N=4096, square torus side=512, and binary tree depth=6.
