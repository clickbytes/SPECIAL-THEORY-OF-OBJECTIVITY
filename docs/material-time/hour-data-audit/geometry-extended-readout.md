# R13–R21 continuation — event-level geometry, selection identifiability and direct speed roadmap

Date: 2026-12-18. Iteration labels R13–R21 name exploratory analysis products; they do not replace the original work-stage R00–R12 definitions in the [programme index](../../material-time.md). No accepted claim, formal proof leaf, release or detector performance has been changed. All collider work is on explicitly preselected educational data; not endorsed by CERN or LHCb.

## 1. LHCb event display (record 400): a materially better data schema

[Primary source](https://opendata.cern.ch/record/lhcb-400), DOI 10.7483/OPENDATA.LHCb.6BDP.9K6B, CC0. Distinct from record 401. The 175 public ROOT files are 99,152,972 bytes in portal metadata; all 175 downloaded, size and Adler32 verified, SHA256 recorded per file in two JSON outputs. The standard uproot reader initially could not skip legacy `TPointsArray3D` because streamer metadata were absent. We implemented a small independent Python deserializer using the publicly documented [ROOT custom streamer layout](https://root.cern/root/html303/htmldoc/src/TPointsArray3D.cxx.html) and version-1 object handling; no third-party executable run. This extracts candidate and track objects from the `MCEvent/event` TObjArray. No need for detector-specific ROOT binary. The R13 exploratory sample used every fifth file in numeric ordering (35 files), then R14 used the previously uninspected complement (140 files) under the same frozen selection. This is a fixed split, not independently collected data or a full blinded investigation.

| observable | R13 | R14 |
| --- | ---: | ---: |
| files with verified size/checksum and valid parse | 35/35 | 140/140 |
| event directories / D0-labelled objects | 1050 / 1050 | 4200 / 4200 |
| exact duplicate fingerprints within split | 0 | 0 |
| candidates with nominal mass ±15 MeV | 607 | 2390 |
| negative projected L | 5 | 15 |
| median full momentum (GeV/c) | 51.23 | 49.52 |
| median reconstructed gamma | 27.43 | 26.56 |
| median projected flight proxy (mm) | 3.178 | 3.143 |
| median lab-time proxy (ps) | 10.610 | 10.506 |
| median SR-corrected time proxy (ps) | .3617 | .3628 |

These are display-derived estimates, not direct timing values or mean lifetimes. All candidates have full momentum vector, energy, mass, PV coordinates, a two-point display trajectory and IPCHI2. Stored first point agrees with stored PV to floating-point display precision; this is not independent PV verification. Daughter checks (1040 and 4164 eligible consecutive K/pi pairs) show approximate momentum closure and start near fitted secondary vertex; detailed quantiles in JSON. The stored energy/mass/momentum relation closes to about 6e-7 relative in m², most likely by reconstruction; **not** independent verification of SR. Gamma spans ~6.76–185.1 in complement; β derived from p/E, not measured by parent TOF. The files are preselected (minimum observed pT >2.5 GeV/c in both splits), no trigger response, detector covariance, run/event IDs or complete secondary-production history. No joining with record 401. Assumed conventional display units mm, MeV/c; mass scale documented by [outreach exercise](https://lhcb-outreach.web.cern.ch/lhcbinternationalmasterclasses/d0-lifetime/), length scale compatible with [2016 exercise report](https://inspirehep.net/files/9838968e24d6689b711ddaf62db4a742), not an independent calibration.

[Protocol R13](lhcb400_protocol.md) · [Reader](lhcb400_reader.py) · [Downloader](fetch_lhcb400.py) · [Audit](lhcb400_audit.py) · [R13 results](lhcb400-results.json) · [Protocol R14](lhcb400_holdout_protocol.md) · [R14 results](lhcb400-holdout-results.json)

## 2. A recurrent apparent lifetime discrepancy and why it does not falsify SR

The fixed symmetric mass-window sideband diagnostic (IPCHI2<20, time 0..3 ps, finite-window exponential moment, conditional diagonal errors) gives:

| gamma interval | R13 (ps) | R14 (ps) |
| --- | ---: | ---: |
| 1–10 | insufficient | .710±.139 |
| 10–20 | .609±.053 | .618±.027 |
| 20–40 | .559±.037 | .604±.021 |
| ≥40 | .659±.077 | .618±.040 |
| pooled | .601±.029 | .614±.015 |

The apparent ~0.61 ps vs PDG ~0.4103 ps repeats across the file split. It is an estimator discrepancy in the same educational data selection, **not an independent reproducible physical violation**. Both samples have evidence of a short-time suppression, nonflat time-dependent background, and possibly displaced D0 production. Simple exponential is a poor description of these selected counts. The R14 binned WLS turn-on model fits much better than the plain exponential but often reaches the imposed a=4 ps bound (aggregate τ≈.319, chi²≈136/24). It is mis-specified, and no preferred correction can be claimed from WLS.

R18 retrospectively fits a joint Poisson mass × time model, using the R13 mass peak (μ=1866.85 MeV, σ=7.14 MeV, fit success) fixed for the complement, independent positive linear background in every time bin, and four signal shapes. 3,199 selected R14 entries in the fixed mass/time ranges. Fit conditionally on educational sample and fixed mass model, no detector acceptance measurement. All reported optimizations converged; fixed-τ profile local optimization not a confidence guarantee.

| signal time model | fitted τ (ps) | Poisson deviance | ΔNLL if τ fixed to .4103 ps |
| --- | ---: | ---: | ---: |
| exponential | .6191 | 1375.6 | 121.31 |
| exponential × exponential turn-on | .3210 | 948.7 | 3.49 |
| hard time threshold | .4364 | 848.4 | 2.46 |
| logistic time threshold | .4277 | 845.0 | .91 |

Logistic fit threshold ~.1822 ps, width .0274 ps. These parameters were fitted **from the same selected data**, not calibrated acceptance. Model quality relative to plain exponential improves dramatically; the inference changes from an apparent substantial discrepancy to much smaller deviation depending on the unmeasured selection shape. The logistic estimate ranges .4244–.4308 ps when marginal peak width varied ±10% or center ±1 MeV. Gamma-specific logistic estimates .4365, .4154, .4150 ps for 10–20,20–40,≥40. Low gamma bin deferred due to small count. No p-values for a physics hypothesis, no claim of an independently measured lifetime or an actual detector fault. Background transfer, secondary mixture, acceptance and covariance remain unvalidated. Prior source [PDG D0 lifetime](https://pdg.lbl.gov/2026/listings/rpp2026-list-D-zero.pdf); [LHCb exercise describes secondary/background](https://lhcb-outreach.web.cern.ch/lhcbinternationalmasterclasses/d0-lifetime/).

[WLS code](lhcb400_acceptance.py) · [WLS results](lhcb400-acceptance-results.json) · [R18 protocol](joint_mass_time_protocol.md) · [Joint-fit code](joint_mass_time.py) · [Joint-fit results](joint-mass-time-results.json)

## 3. Prospective simulator: false anomaly when fitting selected data

R19 generates 512 synthetic independent Poisson histograms (128 per selection scenario), true τ=.4103 ps, fixed approximate peak and background, expected selected signal 1650 and background 1550. Refit plain exponential vs logistic selection. All 1024 free/fixed fit pairs converged. These are nominal likelihood-ratio reference thresholds, NOT a calibrated false-positive rate for LHCb. In this synthetic generator:

| generated selection | median τ: plain | median τ: logistic | nominal LR>3.84: plain / logistic |
| --- | ---: | ---: | ---: |
| none | .4083 | .4050 | 3.9% / 4.7% |
| logistic | .5616 | .4094 | 100% / 5.5% |
| hard | .5582 | .4070 | 100% / 3.9% |
| mixed thresholds | .5745 | .4186 | 100% / 18.0% |

Correctly matched shape recovers the injected lifetime; the remaining excess rejection under mixed thresholds shows that a flexible turn-on alone is not enough. Calibration plus held-out control sample still required. [Protocol](selection_mc_protocol.md) · [Code](selection_mc.py) · [All trials and summaries](selection-mc-results.json).

## 4. Complete absence of dilation vs small differential deviation (R15)

Conditional thought experiment with genuine prompt D0, correct physical flight path, exponential mean ≤.45 ps and β≤1. Under no dilation of lifetime, L_mean≤.13491 mm. Survival to 10,20,30 mm is at most 10^-32.19, 10^-64.38, 10^-96.58 respectively. Even an arbitrary hypothetical 10^30 independent production opportunities (NOT measured facility exposure) gives union bound ~10^-34.38 for a verified prompt flight of ≥20 mm. Conversely, selected records with low IP may still be nonprompt, misreconstructed, wrongly identified or associated to wrong vertex. Among records with IPCHI2<5 and mass ±15 MeV:

| threshold | R13 (383 eligible) | R14 (1547 eligible) |
| --- | ---: | ---: |
| ≥10 mm | 45 | 150 |
| ≥20 mm | 7 | 27 |
| ≥30 mm | 2 | 7 |

These repeated geometry proxies show why a simple claim that all decay clocks have exactly no kinematic dilation would require radical changes to either true trajectories, intrinsic lifetimes or interpretation. If no genuine prompt long-tail events were possible under that diagnostic, at least 1.83% and 1.75% of each selected set respectively at ≥20 mm would lie outside the assumptions — this is a conditional required fraction, not an actual contamination estimate. A subtle mechanism-dependent offset needs a high-quality calibrated full likelihood, not a few long tracks. [Protocol](long_tail_protocol.md) · [Code](long_tail.py) · [Results](lhcb400-tail-results.json).

## 5. Nuclear storage-ring route: independent velocity metrology is realistic at moderate boosts (R16/R17)

[CSRe double-TOF 2021](https://doi.org/10.1103/PhysRevAccelBeams.24.042802) reports direct ion-velocity measurement with two detectors 18 m apart, relative precision around 10^-5 for individual ions. [2019 laser calibration](https://arxiv.org/abs/1905.09649) independently characterizes detector spacing and cable delay; reported main-peak time delay 99(26) ps and distance-equivalent light travel uncertainty 4 ps. Precision is not absolute accuracy; need calibrate both detector planes, timing walk, ion/laser systematics, path variation and energy loss. Thin foil crossings can cause beam losses. This is a more promising hardware route than trying to directly time a neutral D0 across a 3-mm length. Do not equate acceleration/collision beam energy with an individual particle speed.

Two relevant measured nuclear cases:

| state | lab observable | derived rest result / limitation |
| --- | --- | --- |
| bare 72mGe, isolated two-photon nuclear decay, GSI 2024 | SD410 runs: mean τ=51.0±3.5, 47.7±1.3 ms; SD245: 48.1±4.1, 44.5±2.8 ms | gamma 1.3954(1),1.3959(1), derived rest half-life 23.9±0.6 ms from SD410. Runs differ only slightly in gamma and machine resolution. Detector pairs observe shared ions, not independent evidence. |
| bare 94mRu, CSRe 2025 | ground survival mean 270±9 µs, isomer survival 121±4 µs, published inferred nuclear lab lifetime 221±14 µs | rest half-life 118±7 µs using gamma around 1.302. Differential survival assumes same nonradioactive loss for ground and upper states. Published earlier result 102±17 µs is not assumed independent; same-method/data lineage must be traced. |

Sources: [Ge PRL](https://doi.org/10.1103/PhysRevLett.133.022502), [Ru CPC](https://doi.org/10.1088/1674-1137/ade959). Ge is especially important: its measured two-photon half-life was ~10× shorter than a simple nuclear polarizability scaling extrapolation. This is a **nuclear structure** discrepancy, not an observed deviation from SR. The tiny Ge boost difference gives log gamma ratio 0.0003583 while SD410 log lifetime ratio −0.06689±0.07384 (nominal independent marginal errors). Both k=0 and k=1 fit within ~0.91 nominal std; no discrimination. Ru summary reproduction yields τ=219.26±14.41 µs from rounded inputs, consistent with published 221±14; unmodelled differential beam loss ±1% of ground hazard shifts inferred τ by about ±0.8%. These intrinsic rates are conditional on environment and charge state, not evidence that matter universally decays.

### Why high gamma is not automatically better

For independently measured speed, at SR baseline δγ/γ≈(γ²−1)δv/v. At high γ this is extremely ill-conditioned. For a 1% relative γ target, individually allocate the entire budget to speed or TOF offset:

| gamma | speed precision max (m/s) | TOF offset max at 3 mm | TOF offset max at 18 m |
| --- | ---: | ---: | ---: |
| 1.3959 | 2.21e6 | 151 fs | 907 ps |
| 27 | 4.12e3 | .138 fs | .825 ps |
| 100 | 300 | .0100 fs | .0601 ps |
| 185 | 87.6 | .00292 fs | .0175 ps |

These are linear one-error budgets, not available detector specification. D0 mean flight geometry mm-scale; direct parent TOF over many meters generally impossible before decay. Inferred gamma from momentum is much better conditioned (dlogγ/dlogp=β² at fixed mass) but assumes the relativistic dispersion relation and cannot substitute independent kinematics. Moderate-boost storage ring and longer-lived clock are natural next steps.

At β=.5 versus .7, log gamma ratio .19283. Ideal independently observed uncensored exponential lifetimes would require ~1345 decays per speed for a nominal five-standard-error separation of k=0 versus k=1 (with illustrative relative speed precision 1e-5). A 1% difference in exponent requires ~13.46 million per speed even before nonzero systematic error; at the actual Ge pair, ~404 million for k=0 vs 1 and no finite 1%-target count within this velocity-precision assumption. These are prospective calculations, not available yields. Do not interpret five-standard-error planning as discovery probability.

[Ion ring protocol](ion_ring_protocol.md) · [Calculation](ion_ring.py) · [Results](ion-ring-results.json) · [Direct speed protocol](direct_speed_protocol.md) · [Calculation](direct_speed.py) · [Results](direct-speed-results.json)

### Competing risks and differential beam losses (R21)

Simulated independent decay, ground/upper loss, and right-censor time at two speeds .5/.7. With Ru-inspired mean loss 270 µs, rest mean 221/1.302 µs, and 300 µs observation, ideal decay-event probability is only .538/.482. Conditional information gives 2,644 injected upper-state ions per speed for nominal 5-SE discrimination k=0/1 when each exit cause is perfectly identified; 6,083 injected upper and 6,083 ground per speed for total-survival-only estimation. For a 10% change in k: 264,348 versus 608,251 per cohort per speed. Synthetic Monte Carlo executed the exact 1000-trial, 1000-injection design option documented in protocol; with perfect labels and equal losses median k≈.993 and .994 for cause-labelled and exit-only, nominal 95% coverage .938 and .950. This does not establish a facility detection rate. The model requires known independent hazards, state tagging and loss calibration.

In the separate deterministic stress test, a ±1% **opposite** speed-dependent mismatch in upper-state versus ground loss hazard generates apparent k≈.917 or 1.083 even in infinite data. ±5% opposite mismatch yields k≈.585 or 1.418. Count alone cannot remove this alias. Design requirement: direct decay-product/state-transition tagging, stable/ground control each boost, independently calibrated foil/material and storage loss, common covariance. [Protocol](competing_risks_protocol.md) · [Simulation](competing_risks.py) · [Results](competing-risks-results.json) · [Bias code](competing_risks_bias.py) · [Bias results](competing-risks-bias-results.json).

## 6. Physics alternative must specify an invariant additional interaction, not absolute electron speed (R20)

A frame-specific exponent k in tau_lab=τ0γ^k is a diagnostic fit, not a theory. A possible *hypothetical* covariant rate model introduces a physical unit-timelike background field n and system four-velocity u, χ=−u·n/c². A rate law dX_i/dτ=F_i(X,T,...) exp[κ_i(χ−1)] gives an observer-coordinate scalar and positive multiplier, while nonzero physical coupling to n breaks particle Lorentz symmetry. No field dynamics, energy-momentum conservation, gravity coupling or microscopic mechanism supplied, so not a complete theory. If n does not exist, uniform velocity relative to an arbitrary coordinate frame cannot enter an invariant local rate by itself. Proper acceleration, curvature and actual environment can enter as separate invariant quantities, with their own controls. This model is one conditional possibility, not new accepted physics or a mandated direction.

Checked scalar invariance under 1000 random Lorentz transformations (max absolute numerical difference ~2e-15). For hypothetical background speed V=370 km/s, v=300 m/s local reversal parallel to background: odd half-difference magnitude ~1.235e-9, even ~5.007e-13 in Δχ. At ideal ratio sensitivity 1e-14, conditional |Δκ| sensitivity ~8.1e-6 odd vs .020 even; when comparing two co-moving mechanisms, common universal proper time cancels. No actual background detection, field orientation, clock transport performance or empirical bound. An isotropic frame-independent alternative needs a specified new local invariant. Existing [SME redshift constraints 2025](https://doi.org/10.1103/PhysRevD.111.055008) and [LAGEOS preferred-frame gravity test 2026](https://doi.org/10.1103/v88p-965w) (PPN |alpha1| scale ~2e-5) constrain particular models; **not numerically the same** as κ. Require calculation of matching operators before using external limits. [Protocol](covariant_rate_protocol.md) · [Code](covariant_rate.py) · [Results](covariant-rate-results.json).

## 7. Priority work queue, gates and handoff

| Priority | Candidate | Why | Stop/go gate |
| --- | --- | --- | --- |
| P0 | Real collider scientific analysis, separate from educational data | Current actual geometry and selection sensitivity are now established as reproducible diagnostics; no further naive fitting justified. | Acquire full detector response, event/vertex IDs, true momentum/decay-length resolution, trigger and efficiency calibration, prompt/secondary controls; freeze likelihood. Do not claim CERN discrepancy from record 400/401. |
| P0 | CSRe/GSI independent two-TOF and Schottky/state-tag lifetimes at genuinely separated speeds | Moderate boost, demonstrated velocity instrumentation, nuclear clocks and long lab times. | Same species/charge/initial state, measured beta at each boost, separate acquisition, calibrated loss and transitions, analyze wide vs narrow feasibility. |
| P1 | 72mGe,94mRu,209Bi and Xe-124 | Multiple nuclear/electronic mechanisms at heavy mass, existing papers and source values; currently no adequate independent boost contrast. | Raw/covariance and lineage, avoid shared detector data as independent, measure new settings, maintain charge and internal state. |
| P1 | Th229 nuclear and Sr2 molecular differential clock | Larger composite systems, distinct internal mechanisms, stationary clock demonstrated. | Co-moving ratio and reference link, independent path and environment; transport feasibility and precision not claimed. |
| P2 | Covariant alternative plus existing SME bounds | Make a genuinely falsifiable alternative, distinguish kinematic universal and differential response. | Define dynamics, symmetry, conservation and operator mapping; compare to current constraints and model recoverability. |
| P3 | Chemical/biological endpoints | Exploratory long-term question beyond clock readout. | First demonstrate controlled differential effect in simpler material processes; physiological/chemical histories and local environment must be controlled independently. No biological-rate inference from nuclear/particle data. |

Every candidate has missing cells. Do not promote any finding to accepted theory without independently calibrated data and independent replication. This readout adds direct real-data acquisition and robust systematic diagnostics; it does not change established relativity evidence.

## Reproduction

Use Python 3.12, numpy, scipy, uproot 5.7.9, with OPENBLAS_NUM_THREADS=1 for numerical fits and multiprocessing. Acquire metadata and data from official portal only:

```sh
curl -fL https://opendata.cern.ch/api/records/lhcb-400 -o lhcb-400-meta.json
mkdir -p lhcb400
python fetch_lhcb400.py
python fetch_lhcb400.py --holdout
python lhcb400_audit.py --save-local-rows > lhcb400-results.json
python lhcb400_audit.py --holdout --save-local-rows > lhcb400-holdout-results.json
python lhcb400_acceptance.py > lhcb400-acceptance-results.json
python long_tail.py > lhcb400-tail-results.json
python joint_mass_time.py > joint-mass-time-results.json
python selection_mc.py > selection-mc-results.json
python ion_ring.py > ion-ring-results.json
python direct_speed.py > direct-speed-results.json
python covariant_rate.py > covariant-rate-results.json
python competing_risks.py > competing-risks-results.json
python competing_risks_bias.py > competing-risks-bias-results.json
```

The local NPY arrays and ROOT files are not included; recreate from public source. Portal checksum and SHA256 provenance retained, exact results may vary by numerical library/architecture. All calculations here are first-party code and derived aggregates. GitHub Actions for earlier R2 PRs reported failures for proof/document workflows; job steps/logs were not exposed. Local script reruns do not establish remote proof/document CI success.
