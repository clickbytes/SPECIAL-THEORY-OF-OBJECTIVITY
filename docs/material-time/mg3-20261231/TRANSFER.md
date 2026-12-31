# R06 · A longer swap schedule can be less precise

[Plan](TRANSFER-PLAN.md) · [Simulation](transfer.py) · [Full results](transfer.json) · [Exploratory root isolation](correlation.py) · [Polynomial and intervals](correlation.out)

Two schedules derived in [Time Matters](https://github.com/clickbytes/time-matters/blob/68b246bff08278ac7532a038fac933e3ab6365bf/reviews/mg3-clock/README.md) cancel quadratic and cubic drift, respectively. What happens when the block errors have memory? The answer depends on the exact order of the signs. The longer schedule loses its variance advantage above a lag-one correlation of about **0.7210** in this model. It still rejects a higher polynomial degree. The two designs have different durations at equal cadence.

## Model

Use the published speed signs s and wiring signs d at each length N. Apply weights $w=2s/N$ to the science log ratio or to science minus simultaneous reference. A true high-to-low log-ratio change θ gives response θ. The physical response to the reference is assumed zero. Add speed-linked biases $b_1,b_2$ in science and reference. The two estimator means become $\theta+b_1$ and $\theta+b_1-b_2$, apart from unmodelled leakage. A high-setting multiplicative shift common to both parent rates has log response zero in the ratio.

Gaussian errors have unit marginal variance in each channel, time covariance $R_{ij}=\rho^{|i-j|}$ and cross-channel covariance $R/2$. Consequently both estimators have variance $w^T R w$. The equality depends on the chosen correlation. With cross-covariance aR, paired variance is $2(1-a)w^T Rw$. A noisier reference could be costly. The closed form is

$$
\sigma_N^2=\frac4{N^2}\left(N+2\sum_{k=1}^{N-1}\rho^k\sum_{i=0}^{N-k-1}s_i s_{i+k}\right).
$$

For a fixed Gaussian half-width W the probability of including a proposed value z is $\Phi((z-\mu+W)/\sigma)-\Phi((z-\mu-W)/\sigma)$ at true mean μ. Score coverage at θ and rejection by excluding zero. Compare W equal to 1.96 times the actual SD, 1.96 times the white-noise SD and, for the pair, the actual half-width plus 0.5. Code uses the unrounded 97.5th percentile. The last choice covers any fixed transfer mismatch of magnitude up to 0.5 at least 95% of the time if there is no other leakage.

## What was observed in the synthetic tests

Analytical rates below use θ=0 for false alarms and θ=1 for power with no transfer bias. Units are the log-noise SD of one block.

| N | ρ | SD | Null rejection assuming white | Power, known covariance | Power, bounded transfer |
|---:|---:|---:|---:|---:|---:|
| 16 | −0.6 | 0.48439 | 4.31% | 54.16% | 17.68% |
| 16 | 0 | 0.50000 | 5.00% | 51.60% | 16.85% |
| 16 | 0.8 | 0.31805 | 0.21% | 88.18% | 34.91% |
| 24 | −0.6 | 0.45647 | 7.96% | 59.13% | 19.36% |
| 24 | 0 | 0.40825 | 5.00% | 68.78% | 23.11% |
| 24 | 0.8 | 0.33154 | 1.58% | 85.46% | 32.57% |

Six batches of 50,000 simulated paired sequences used a recursion independent of the variance calculation. Linear deterministic terms were projected separately and added to each projected noise record. All 330 result rows share draws within a batch. All passed. The six maxima of absolute probability errors ranged from 0.00187 to 0.00375 to displayed precision. Standard deviation ratios ranged from 0.9970 to 1.0027. The tolerances were 0.012 and 2%. The cases were known when implementing and scoring. These checks are internal.

* A bias confined to the science channel has precisely the same distribution as a real signal of that size. A shared bias disappears under subtraction. A unit real signal can also disappear if the reference carries an unmatched unit bias. These are exact aliases.
* With transfer error ±0.5, the widened paired interval excludes zero on about 2.5% of null trials analytically. With error 1, outside the budget, the rate becomes 16.85% to 34.91%. The covered class must have external justification.
* The unit cubic control leaks 16/225 at N=16 and zero at N=24. A cold start with unit previous-setting memory leaks −2/N in both. The common shift, symmetric bias, drift and lag terms are separate controls.
* After observing the variance reversal, exact polynomial root isolation gave the unique interior crossover at 0.7209897698127. The variance difference at zero is 1/12 and the interior root is simple. The singular endpoints ±1 are excluded. This comparison holds per sequence at fixed marginal variance. Hardware cost, elapsed time, inferred covariance uncertainty and changing noise spectra would require a separate design.

The next input needed is an independent calibration of what enters the reference before readout switching, plus records long enough to estimate serial correlation. More replicates alone cannot separate an exact alias.
