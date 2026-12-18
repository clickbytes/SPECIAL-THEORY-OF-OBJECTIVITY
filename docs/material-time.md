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

## Ownership — restricted scope (owner decision, 2026-12-18)

- [SPECIAL-THEORY-OF-OBJECTIVITY](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY) owns the source evidence, protocols, null hypotheses and adjudication.
- [objectivity](https://github.com/clickbytes/objectivity/blob/main/docs/material-time.md) owns finite intervals and proper time.
- [time-matters](https://github.com/clickbytes/time-matters/blob/main/docs/material-time.md) owns the two-speed ion and multi-clock audit.
- [time-matters-paradox-studies](https://github.com/clickbytes/time-matters-paradox-studies/blob/main/docs/material-time.md) owns the anomaly review.
- [mass-confusion](https://github.com/clickbytes/mass-confusion/blob/main/docs/material-time.md) owns composition and binding controls.

These five repositories are the exhaustive write allowlist. Other projects may be cited as read-only sources but must not receive Material Time updates without explicit owner approval. Prior broad distribution was withdrawn; see [scope correction and register](material-time-maintenance.md) and [next work plan](material-time-next.md).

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

[Cross-repository maintenance and verified receipts](material-time-maintenance.md) · [machine-readable register](material-time-register.json). Local updates and scope decisions are tracked separately from evidence. The active register now contains only the four permitted receiving repositories; earlier broad distribution is historical and withdrawn. This is not a new experiment or change to the proof tree.

## 2026-12-18 continuation: laboratory data acquired and reanalysed

[Summary and reproducibility instructions](material-time/hour-data-audit/readout.md): Xe-124 RDDS summary-table reproduction (one upstream decay length, not two velocities independently measured), Th-229 solid-state clock figure-source data (actual download, frequency fits reproduced and lifetime sensitivity retained), and CERN LHCb D0 educational ROOT sample (actual download, checksum, schema and fixed selection diagnostic). All three outputs reproduced identically in one environment. The LHCb file has 91,583 candidate entries despite metadata 53,948; only four populated branches. No new empirical universality claim; full collider boost/selection gate remains closed.

### R09/R10 geometry and prospective design — 2026-12-18

[Follow-up readout](material-time/hour-data-audit/followup.md): ALICE educational V0 corpus (287 event directories, 346 records; repeated records and absent primary vertices) allows reconstruction proxies but not an unbiased transport exponent. Synthetic independent two-speed Xe-124 RDDS design establishes the calibration/counting gate. Molecular Sr2 clock and quantum proper-time literature are prospective bridges, not detected anomalies. No accepted claim promoted.

### R11/R12: quantum-clock baseline and differential molecular/nuclear/electronic transport design

[Bridge readout](material-time/hour-data-audit/bridge-clock-readout.md): free composite mass-energy dispersion generates the leading SR internal phase without absolute-speed sensing; a two-momentum superposition demonstrates coherence versus mean phase. Weak-field east/west transport arithmetic and nuisance-rank checks provide conditional feasibility targets, not a flight-ready clock or new empirical bound. Updated 2026 nuclear/molecular and multispecies clock literature included.

### Distribution checkpoint MT-2026-12-18-R2

[Updated maintenance register](material-time-maintenance.md) and [machine-readable register](material-time-register.json): Historical R2 distribution record (superseded by the restricted scope; excess handoffs withdrawn). Historical evidence and prior R1 retained.


### MT-2026-12-18-R3 — geometry, acceptance and independently measured velocity

[Extended empirical audit R13–R21](material-time/hour-data-audit/geometry-extended-readout.md): 5,250 educational LHCb events (175 files), acceptance-model sensitivity and synthetic false-rejection tests, independent ion-ring speed metrology, competing risks and covariant alternative parameterization. No new accepted departure from special relativity. Educational data are not calibrated precision samples.


## MT-2026-12-18-R4 — R22 inventory and next-work gates

[Evidence matrix](material-time/evidence-matrix.csv) · [dictionary and eligibility](material-time/evidence-matrix.md) · [prospective two-speed acquisition protocol](material-time/two-speed-acquisition-r23-r27.md). 28 source-linked retrospective rows; no complete independently calibrated matched two-channel/two-speed pair established. R23–R29 remain planned, not completed experimental iterations. Five-repository scope unchanged.


## MIDDLEGROUND — order, scale and clock identifiability (2026-12-18)

[Research checkpoint](material-time/relational-clock-readout.md) · [Frozen protocol](material-time/relational-clock-protocol.md) · [Numerical results](material-time/relational-clock-results.json) · [Dimension, boost and quantum controls](material-time/relational-controls-results.json). Positive conformal transformations preserve order; with inverse-volume adjustment of the event density the entire Poisson law is unchanged. Calibrated volume reconstructs known 1+1 geometry in simulations; endpoint chain length estimates geodesic distance, not arbitrary trajectory duration. Two million independently sampled pairs calibrate the known dimension estimator; disconnected chains match one dimension statistic without establishing manifold geometry. The quantum and rate-design controls distinguish classical correlations and cycle comparisons from identifiable dynamics. Both scripts reproduce byte-identically locally. An independent mathematical review checked the exact conformal/path result. No new empirical universality bound, biological exemption, or promoted theorem; the data gate and five-repository scope remain unchanged. The next frontier is a generative causal dynamics with independently fixed volume scale, dimension and clock response.

[Metric-free generative negative control](material-time/relational-generative-readout.md) · [Frozen initial protocol](material-time/relational-generative-protocol.md) · [Separate refinement protocol](material-time/relational-generative-refinement-protocol.md). A simple fixed-p forward-edge graph with transitive closure is calibrated only on its comparable-pair fraction at n=256. Refined p=.044 matched this fraction but failed the three-chain and height metrics. Eleven of 12 held-out cells failed the frozen tolerances across n=128–1024. This excludes only the tested candidate and scale range, not causal growth models in general. No metric, gravity or clock mechanism emerged. Both experiments and their negative results are preserved.

[Scale-dependent causal order and graph locality follow-up](material-time/relational-scale-readout.md). Three size-dependent edge-probability rules, calibrated only from the earlier fixed-p experiment, all fail the frozen 12-cell tests at n=128–2048. Expected path-count bounds exclude inverse-size and the tested logarithmic coefficient as pair-fraction asymptotics; an additional three-hop bound excludes the square-root scaling. Known causal-sprinkling link valency grows logarithmically with volume, numerically checked at five scales. Finite graph adjacency is distinct from spatially local dynamics. Prior source [PR #33](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/pull/33), scoped local [Objectivity PR #14](https://github.com/clickbytes/objectivity/pull/14), [HRCM issue #56](https://github.com/clickbytes/time-matters/issues/56). No empirical claim, changed proof status, accepted release or expanded scope.

[Static vacuum-shell boundary control](material-time/relational-gravity-shell.md): even a flat, stress-free vacuum interior with no proper acceleration has a comparison redshift relative to infinity fixed by shell compactness and asymptotic normalization. This exact GR check further excludes any purely local pressure/density/curvature-only rule for a remotely referenced clock rate. No change to SIRA or the accepted thesis.


## MIDDLEGROUND — fundamental scale and emergent Lorentz symmetry (2026-12-18)

[Full research checkpoint](material-time/fundamental-scale-readout.md) · [Initial frozen protocol](material-time/fundamental-scale-protocol.md) · [Quantum-critical scale](material-time/critical-scale-protocol.md) · [Euclidean scale and reconstruction](material-time/euclidean-scale-protocol.md) · [Velocity-network flow](material-time/velocity-network-protocol.md) · [Graph-selection control](material-time/graph-selection-protocol.md) · [Cospectral counterexample](material-time/cospectral-protocol.md) · [Statistical symmetry](material-time/homogenization-protocol.md) · [Conditional photon screen](material-time/dispersion-screen-protocol.md) · [Sitewise correction](material-time/local-saddle-protocol.md) · [Local curvature and compactified dimensions](material-time/local-geometry-protocol.md).

A dynamically generated gap in a constrained large-N isotropic Euclidean substrate and reflection-positive transfer reconstruction is the strongest conditional candidate tested. It generates dimensionless scales and a common continuum principal tensor without input Lorentz boosts, but presupposes graph, symmetry class and coupling. Direct Ising diagonalization, independent heat-kernel/Fourier integrations, 96 disordered cell models, restricted Yukawa velocity-network theorem and actual one-loop replication are reported. Finite-lattice exact invariance fails; weak coupling is insufficient for the illustrative velocity target; equal-degree graph selection fails and cospectral nonisomorphic graphs have identical spectral gaps/determinant weights. Sitewise multipliers correct the uniform regular-block assumption without rescuing the graph selector. No new empirical result or promoted claim; source and 16 new controls retained; only relevant scoped siblings to receive handoff. Further curvature and square controls distinguish local graph structure but fail to choose extended dimension: identical radius-two balls, zero curvature and local square rule give spectral dimensions 4,3,2,1 at longer scales.


## MIDDLEGROUND — fundamental relational organization (2026-12-18)

[Research checkpoint](material-time/relational-organization-readout.md) · [Graph dynamics](material-time/relational-organization-protocol.md) · [Event order](material-time/relational-events-protocol.md) · [Scale persistence](material-time/relational-multiscale-protocol.md) · [Local switches](material-time/relational-local-rewrite-protocol.md) · [Exact ensemble](material-time/relational-exact-protocol.md) · [Local degree relaxation](material-time/relational-degree-protocol.md) · [Exact detailed balance](material-time/relational-mh-protocol.md). Seven replayed synthetic studies, 180 trajectories and 4,838,400 proposed rewrites. A genuinely bounded-support path swap/slide preserves connectedness without nonlocal veto; slide has exactly verified MH reversibility in 9,060 connected small graph states. Local event partial order yields invariant reversible register operator over all linear extensions, but actual influence differs by gate/graph, and tick counts are not physical duration. Local square merit, global persistence and short annealing fail geometry selection; zero of 120 held-out cells pass all predeclared gates. Exact ensembles distinguish objective and optimization limits. No emergent metric, critical phase, all-sector common cone or physical clock derived. Existing scale and Lorentz conditional results remain. No promoted claims or expanded scope.


## MIDDLEGROUND — jointly dynamical relations and a protected common cone (2026-12-18)

[Main checkpoint](material-time/joint-dynamics-readout.md) · [Graph-intrinsic symmetry follow-up](material-time/graph-symmetry-readout.md) · [Joint protocol](material-time/joint-dynamics-protocol.md) · [Multi-mode cone protocol](material-time/projected-cone-protocol.md) · [Matter topology protocol](material-time/matter-topology-protocol.md) · [Intrinsic symmetry protocol](material-time/graph-symmetry-protocol.md).

Exact 579,840 graph-spin states, 5,722,112 spin states over 17 fixed regular topology controls, 21 reversible-lift spectral solves, 48 six-field projected-cone calculations, 38 isomorphism classes (9,060 labeled graphs). Seven outputs replayed byte-identically in the same environment. Graph/matter feedback changes motif organization but can select bottlenecks and compact dense structures. Detailed balance permits a positive configuration-space Hamiltonian, but the same equilibrium can have different gaps; no physical scale. Known Glauber/TFIM controls yield z≈2/1, respectively. Canonical quadratic multi-mode projection can protect common low-energy limiting speed by an imposed irreducible symmetry, but breaking it splits speeds; geometry, mass matrix and kinetic term remain stipulated. Exact spatial graph automorphism can preserve multiplet degeneracy but density-dependent preferences do not select extended geometry. No physical universal cone, Lorentz derivation, temporal calibration, empirical finding, postulate or evidence-grade change. Seven new regression controls, downstream handoff limited to directly related theory/clock projects.
