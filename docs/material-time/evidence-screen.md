# R01/R07/R09/R11 — material clock evidence screen

2026-12-17. Exploratory literature screen, distinct from a registered experimental test. The numerical estimates below use published summaries and named sections, not raw event re-fits. No evidence of a replicated violation of universal ideal-clock dilation was established.

## From particles to composite systems

| Carrier or apparatus | Observable and setting | Published result or capability | Eligibility for a two-speed differential test |
|---|---|---|---|
| Muon | Lifetime in CERN ring, gamma 29.327; independently stopped reference | Flight/rest ratio after standard correction 0.999757 ± 0.000911, as reconstructed in D1-092 | Single channel, different boost from pion |
| Charged pion | Attenuation vs flight length, gamma 2.44819 | D1-092 ratio 0.999232 ± 0.002458 | Single channel; neutral/negative rest reference cannot substitute |
| 7Li+ | Laser resonance at beta 0.03 and 0.064, and separate beta 0.338 run | 2007 reading precision 2e-10; 2014 relation verified to ±2.3e-9 | Same species and related transition; separate controls needed for a second mechanism |
| 27Al+ | Induced micromotion below 10 m/s; optical transition | Frequency shift follows second-order Doppler prediction | Same species comparison, trap Stark/field effects |
| H-like 140Pr and 142Pm | Partial electron-capture rates, gamma 1.43 | D1-085 ratio 2.329 ± 0.078 | Second matched setting not located; 2023 review still lists ESR data only |
| Bare 94mRu | Nuclear gamma decay, gamma 1.302 | Lab mean lifetime 221 ± 14 us (loss-subtracted); published corrected half-life 118 ± 7 us | Rest value derived from this measurement; neutral reference changes channels |
| 192mOs H-like | Nuclear isomer decay | Corrected mean lifetime 15.1 (+1.5/-1.3) s, neutral 8.5 ± 1.4 s | Internal conversion changes upon ionization |
| Sr2 | Vibrational molecular clock | Systematic fractional uncertainty 4.6e-14 (Table I, stationary operating conditions) | Candidate laboratory channel; no matched moving comparison |
| I2 | Rovibronic optical reference on sounding rocket, against chip-scale atomic clock | Six minutes in-flight operation; reported laboratory instability 2e-13 at 100 s | Important flight feasibility; need telemetry, offsets and independent rest calibration |
| I2 clock ensemble | Three same-architecture clocks at sea, 20 days | timing errors below 300 ps/day | Transport feasibility, not measured differential dilation across mechanisms |
| Yb / Rb / Rb / Cs | Co-moving optical clocks and microwave reference at sea | Continuous comparison, stationary/harbour/underway phases | Useful archival candidate; raw data restricted; distinct environmental sensitivities |
| 229mTh / 87Sr | Nuclear vs electronic transition frequency ratio | Direct spectroscopy comparison in 2024 | No controlled boost variation |
| 229Th / Yb+ | Operational nuclear clock compared continuously to electronic ion clock in 2026 | Published instability approaches 1e-15 over one day | Open time series; stationary comparison, suitable for a separate drift/reanalysis study |
| Sapphire oscillator / H maser | Macroscopic dielectric resonator vs atomic transition | Published preferred-frame-dependent boost sensitivity on combinations of constants at order 1e-10 | Model-dependent Earth-motion test; not direct two-speed lab experiment |
| Quartz acoustic oscillator | Elastic/acoustic oscillation, rotated platform | Neutron SME coefficient (-1.8 ± 2.2)e-14 GeV; 120 h of data | Orientation test, not a scalar dilation measurement |

### Sources and reading levels

