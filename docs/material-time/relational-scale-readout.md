# MIDDLEGROUND — scale dependence and Lorentz-compatible graph locality

2026-12-18 · Continuation of [STO PR #33](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/pull/33), using its frozen p0=.044 at n0=256. Exploratory mathematical and computational results; no empirical claim, theory promotion, or release.

[Size-rule protocol](relational-scale-growth-protocol.md) · [Size-rule script](relational_scale_growth.py) · [Size-rule data](relational-scale-growth-results.json) · [Link protocol](relational-link-protocol.md) · [Link script](relational_links.py) · [Link data](relational-link-results.json). Both protocols committed before their corresponding computations. Python 3.12.16; NumPy 2.3.5; scripts also import SciPy for special functions and the previous generative helper. Re-run each script in the same directory and compare JSON. Both outputs repeated byte-identically in this environment; this is repeatability, not independent replication.

## 1. Three additional generative order candidates

Previously, a metric-free random forward-edge order with fixed p=.044 matched one global pair statistic at n=256 but failed other metrics. Here no further parameter was fitted. Use p=p0*n0/n (inverse), p=p0*n0/n*ln(n)/ln(n0) (logarithmic), p=p0*sqrt(n0/n) (square-root). For each candidate and size use 60 independent realizations and compare against a shared independently drawn 60-realization permutation reference. The reference has r≈.5, t≈1/6 and normalized height tending to 2. The size-dependent rules specify different finite ensembles, not projectively consistent stochastic histories.

| n | Rule | Pair fraction r | Triple chain t | Height/sqrt(n) | Passing cells |
|---:|---|---:|---:|---:|---:|
|128|inverse|.583926|.198179|1.783971|0/3|
|128|logarithmic|.519634|.142728|1.621926|1/3|
|128|square-root|.416066|.079415|1.377385|0/3|
|512|inverse|.418458|.062499|1.132844|0/3|
|512|logarithmic|.480437|.096527|1.258797|0/3|
|512|square-root|.579853|.176101|1.457671|1/3|
|1024|inverse|.340434|.028978|.828125|0/3|
|1024|logarithmic|.455068|.073864|.998958|0/3|
|1024|square-root|.665576|.271136|1.496354|0/3|
|2048|inverse|.277191|.012986|.622770|0/3|
|2048|logarithmic|.440293|.060559|.828272|0/3|
|2048|square-root|.731023|.368949|1.527277|0/3|

Ref at n=2048: (.501258,.167303,1.859838). Fixed tolerances from protocol, all SE and theoretical pair bounds in JSON. All three size rules fail; shared references introduce correlation, so 34/36 failed cells are not 34 independent experiments. The logarithmic choice is qualitatively closer to the pair statistic than other rules at each size, yet even it fails the other order metrics at large sizes.

## 2. Analytic exclusion of the proposed scale choices for the target pair fraction

Let m=j−i be the label separation. Any directed path from i to j chooses an ordered subset of the m−1 intermediate labels. Sum over path lengths: E[number of paths] = p(1+p)^(m−1). By Markov, P(i precedes j) <= min(1,p(1+p)^(m−1)). The probability of a direct path or any two-hop path is 1−(1−p)(1−p²)^(m−1), a lower bound. Pair fraction expectation weights each gap with 2(n−m)/(n(n−1)). These are finite n bounds, checked numerically in the saved data.

- Fixed p>0: the two-hop lower bound tends to 1 for m proportional to n, hence mean pair fraction tends to 1.
- p=k/n: path upper bound <= k exp(k)/n uniformly, hence mean pair fraction tends to 0.
- p=k log(n)/n: for m/n→δ with δ<1/k, the path upper bound is O(log(n)n^(kδ−1)) -> 0. For k>1, integrating the limiting bound under gap density 2(1−δ) gives limsup E[r] <= (1−1/k)^2. For k<=1 it is zero. At k=2.0313146176 fixed by our earlier calibration, the bound is .2577673811. This cannot approach reference r=.5. The necessary coefficient is k>=3.4142135624, not a sufficient condition for target r or any other observable.
- Square-root p=k/sqrt(n) (additional analytic follow-up after the simulation, not part of the frozen prediction): for any m/n→δ>0, take two disjoint ordered intermediate blocks of length about m/3. The out-neighbors of i in the first block and in-neighbors of j in the second each have binomial mean ~kδ sqrt(n)/3. By concentration their sizes are proportional to sqrt(n) with probability tending to one. The independent edges between those sets have expected count proportional to sqrt(n), so the probability of no connecting edge tends to zero. A three-hop directed path then exists with probability tending to one. Integral over macroscopic gaps gives E[r]→1. This fourth asymptotic statement follows from bounds, not a regression fit.

These limits eliminate matching r=.5 in the asymptotic regimes of the tested particular calibrations, including the square-root and inverse families. They do not prove that no varying coupling, non-Bernoulli rule or quantum sequential growth can pass. In particular known literature on transitive percolation examines adapting couplings to density; our necessary logarithmic bound only restricts one scaling class and coefficient. A successful alternative still must pass higher-order and local interval observables, finite path and clock response, conservation and quantum dynamics.

## 3. Locality trap: expected number of direct causal graph neighbors grows

In a 1+1 Poisson sprinkling, take the origin and a future null rectangle with mean event count λ. A point at fraction (u,w) of its coordinates is linked to the origin precisely when no points lie in its past interval from the origin. Its probability is exp(−λuw). Integration gives

    E[K] = ∫₀¹∫₀¹ λ exp(−λuw) du dw = log(λ) + γ_E + E1(λ).

Equivalently, sorting one null coordinate, links are record lows in the independent second coordinate, and E[K|N]=H_N. Exact permutation enumeration for N=1..6 recovered the harmonic numbers.

| Expected events λ | Simulated future links ± SE | Exact expectation |
|---:|---:|---:|
|10|3.05333 ± .07666|2.87980|
|100|5.15333 ± .10957|5.18239|
|1,000|7.56333 ± .13871|7.48497|
|10,000|9.59000 ± .17216|9.78756|
|100,000|12.28333 ± .19523|12.09014|

300 independent realizations each, one row (λ=10) deviates by about 2.26 SE. Retain the fluctuation; no tuning. Increasing cutoff/mean event count by four decades raises the expectation by roughly nine links. In the infinite future the expectation diverges logarithmically; infinite valency almost surely is known from causal-set theory under the relevant infinite Minkowski sprinkling assumptions. The finite simulation is not an independent proof of almost-sure behavior.

Important for any MIDDLEGROUND implementation: neighboring nodes in a transitive reduction need not be neighboring in a chosen laboratory's spatial coordinate distance. A direct causal link is still causal. The characteristic graph nonlocality does not allow superluminal influence. Restricting to a fixed finite number of nearest spatial nodes can introduce a preferred frame if not specified covariantly; a bounded computational approximation must be checked for symmetry and convergence, not declared to be the underlying physical rule.

## 4. Decision and next research target

The first reconstructed graph (PR #33) supplies Lorentz geometry. The fixed-p and current size-dependent candidates generate graphs without that geometric input, but fail to recover the target order statistics. The conformal-density ambiguity remains exact even for a graph ensemble with the right statistics. These are three distinct gates.

Next candidate should use an explicitly defined generative probability law or quantum measure, demonstrate consistency under allowed relabelings and coarse graining, recover nested interval structure and dimensional observables, then test independent scale calibration and propagating states. Prior HRCM D1-127 local-walk result remains distinct; no attempt to overwrite it. Avoid both an absolute birth clock and a hidden externally supplied geometry. A covariant nonlocal kernel may be worth testing under no-signaling and spectral constraints.

Known starting points: S. Surya (2019), [DOI](https://doi.org/10.1007/s41114-019-0023-1), targeted full-text sections on manifold-like order valency and classical sequential growth read. Rideout–Sorkin continuum-limit work is known through this review; primary work not audited here. No claim of priority or independent empirical verification.

## Scoped maintenance

Earlier merged source: [STO #33](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/pull/33) at 96ad34685aeb94e3211f8dbdd7082f2472ef5733. General Objectivity finite-interval note [PR #14](https://github.com/clickbytes/objectivity/pull/14) merged at ef95fd3c5c77b39fc9dafe9209cf8771ec35e5e2. HRCM [knowledge issue #56](https://github.com/clickbytes/time-matters/issues/56) records next construction and the earlier counterexamples, no accepted claim or release. The scoped five-repository Material Time boundary remains active. No new anomaly or composition-specific result calls for an update to paradox or mass-confusion. Other projects stay read-only.
