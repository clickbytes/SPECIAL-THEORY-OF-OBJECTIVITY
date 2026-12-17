# R09/R10 follow-up — experiment design and a second CERN dataset

Checkpoint: 2026-12-18. No new empirical violation. The following extends [R08 and the first data audit](readout.md); distinction between direct lab observables, derived proper time and hypothetical model parameters remains mandatory.

## Independent two-speed nuclear decay experiment (R09, synthetic)

For Xe-124 velocities 0.178c and 0.278c, the SR ratio of mean lab lifetimes is 1.02441168 (log ratio 0.02411849). The proposed test requires two genuinely independent upstream gap scans, not two spectral peaks sampling the same upstream survival population. Under ideal independent binary decay classification, survival at gap d is p=exp(-x), x=d/D. Fisher information for log D is x²/(exp(x)-1), maximized at x=1.593624, I=0.647610 per independent classification. Unknown exponential slope in the efficiency/survival model is exactly degenerate with log D; external calibration is essential. For a nominal five-standard-error separation between k=0 and k=1 in D=βcτ₀γ^k:

| independent per-setting beta σ | independent per-setting log-length slope σ | ideal classifications per speed |
| ---: | ---: | ---: |
| 0 | 0 | 132,726 |
| 0.0001 | 0.001 | 148,622 |
| 0.0001 | 0.003 | 646,154 |
| 0.001 | 0 | no finite count |
| 0 | 0.01 | no finite count |

This is an ideal local separation, not 5-sigma discovery power or observed counts. 20,000 simulated trials per condition using binomial survival and independent calibration recovered approximately 95% nominal coverage; at 250,000 classifications per speed, power for rejecting SR when k=0 was 96.7%, 91.9%, 26.6% and 0.035% for slope uncertainty 0, 0.001, 0.003 and 0.01 respectively. Beta metrology omitted in simulation, included in analytic budget. Counts not equal to emitted/detected gamma rays, exposure hours or practical beam time. Need state-population, efficiency, background, geometry, stopping, feeddown, velocity and emission-direction calibration, multi-gap randomized order and separate control runs. Five-sigma false-positive rates cannot be validated using only 20,000 simulations. k=0 is a frame-specific sensitivity benchmark, not a viable fundamental dynamics by itself.

[Protocol](rdds_design_protocol.md) · [Code](rdds_design.py) · [Results](rdds-design-results.json)

## ALICE educational V0 geometry audit (R10, real data)