- [D1-092](https://github.com/clickbytes/time-matters/blob/main/directions/d1-duration/stored-ion-rates/pion-muon.md) and [D1-085](https://github.com/clickbytes/time-matters/blob/main/directions/d1-duration/stored-ion-rates/README.md), repository records.
- Reinhardt et al., [2007 Li experiment](https://doi.org/10.1038/nphys778), abstract. Botermann et al., [2014 Li experiment](https://doi.org/10.1103/PhysRevLett.113.120405), abstract; [2015 erratum](https://doi.org/10.1103/PhysRevLett.114.239902), text excerpt: units of SME coefficients, not a revised dilation tolerance.
- Chou et al., [Optical clocks and relativity](https://doi.org/10.1126/science.1192720), abstract and figure 2 excerpt.
- [2023 stored-ion review](https://doi.org/10.1140/epja/s10050-023-00978-w), section 5.1.3. [192mOs](https://doi.org/10.1103/PhysRevC.91.031301), abstract.
- Zeng et al., [2025 94mRu](https://doi.org/10.1088/1674-1137/ade959), sections II–IV, tables/figure text; [2017 predecessor](https://doi.org/10.1103/PhysRevC.96.031303), abstract. Chen et al., [2017 statistical approaches](https://doi.org/10.1103/PhysRevC.96.034302), excerpt. Neutral reference 71 ± 4 us cited by Chen; raw neutral measurements not independently extracted.
- [Sr2](https://doi.org/10.1103/PhysRevX.13.011047), summary and Table I.
- [Iodine rocket](https://doi.org/10.1103/PhysRevApplied.11.054068), abstract. [Optical clocks at sea](https://doi.org/10.1038/s41586-024-07225-2), abstract and data availability. [Mobile ensemble](https://doi.org/10.1038/s41467-025-61140-2), sections on architecture, comparisons and data availability.
- [Th/Sr frequency ratio](https://doi.org/10.1038/s41586-024-07839-6), abstract. [Operational Th/Yb clock](https://doi.org/10.1038/s41586-026-11084-4), abstract/setup/data availability. [Independent Th clock](https://doi.org/10.1038/s41586-026-11122-1), abstract and data availability (5e-13/sqrt(tau/s) instability and cross-crystal agreement at 1e-13). [Temperature sensitivity](https://doi.org/10.1103/PhysRevLett.134.113801), abstract.
- [Sapphire/H maser](https://doi.org/10.1103/PhysRevD.81.022003), abstract; [Cs/Rb/H](https://arxiv.org/abs/1306.1571), abstract. [Quartz](https://doi.org/10.1103/PhysRevX.6.011018), abstract. [SME clock-comparison theory](https://doi.org/10.1103/PhysRevD.98.036003), abstract. These coefficients must not be interpreted as direct bounds on K without an observable mapping.

## Nuclear loss subtraction audit

From 2025 Ru paper sections III–IV, lambda_isomer = 0.00824(26)/us and lambda_ground = 0.00371(12)/us. Assuming equal nonradiative beam loss and independent fit errors:

- lambda_gamma = 0.00453 ± 0.000286 /us.
- Mean lab lifetime = 220.75 us; using gamma 1.302 gives rest half-life 117.52 us. Both reproduce the rounded published values.
- A hypothetical 1% difference of the loss rate between ground and isomer contaminates the inferred decay rate by 0.819%. This nuisance cannot be ignored at sub-percent precision.
- The corrected bare rest half-life differs from historical neutral 71 us by factor about 1.66. Ionization closes internal conversion, so this is not evidence for a new dilation factor. The earlier 102 ± 17 us measurement does not establish a second boost; data lineage and independence must be checked.

## Historical timing discrepancies

- [GSI 2019](https://arxiv.org/abs/1907.06920), abstract: modulation amplitude 0.019 ± 0.015 versus original 0.23 ± 0.04; roughly 9000 measured decays. A follow-up result differs from the original by 4.9 combined standard deviations. The modulation observable is distinct from the mean hazard. Same apparatus lineage prevents treating all runs as independent laboratories.
- [Friedman et al. 2019](https://doi.org/10.1107/S1600577519000857), abstract: a slit and nuclear lighthouse effect affect the rotor spectral shift; their first-order correction leaves zero within the errors. This is a concrete instrument confound. Other rotor interpretations remain disputed; compare raw lines and full forward models.
- [CERN 2012 update](https://home.cern/opera-experiment-reports-anomaly-in-flight-time-of-neutrinos-from-cern-to-gran-sasso/): four experiments found flight times consistent with light speed after the earlier timing defect. Propagation speed and internal decay rates are different observables.

## Data access and next step

The new [Th/Yb dataset v2](https://zenodo.org/records/23341251) publishes beat time series and derived Allan/periodogram tables. The article links [v1](https://zenodo.org/records/22657608). Pin versions, hashes, units and frequency-transfer convention; do not infer a clock drift from the beat without reconstructing the reference. Direct retrieval in this session returned HTTP 403, so no raw fit was performed. [Independent Th dataset and scripts](https://doi.org/10.6084/m9.figshare.33386191) and [2025 reproducibility data](https://zenodo.org/records/15751158) are separate candidates.

Sea ensemble raw data require author request and sponsor approval, and the 2024 iodine paper also requires author request. No contact was made. Before claiming a kinematic differential measurement, obtain synchronized velocity, gravity, temperature, vibration, drift and frequency-transfer information; check whether the actual comparisons include a stationary baseline. A common shift of all co-moving clocks is invisible to their ratios.

## Macroscopic and biological scale

For a fixed-speed special-relativistic comparison in a named inertial lab (ignoring gravitational effects), delta = 1 - sqrt(1-(v/c)^2).

| Speed | Fractional slowing | Lost time in 1 day |
|---:|---:|---:|
| 10 m/s | 5.56e-16 | 48.1 ps |
| 100 m/s | 5.56e-14 | 4.81 ns |
| 300 m/s | 5.01e-13 | 43.3 ns |
| 7800 m/s | 3.38e-10 | 29.2 us |
| 30000 m/s | 5.01e-9 | 433 us |

These are hypothetical reference shifts, not measured durations of experiments. At 7800 m/s a Julian year yields 0.01068 s of kinematic difference relative to a hypothetical stationary inertial reference. A real satellite comparison also requires a gravity and trajectory model. [NASA twin study](https://doi.org/10.1126/science.aau8650) investigates environment-induced physiological and molecular changes, not a millisecond-resolved test of ageing. Treat its endpoints as confounded with radiation, stress, gravity, nutrition, and biological variation. No human ageing conclusion can follow from its design.

## Decision

Prioritize (1) open nuclear/electronic comparison datasets, (2) mobile atomic/molecular comparisons with independently logged settings, (3) same-parent competing decay channels at two energies, and (4) independent nuclear gamma decay studies with matched ionization and beam loss. These are capability and data-access priorities. No located source yet supplies a validated four-cell K for the proposed distinct-mechanism laboratory comparison.
