# Material time — universality of material time

Proposed work · 2026-12-17 · SPECIAL-THEORY-OF-OBJECTIVITY

## Question and baseline

Do processes with different internal mechanisms accumulate the same fraction of their rest-frame evolution along a shared trajectory? Begin with the [existing plan](plan.md) and [moving calorimeter](moving-calorimeter.md). This proposal adds no completed leaf, empirical anomaly or change of theory.

For an ideal local clock in flat spacetime, dτ/dt = sqrt(1 − v²/c²) in the named inertial lab. The speed is relative to that lab. No electron needs a sensor for absolute speed. Integrate along the measured path for varying speed. Model gravity, signal propagation, acceleration-induced disturbances and finite apparatus effects separately. Collision energy does not supply the subsequent speed of every produced particle.

## Two complementary tests

Use positive laboratory rates after instrument and transfer corrections. Convert mean exponential lifetimes to reciprocal rates. Keep partial rates distinct from total decay rates. Compare identical internal preparations across runs.

1. For A and B at settings 1 and 2, form K = (A₂/B₂)/(A₁/B₁). Under a shared time factor and stable local physics K = 1. In log order (A₁,B₁,A₂,B₂), use w = (−1,+1,+1,−1). Then log K = w·log R and its variance is wᵀΣw for the log-rate covariance Σ. Preserve shared systematics. Use a count likelihood where log-rate errors are poorly approximated.
2. Independently estimate the trajectory and rest rate. For constant speed compare γR_lab/R_rest with one. Document all Lorentz assumptions in the reconstruction. A shared speed-dependent factor cancels from K, so K alone cannot select the Lorentz law.

**Synthetic check.** Rates (10,20,8,16) give K = 1. Replacing 8 by 8.08 gives 1.01. Multiplying both second-setting rates by 0.9 leaves K unchanged. A missing cell makes this estimator unavailable.

## Work sequence and exit conditions

| Stage | Output required before advancing the claim |
| --- | --- |
| R00 | Inventory E6–E6d, E10, O6 and D1/D5 assumptions. Separate stationary isolation, boundary stresses and self-gravity. |
| R01 | One row per source, run, channel and setting. Capture locator, species, state, charge, observable, units, frame, path, boost method, exposure, raw/corrected flag, uncertainty, covariance group and exclusions. |
| R02 | Reconstruct pion and muon lifetime tests separately. Track independence of rest estimates. |
| R03 | Audit hydrogen-like Pm/Pr. D1-085 has one nominal boost. Leave K missing pending a second pair. |
| R04 | Derive the composite response or label it conditional. Distinguish total mass, binding, transition energy and stress. |
| R05–R06 | Recover blinded synthetic common and differential injections. Measure false positives, interval coverage and power with drift and correlated noise. |
| R07 | Screen electronic versus vibrational transitions, Sr/Sr₂ and HD⁺. Document trapping and velocity matching before treating any pair as eligible. |
| R08 | Hold mechanism fixed while varying isotope, then vary mechanism within one carrier. Test sensitivity to composition separately from size. |
| R09 | Review anomalies with correction history and independent replications. Preserve negative results. |
| R10 | Freeze sample, exclusions, equivalence margin, multiplicity rule and power target before unblinding. Require an independent reproduction. |
| R11 | Test thermal or chemical kinetics under controlled temperature, dose, pressure and transport. Biological age requires a validated endpoint and a separate environmental model. |
| R12 | Publish estimates, uncertainty, exclusions and missing cells. Distinguish equivalence within the frozen margin, insufficient precision and a replicated discrepancy. |

Run R04–R09 in parallel with data acquisition where independent. A failed data gate blocks empirical inference. It need not block synthetic controls. Do not infer universal agreement from a non-significant difference.

## Ownership

