# A passive bridge difference keeps a random amplitude

The signed bridge fraction tends to zero, but its leading amplitude remains random whenever the two g3 graphs disagree about at least one bridge slot. Agreement of many continuation averages with a forecast does not imply a deterministic trajectory.

This is conditional on the [REC05 passive design](../../../../../recovery05/PROTOCOL.md) with common uniform slots, aligned edge arrays and shared births within each root. The [protocol](PROTOCOL.md) was fixed after the B3 mean check, before the variance readout. The calculation reuses the [B3 table](../B3/continuations.csv) and adds no simulation.

## An exact urn for two signed colors

Fix a root. For each slot set d to its long bridge flag minus its short flag. Let P and Q count +1 and −1 slots, D = P−Q and H = P+Q. In this note D denotes a signed count, distinct from the root label. Write m = 216 for the starting edge count and M for the current count. Unselected bridge flags persist. A replacement sends d to the same two lead indices in both arms. Every other child has difference zero, including any new T stem, because both graphs get the same patch. Slot relocation occurs in both arms in the same way. Hence only three transitions are possible.

| Probability | New P | New Q |
|---|---:|---:|
| P/M | P+1 | Q |
| Q/M | P | Q+1 |
| 1−H/M | P | Q |

Each step adds five to M. The probabilities are independent of the untreated birth rule, provided both passive arms use the same birth. Define Aₐ(m,M) as the product of (1+a/j) over j = m,m+5,…,M−5. Dropping its arguments means starting at m. The selected sign has conditional expectation D/M and conditional second moment H/M. Thus

    E[D'] = (1+1/M) E[D]
    E[H'] = (1+1/M) E[H]
    E[(D')²] = (1+2/M) E[D²] + E[H]/M.

Adding the last two equations makes E[D²+H] multiplicative. With D₀,H₀ fixed at g3,

    E[D_M] = A₁ D₀
    Var(D_M) = (A₂−A₁²) D₀² + (A₂−A₁) H₀
    Cov(D_L,D_M) = A₁(L,M) Var(D_L),   m ≤ L ≤ M.

The covariance follows by conditioning on the complete state at L. Divide each axis by its own edge count for bridge-fraction moments. H₀ matters even if D₀ vanishes. When H₀ = 0 the difference stays exactly zero.

## Scaling and randomness

Y_M = D_M/A₁(m,M) is a martingale. Its second moment is bounded by D₀²+H₀ because A₂ ≤ A₁² and the expression subtracts H₀/A₁. Its increments are therefore square summable in expectation by orthogonality. This gives convergence in mean square. For almost sure convergence, choose a subsequence with remaining total increment variances below 2^(−3k). Stopping at the first deviation larger than 2^(−k) bounds the probability of such a deviation by 2^(−k). These bounds are summable, so the sequence is almost surely Cauchy.

If H₀>0 and the signs vary among slots, the first update has positive variance. If every sign is the same nonzero value, the next state also contains zero slots, so the second update has positive conditional variance. Martingale variance never decreases, and mean-square convergence transfers this positive variance to the limit. No claim about its density is needed.

Summing log(1+a/j) shows that Aₐ/M^(a/5) tends to a finite strictly positive constant. Thus M^(4/5) D_M/M has a nondegenerate limit when H₀>0. The unscaled fraction tends to zero almost surely and in mean square. If D₀≠0 the standard deviation and absolute mean of the fraction are both of order M^(−4/5). The ratio of their magnitudes need not shrink. This concerns shared passive interventions only.

## Why the roots cannot simply be treated as independent

The roots share a selected slot but can have different untreated births. Let K be the sum of products of their two current signs in matching positions. Let C₊ and C₋ count initial products +1 and −1. A selected product always passes to the first lead. Its second copy appears only when the two births agree, since T uses index 1 and D uses index 5. Thus each product color count is nondecreasing and its expected growth is at most A₁ times its initial count.

Writing W = E[D_T D_D] gives W' = (1+2/M)W + E[K]/M. The bounds C₊−A₁C₋ ≤ E[K] ≤ A₁C₊−C₋ imply a finite interval for the cross-root covariance. Set F = (A₂−1)/2, G = A₂−A₁ and R = (A₂−A₁²)D_T,₀ D_D,₀. These F and G are the exact solutions for forcing 1/M and A₁/M respectively, started at zero. Then

    R + F C₊ − G C₋ ≤ Cov(D_T,D_D) ≤ R + G C₊ − F C₋.

Across two times each cross-root covariance equals its earlier value multiplied by A₁(L,M), again by conditioning. Divide the sum of the two marginal variances and twice the covariance by four for the paired-root mean. Bounds refer to true moments and do not constrain every finite estimate.

## Precision of the empirical moment check

For nonnegative a,b, the function P^(overline a) Q^(overline b) uses rising factorials. Conditional on the current state its next expectation equals its present value times 1+(a+b)/M. This follows by the two increment ratios when colors are positive. An absent color stays absent, so the polynomial identity extends to zero. Expand powers with x x^(overline k) = x^(overline k+1) − k x^(overline k). The [calculation](moments.py) uses these identities up to order four, without fitting parameters.

For X = D₆ and Y = D₇, put a = A₁(6⁶,6⁷), b = A₂(6⁶,6⁷). The conditional first and second moments of Y at g6 are aX and bX²+(b−a)H₆. This gives μ₂₂ = E[(X−E X)²(Y−E Y)²] by expansion. With n independent repeats and unbiased sample covariance c, the exact variance is

    Var(c) = [μ₂₂ − (n−2) Cov(X,Y)²/(n−1) + Var(X) Var(Y)/(n−1)] / n.

To see this, write c as the mean of (Xᵢ−Xⱼ)(Yᵢ−Yⱼ)/2 over unordered pairs. Its kernel has variance (μ₂₂+Var(X)Var(Y))/2. Two kernels sharing one index have covariance (μ₂₂−Cov(X,Y)²)/4 by conditioning on that index. Disjoint pairs are independent. There are 2(n−2) single-index overlaps per pair. Substitution gives the displayed expression. Taking Y=X gives the variance of a sample variance. The 32 fixed starts have independent continuation streams within each root, so averaging their sample moments divides the sum of these variances by 32².

## Numerical audit

All 128 repeats and 64 archived root starts are retained in the [record](moments.json). Each entry below is the mean of 32 unbiased **within-start** statistics. It uses signed bridge counts before division by edge count. The final column is the exact simulation standard error for this average under the conditional model.

| Root | Statistic | Predicted | Observed | SE |
|---|---|---:|---:|---:|
| T | Var g6 | 112.021 | 111.860 | 2.835 |
| T | Cov g6,g7 | 160.300 | 158.422 | 4.208 |
| T | Var g7 | 265.692 | 262.562 | 6.725 |
| D | Var g6 | 51.405 | 50.845 | 1.534 |
| D | Cov g6,g7 | 73.560 | 73.281 | 2.274 |
| D | Var g7 | 121.835 | 121.680 | 3.635 |

The six average discrepancies have absolute magnitudes below 0.466 SE. Individual starts fluctuate more. The largest single absolute standardized discrepancy was 2.765 for h7 D at g6. These are descriptive diagnostics. No new family of significance tests was run. The paired-root mean g7 within-start variance was 97.003, against a population bound of [96.184, 98.022]. For a full repeat averaging 32 independent histories the corresponding population variance bound is [3.006, 3.063]. Its empirical estimate from 128 repeats was 2.743. The interval bounds the underlying variance and is not an interval for this sample estimate.

For the weighted statistic ΔU the empirical mean within-start variances at g6 and g7 were 8.069 and 18.501 for T, 3.568 and 8.454 for D, and 2.902 and 6.742 for the paired-root mean. The paired-root within-start covariance was 4.131. Variances of whole-repeat means were 0.0781 and 0.1750 for the paired-root statistic. Weight depends on the evolving volumes behind every cut. The P,Q process alone does not determine it. These finite observations imply no asymptotic variance law for U.

## Replay

From B under the [one-thread memory cap](../README.md), run

```bash
python -m pytest -q variance/test_moments.py
python variance/moments.py
```

[Tests](test_moments.py) enumerate tiny urns and two-repeat unbiased covariance estimators exactly by branch weights and check extreme overlap bounds. Both passed. [Receipt](receipt.json).
