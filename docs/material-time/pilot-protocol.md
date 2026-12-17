# R05–R06 exploratory numerical pilot — frozen protocol

2026-12-17. This is a bounded synthetic test of the proposed double ratio in [material time](../material-time.md). No experimental data are used for inference. No physical law or registry entry changes. The model tests identifiability and uncertainty propagation, not a new time law.

## Design

Let y = log(A1,B1,A2,B2) and w = (-1,+1,+1,-1). Simulate y = (log 10,log 20,log 8,log 16) + independent Gaussian errors of SD s, independent setting-wide Gaussian gain errors of SD 5s, and optionally a differential calibration offset on A2. Inject a shared log rate change of 0.02 on both A2 and B2 or a differential change of 0.01 on A2. Compare the correct standard deviation 2s against a naive calculation that counts shared gain as independent (2*sqrt(26)*s).

For s in {0.0005,0.001,0.0025,0.005,0.01} and each case (null, common, differential, null with unmodelled A2 drift of 0.01), generate 100,000 trials with NumPy PCG64 seed 20261217; use the same noise draws within each s for controlled comparisons. Report the two-sided rejection rate at |w·y| > 1.959963984540054*SD, 95% coverage of the injected physical differential shift, and mean contrast. Truth for the drift case is zero. Compare to analytical normal rejection probability. Accept numerical agreement within 0.005 absolute rejection rate and coverage for every case; report any failures. Gain cancellation is an exact algebraic check. In addition show that the drift column and physical signal column coincide, and that adding an independent calibration observation of the drift restores matrix rank under this model. Use finite differences only for checks.

## Scope

Normal log-rate errors are an intentionally controlled synthetic approximation, with known covariance. Real exponential lifetimes need a count/exposure likelihood, selection, time-varying paths, independent rest data and shared calibration budget. No inference about biology, composition dependence, or preferred frames follows. Do not equate failure to reject with equivalence. Retain all cases and report the commands, versions and code. Stop after the predeclared grid and rank checks. An independent reproduction remains a separate task.