- [objectivity](https://github.com/clickbytes/objectivity/blob/main/docs/material-time.md) covers finite intervals and proper time.
- [time-matters](https://github.com/clickbytes/time-matters/blob/main/docs/material-time.md) covers the two-speed ion audit.
- [time-matters-paradox-studies](https://github.com/clickbytes/time-matters-paradox-studies/blob/main/docs/material-time.md) covers the anomaly review.
- [mass-confusion](https://github.com/clickbytes/mass-confusion/blob/main/docs/material-time.md) covers composition and binding controls.
- [SIRA](https://github.com/clickbytes/SIRA/blob/main/docs/material-time.md) covers static identifiability.
- [HARMONY](https://github.com/clickbytes/HARMONY/blob/main/docs/material-time.md) covers the R-TIME injection study.
- [ASAP](https://github.com/clickbytes/ASAP/blob/main/docs/material-time.md) covers population clock controls.
- [DFID](https://github.com/clickbytes/DFID/blob/main/docs/material-time.md) covers light-cone timing controls.
- [SEED-G](https://github.com/clickbytes/SEED-G/blob/main/docs/material-time.md) covers clock dependency tracing.
- [AVED](https://github.com/clickbytes/AVED/blob/main/docs/material-time.md) covers the UV model boundary.
- [SEED](https://github.com/clickbytes/SEED/blob/master/docs/material-time.md) covers dimensionless clock sensitivities.
- [dessert](https://github.com/clickbytes/dessert/blob/main/docs/material-time.md) covers threshold matching controls.
- [quasars](https://github.com/clickbytes/quasars/blob/main/docs/material-time.md) covers source variability controls.
- [MATTER](https://github.com/clickbytes/MATTER/blob/main/docs/material-time.md) covers frame and event invariance.
- [BABE](https://github.com/clickbytes/BABE/blob/main/docs/material-time.md) covers nuclear clock transport.

## Starting points

- [D1-085 and original ion tables](https://github.com/clickbytes/time-matters/blob/main/directions/d1-duration/stored-ion-rates/README.md) and [D1-092](https://github.com/clickbytes/time-matters/blob/main/directions/d1-duration/stored-ion-rates/pion-muon.md).
- [Sr₂ clock characterization](https://arxiv.org/abs/2209.10864) motivates a molecular channel. Its uncertainty alone cannot establish a two-speed bound.
- [Frequency ratios and boost tests](https://arxiv.org/abs/1306.1571) and [Lorentz violation tables](https://arxiv.org/abs/0801.0287) provide comparison targets. Translate conventions and coefficients before comparing limits.

## 2026-12-17 exploratory research checkpoint

The following artifacts are research results with frozen toy protocols, not promoted evidence or accepted claims.

- [Primary-source and data-availability screen](material-time/evidence-screen.md) — nuclear, molecular, electronic, macroscopic apparatus and anomaly candidates.
- [Differential rate protocol](material-time/pilot-protocol.md), [results](material-time/pilot-results.md), [script](material-time/pilot.py), [JSON](material-time/results.json) — 40/40 synthetic checks, drift identifiability and covariance.
- [Branching protocol](material-time/branching-protocol.md), [results](material-time/branching-results.md), [script](material-time/branching.py), [JSON](material-time/branching-results.json) — same-parent contrast and selection counterexample.
- [Collider protocol and procurement gate](material-time/collider-protocol.md), [results](material-time/collider-results.md), [script](material-time/collider.py), [JSON](material-time/collider-results.json) — LHCb open-data route and truncated flight length demonstration.
- [Mechanism, scale and clock design](material-time/scale-and-clock-design.md) — quantum preparation, finite extent, same-ion interleaving, SEED sensitivity and thermal feasibility.

Priority next steps: acquire matched boost/channel data; establish event-level collider selection and control samples; independently reproduce simulations; contact nuclear/optical clock laboratories about matched-trajectory ratios. The data gate remains closed for a new empirical universality bound. No claim has been promoted.

### Follow-up: kaon literature tension and NA62 thesis

[Source screen and scale analysis](material-time/kaon-anomaly-screen.md), [deterministic code](material-time/kaon_acceptance.py), [JSON](material-time/kaon-acceptance.json). An exploratory 2024 thesis fit using CERN NA62 data returned a candidate lifetime lower than stopped kaons in one selected window; it is not a completed collaboration lifetime measurement. The fit-window instability and a small hypothetical residual efficiency slope motivate a specific acceptance-validation agenda. This is now a priority data procurement lead alongside LHCb.

### Additional particle data and local-agent work packet

[Particle-scale data and archival DELPHI path](material-time/particle-scale-data.md) screens tau, neutral kaon, hyperon and neutron lifetime comparisons. It identifies recorded LEP1/LEP2 DST datasets and an official reproducible software environment, and specifies T01–T05 local work before any boost-inference claim. No binary data have been acquired.

### Molecular beam extension

[Molecular internal lifetimes](material-time/molecular-beams.md) records independent OH⁻ rotational population experiments at 10 and 60 keV, quantifies their insufficient boost leverage, and specifies a same-ring multi-energy design. No new empirical bound.

## Cross-repository checkpoint MT-2026-12-18

[Cross-repository maintenance and verified receipts](material-time-maintenance.md) · [machine-readable register](material-time-register.json). Local updates and scope decisions are tracked separately from evidence; this is the distribution checkpoint for the previous exploratory results, not a new experiment or a change to the proof tree.

## 2026-12-18 continuation: laboratory data acquired and reanalysed

[Summary and reproducibility instructions](material-time/hour-data-audit/readout.md): Xe-124 RDDS summary-table reproduction (one upstream decay length, not two velocities independently measured), Th-229 solid-state clock figure-source data (actual download, frequency fits reproduced and lifetime sensitivity retained), and CERN LHCb D0 educational ROOT sample (actual download, checksum, schema and fixed selection diagnostic). All three outputs reproduced identically in one environment. The LHCb file has 91,583 candidate entries despite metadata 53,948; only four populated branches. No new empirical universality claim; full collider boost/selection gate remains closed.

### R09/R10 geometry and prospective design — 2026-12-18

[Follow-up readout](material-time/hour-data-audit/followup.md): ALICE educational V0 corpus (287 event directories, 346 records; repeated records and absent primary vertices) allows reconstruction proxies but not an unbiased transport exponent. Synthetic independent two-speed Xe-124 RDDS design establishes the calibration/counting gate. Molecular Sr2 clock and quantum proper-time literature are prospective bridges, not detected anomalies. No accepted claim promoted.

### R11/R12: quantum-clock baseline and differential molecular/nuclear/electronic transport design

[Bridge readout](material-time/hour-data-audit/bridge-clock-readout.md): free composite mass-energy dispersion generates the leading SR internal phase without absolute-speed sensing; a two-momentum superposition demonstrates coherence versus mean phase. Weak-field east/west transport arithmetic and nuisance-rank checks provide conditional feasibility targets, not a flight-ready clock or new empirical bound. Updated 2026 nuclear/molecular and multispecies clock literature included.

### Distribution checkpoint MT-2026-12-18-R2

[Updated maintenance register](material-time-maintenance.md) and [machine-readable register](material-time-register.json): 21 verified merged documentation updates and eight issue receipts (formal local incorporation pending). Source remains pinned to the R2 evidence snapshot; historical R1 retained.


### MT-2026-12-18-R3 — geometry, acceptance and independently measured velocity

[Extended empirical audit R13–R21](material-time/hour-data-audit/geometry-extended-readout.md): 5,250 educational LHCb events (175 files), acceptance-model sensitivity and synthetic false-rejection tests, independent ion-ring speed metrology, competing risks and covariant alternative parameterization. No new accepted departure from special relativity. Educational data are not calibrated precision samples.
