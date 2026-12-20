# E1 full-gate power feasibility before pilot readout

**Evidence status: exact boundary observation and illustrative normal/binomial planning.** The existing [primary power planner](../../pilot_review.py) sizes a directed contrast for positive-sign rejection. The registered [protocol](../../PROTOCOL.md) additionally requires the H2 sample mean to reach .10 in each root. Under a continuous sampling distribution symmetric around the true effect .10, the sample-mean condition alone passes with probability .5. The full H2 gate cannot have larger power at this design point, regardless of n. A nine-tenths power goal for the whole family therefore requires an explicitly distinct alternative above the required sample-mean floor, or a separately justified statistical design. The decision threshold remains .10.

The [prospective diagnostic](PROTOCOL.md), frozen at 9fad67f96a, uses no E1 outcome or held-out data. [Code](gate_power.py), [all 1,512 displayed scenario rows](surface.csv), [selected n and verification](summary.json). Under a normal-population model, the sample mean and sample variance are independent. For H2 the conditional sample-mean threshold is max(.10, t_(1−α) S/√n). Integrating the normal survival probability over the chi-square sample variance gives marginal gate power. H1 uses whole-interval containment in ±.10 at true zero. G1 uses exact binomial probabilities with the strict CP lower-bound condition. Allocation α=.05/12 across the two H2, two H1 and eight G1 components is conservative. The union lower bound and minimum marginal upper bound hold regardless of dependence given valid marginals for the scenario. They are illustrative bounds, not estimates of actual joint pilot power.

## Examples with standard deviations .10

| True H2 effect | True G1 probability per arm | n=99 joint lower bound | n=99 joint upper bound | First n ≥32 hitting lower bound .90 |
|---:|---:|---:|---:|---:|
| .10 | .95 | 0 | .5000 | None ≤4096 |
| .12 | .80 | 0 | .5793 | 262 |
| .12 | .85 | .4683 | .9394 | 130 |
| .12 | .90 | .9478 | .9767 | 83 |
| .15 | .80 | 0 | .5793 | 262 |
| .15 | .85 | .5149 | .9394 | 127 |
| .15 | .90 | .9944 | .9993 | 71 |
| .15 | .95 | .999999 | .9999997 | 43 |

The current namespace proposal reserves at most 99 histories per family without a schema addendum. At n=99 the union lower bound can fail while joint power remains unresolved; where even the upper bound is below .90, no dependence pattern can restore the target under those hypothetical marginal assumptions. With true G1 p=.80 the exact marginal power is .5793 at n=99. Required exact success counts at n=32,64,99 are 29,53,79 respectively under the diagnostic allocation. Discrete binomial gates can produce nonmonotone power as n increases; the first qualifying n is computed directly across the integer range, not by assuming monotonicity.

The table does not select design probabilities, SDs or a final sample size. Every scenario has synthetic inputs. Pilot histories remain the independent units for empirical centered-residual resampling when the full data arrive. The earlier directed p-value power planner remains interpretable for its narrower rejection target. Before confirmation release, estimate power for the full gate under a frozen realistic alternative, preserving both H2 inequalities, H1 equivalence, all eight G1 arms, paired blocks, missing outcomes and Monte Carlo uncertainty. If a credible design exceeds native namespace or compute budget, record the affected decision as underpowered. No held-out task or new threshold was admitted.

## Checks and replay

Independent adaptive scalar quadrature agrees with 512-point quadrature within 2e−5 on four selected cases. A separate 250,000-draw Monte Carlo check for each agrees within .005 for both continuous marginals. Exact CP critical counts match direct enumeration at every displayed n. Direct binomial PMF sums match survival probabilities within 1e−12. The threshold-effect bound is checked at n=32,99,4096. Reproduce in a temporary copy of this directory or compare hashes before and after the same-version run:

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
sha256sum -c SHA256SUMS
python gate_power.py
sha256sum -c SHA256SUMS
```