Source: [CERN Open Data record 1201](https://opendata.cern.ch/record/1201), CC0 educational module. Downloaded 31,139,203-byte archive, checksum Adler32=49beca01 matches portal, SHA256 recorded in result. Did not execute supplied viewer. Inspected 20 named ROOT files, excluding alternate 18ok, example, extended module. Exactly 287 event directories, each containing RecTracks and RecV0s only; 346 V0 records, 309 distinct exact fingerprints (37 repeated records). 26 unclassified PDG=0, 218 K0S labels, 59 Lambda labels, 43 anti-Lambda. No event primary vertex tree, no validated uncertainties/response. Daughter full momentum vectors and closest approach vertex available: improvement over the LHCb educational schema. The same candidate can repeat; labels are educational, sample not representative. Reconstructed invariant mass within ±20 MeV of nominal in 187/218 K0S, 46/59 Lambda, 32/43 anti-Lambda entries. Labels are not independent particle identification nor true simulated IDs.

Use a transverse projected flight-length proxy with nominal beamline and alternatively median of track-start positions with R<0.5 cm and >=3 tracks. Infer beta from the SR energy-momentum relation and use time = projected transverse L/(c beta pT/p). The following are medians, NOT mean lifetimes, and include all labels including repeats and out-of-mass-window entries as prespecified. Missing track-support excluded only for alternative median. No confidence intervals or hypothesis significance justified.

| label | total p GeV/c | n | median reconstructed gamma | median SR-corrected beam proxy (ps) |
| --- | --- | ---: | ---: | ---: |
| K0S | <1.5 |137|1.875|80.1|
| K0S | >=1.5 |81|4.577|59.4|
| Lambda | <1.5 |38|1.441|197.9|
| Lambda | >=1.5 |21|1.991|237.4|
| anti-Lambda | <1.5 |27|1.268|199.5|
| anti-Lambda | >=1.5 |16|1.877|253.9|

These changing medians are not anomalous dilation: sample intentionally selected, repeats, unknown primary/secondary vertex association, missing acceptance vs decay length and momentum, feeddown and resolution. A real study needs production vertex, run/event/candidate IDs, validated reconstructed full momentum with covariance, direct flight-time or independent velocity measurement where feasible, trigger and efficiency in lab length/momentum bins, control of background/feeddown, blinding. The educational files do not meet that gate. Actual ALICE publication [Lambda lifetime, arXiv:2303.00606](https://arxiv.org/abs/2303.00606) documents primary and secondary vertices, pointing cuts, material and feeddown corrections, and yields corrected in proper length bins. It reports 261.07±0.37 stat±0.72 syst ps. Hypertriton (bound p+n+Lambda) [arXiv:2209.07360](https://arxiv.org/abs/2209.07360) reports 253±11 stat±6 syst ps, using nine ct bins, BDT selection and efficiency/absorption correction (typical efficiency ~15%). Their rest-time central difference −8.07 ps is only ~0.64 nominal independent combined standard errors; correlation unknown. This compares different internal physics at assumed proper time, not a boost exponent. Historical shorter hypertriton lifetimes merit nuclear-binding/acceptance review, not direct interpretation as SR failure; [binding calculations](https://arxiv.org/abs/2310.03087). The crucial next step is a same-mechanism within-species boost contrast, then a matched contrast between free Lambda and bound hypertriton with covariate control.

[Protocol](alice1201_protocol.md) · [Code](alice1201_audit.py) · [Results](alice1201-results.json)

## Additional evidence and promising bridge candidates

| candidate | observed quantity | limit / next test |
| --- | --- | --- |
| Bi-209 H-like and Li-like ions, LIBELLE 2019 | Lab lifetime 566.7±2.2 stat±1.3 syst µs, 118.1±1.4 stat±1.3 syst ms; gamma ~1.41855, beta ~0.709 | Rest-corrected 399.5±1.6±0.9 µs, 83.3±1.0±0.9 ms. Same nominal boost, two charge states, not two-speed test. Cooler voltage to gamma uses SR. Older H-like 351±16 µs vs 397.5±1.5 stat µs: historical mismatch, no replicated boost trend. Analysis-window sensitivity is demonstrated, not a proven explanation of the old result. [Paper](https://arxiv.org/abs/1812.05983) |
| Li+ fast ion spectroscopy 2007/2014 | beta=.03/.064 and .338; 2014 relation confirmed ±2.3e-9 according to paper abstract | Electronic spectroscopic constraint, not all mechanisms. [2007](https://doi.org/10.1038/nphys778), [2014](https://doi.org/10.1103/PhysRevLett.113.120405), [2015 erratum](https://doi.org/10.1103/PhysRevLett.114.239902) exists; erratum full text not retrieved, must verify before using original as final bound. |
| Sr2 vibrational clock, 2023 | actual molecular vibration clock, systematic uncertainty 4.6e-14 | No boost comparison in paper. Strong candidate once transport/motional shifts calibrated. [PRX](https://doi.org/10.1103/PhysRevX.13.011047) |
| Relativistic molecular pump-probe, Daoud/Miller 2021 | proposed (not observed) ultrafast chemistry resolution gain with accelerated sample | Existing concept, so our aim must be independent clock/chemical mechanism comparison and systematic discrimination, not claiming priority. [JCP](https://doi.org/10.1063/5.0037862) |
| Quantum proper time in ion clocks, Sorci et al. 2026 | Hamiltonian calculations of zero-point motion, squeezed motion, entanglement and clock evolution | Proposed observable effects, not a measurement of nonclassical proper time in paper. Treat as advanced SR+quantum baseline, not alternative evidence. [PRL](https://doi.org/10.1103/qhj9-pc2b) |
| Th229 continuous absorption clock, Wang et al., accepted Oct 26 2026 | 30-hour feedback run, fractional instability 1.24e-13 at 10^4 s | Independent implementation; reported transition-dependent offsets among crystal segments, needs cross-host reproducibility. [Accepted PRL](https://doi.org/10.1103/kpbs-7d6l) |

## Reproduction

```
curl -fL https://opendata.cern.ch/record/1201/files/alice-mc.tgz -o alice-mc.tgz
python alice1201_audit.py > alice1201-results.json
python rdds_design.py > rdds-design-results.json
```

Dependencies Python, numpy, scipy and uproot 5.7.9. Only aggregate outputs and original code in this repo; upstream archive not republished. No result promoted to established claim.
