# Collider reanalysis: data gate and toy acceptance pilot

Status: exploratory simulation, no empirical fit. Design recorded before running the toy.

## Open data route

- [LHCb 2014 educational lifetime sample](https://doi.org/10.7483/OPENDATA.LHCb.E7EJ.JUWR): 53,948 candidates, not 53,948 established signal decays. [Exercise documentation](https://opendata.cern.ch/docs/lhcb-masterclass) describes invariant mass, TAU, IP and transverse momentum PT. These documented fields alone cannot reconstruct an independent three-dimensional flight length or total boost. The actual file schema has not been inspected.
- [Event-display sample](https://doi.org/10.7483/OPENDATA.LHCb.6BDP.9K6B): a smaller track-based educational sample; investigate whether production/decay vertices and covariances are retained in machine-readable form.
- [2026 LHCb open-data guide](https://opendata.cern.ch/docs/lhcb-getting-started): on-demand ntuple service for Run 1 and Run 2, covering over 4 PB. This is a more promising route; no request submitted yet.

Request same D0 -> K pi channel, prompt production, fixed year and trigger category. Ask for signal/background candidates, event IDs, primary and secondary vertices with covariance, daughter measured momentum vectors and covariance, charge/PID, magnet polarity, track/vertex resolution and alignment information, all trigger and selection variables, selection metadata, calibration controls, and a matched simulation or other efficiency determination with uncertainties. Ask whether flight geometry and momentum reconstruction can be evaluated before lifetime-dependent constraints. A second species/channel is required for a universality contrast, not for the single-channel boost-law slope.

For a straight flight and usual relativistic momentum convention define u = p/(mc) and L = c u T, where T is the SR-corrected decay time. The hypothesis is whether the conditional distribution of T changes with u, after acceptance and background. This is an analysis conditional on the momentum/energy calibration and dispersion relation; it does not independently establish all of SR. A computed T is not automatically constant: a residual boost dependence can survive the correction. Do not equate collider beam energy with individual candidate speed.

## Preregistered toy

Use dimensionless units with true mean T=1. Generate independent exponential decays with u=2 and u=10, 100,000 generated per setting, 200 replicates, random seed 2026121703. Retain L in [1,8] for both settings. Compare naive sample means to the maximum likelihood fit of a truncated exponential on [1/u,8/u]. Fit each setting independently; derive naive and corrected fractional lifetime contrasts (high/low minus one). Under H0 true mean is 1 in both settings; under H1 high mean is 1.05. Report empirical contrast bias, SD, and convergence. Pass if mean corrected contrast is within 2 Monte Carlo SE plus 0.003 of injected contrast, with >=99% convergence; record naive bias regardless of sign. No claim of independent replication from this simulation.

Real acceptance is multidimensional; a hard interval is only a counterexample and sanity test. If a data gate fails, label inference blocked rather than filling missing cells.