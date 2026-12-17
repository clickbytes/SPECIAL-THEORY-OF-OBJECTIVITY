# Additional particle-scale comparisons and public data procurement

Exploratory source screen. The reported numbers below are mean lifetimes **after** the authors' standard reconstruction when indicated. Beam collision energy is not a measured individual speed. The cross-experiment comparison is conditional on conventional kinematics. No new empirical event fit or direct multi-mechanism K is claimed.

| Carrier | Measurement | Setting and interpretation |
|---|---|---|
| Tau lepton | [Belle 2014](https://doi.org/10.1103/PhysRevLett.112.031801): 290.17 +/- 0.53 stat +/- 0.33 syst fs | e+e- CM ~10.58 GeV; reconstructed 3-prong vertices and tau kinematics. Not at rest. |
| Tau lepton | [DELPHI 2004](https://doi.org/10.1140/epjc/s2004-01953-7): 290.9 +/- 1.4 stat +/- 1.0 syst fs | LEP1 Z-region, approximately 91 GeV CM; several independent methods within the collaboration, no rest measurement. |
| Neutral short-lived kaon | [NA48 2002](https://arxiv.org/abs/hep-ex/0205008): 89.598 +/- 0.048 stat +/- 0.051 syst ps | K_S/K_L decay-distribution ratio in 20 energy bins from 70 to 170 GeV. A single common K_S lifetime fit; not 20 independently measured lifetimes. |
| Lambda hyperon | [ALICE 2023](https://doi.org/10.1103/PhysRevD.108.032009): 261.07 +/- 0.37 stat +/- 0.72 syst ps | Uses L_lab from vertices and total momentum to reconstruct proper length. Pt and centrality selection affect efficiency. No speed-specific lifetime from abstract. |
| Free neutron, trapped | [UCNtau 2025](https://doi.org/10.1103/PhysRevC.111.045501): 877.83 +/- 0.22 stat +0.20/-0.17 syst s | Survival, magnetogravitational trap; updated combined campaigns, do not double count 2021 result. |
| Free neutron, beam | [Yue 2013](https://arxiv.org/abs/1309.2623): 887.7 +/- 1.2 stat +/- 1.9 syst s | Proton-counting beam technique; updated earlier measurement, not independent of 2005. |
| Free neutron, beam | [J-PARC 2024 preprint](https://arxiv.org/abs/2412.19519), [2025 presentation](https://indico.ibs.re.kr/event/701/contributions/6588/): 877.2 +/- 1.7 stat +4.0/-3.6 syst s | Electron-counting beam technique: agrees with bottle within errors. This is a different detection channel, not a controlled velocity experiment. |
| Free neutron, space | [MESSENGER 2020](https://doi.org/10.1103/PhysRevResearch.2.023316): 780 +/- 60 stat +/- 70 syst s | Planetary neutron transport inference; primarily independent technique demonstration, not high-precision time dilation. |

### Tau cross-check

Belle and DELPHI proper lifetime ratio (DELPHI/Belle)=1.00252 +/- 0.00631 with independent quoted errors, difference 0.40 combined SD. This is an exploratory cross-experiment consistency check, neither reference is at rest, detector systematics do not cancel, detailed correlations not extracted. [HFLAV 2023](https://hflav-eos.web.cern.ch/hflav-eos/tau/end-2023/tau-lifetime-avg.html) reports six consistent measurements; do not treat its average as a new independent measurement.

Using rounded tau rest-energy 1.77686 GeV and two-body/no-radiation kinematics, nominal CM gamma ~2.98 for Belle and ~25.66 at LEP1. Belle had asymmetric 8/3.5 GeV beams, so the approximate lab gamma ranges 2.04–4.43 with direction, before ISR/FSR; LEP beams were approximately symmetric. The Belle paper uses reconstructed tau kinematics and calibration with multiple MC lifetimes. Use actual event boost and acceptance, not one nominal gamma, for an energy-dependent fit.

### Neutral-kaon common-detector precedent

NA48's simultaneous near-collinear beams allow shared efficiency to cancel to first order in the short/long neutral-kaon ratio. It is an excellent existing technique for the selection control exposed by our [collider](collider-results.md) and [NA62](kaon-anomaly-screen.md) studies. But the ratio includes interference, production dilution, CP parameters, and an external K_L lifetime; it cannot be interpreted as two independent exponential clocks without that physics. In a refit let K_S lifetime vary by energy, propagate resolution and correlated energy scales, and examine identifiability with K_L and interference parameters. The paper did not report separate lifetime estimates in 20 bins, so these must be obtained from data or reconstructed with documented uncertainty. Source: arXiv sections 2, 5 and 6.

### Neutron puzzle is not a kinematic discrepancy

The selected proton-counting beam and bottle central values differ by 9.87 s (~1.12%). With representative cold/thermal beam benchmark 2200 m/s the SR change for 877.83 s is only about 23.6 ns, ignoring gravity. A factor 887.7/877.83 would need ~0.149c for a hypothetical inertial rest/flight comparison. The actual experiments differ in disappearance vs observed decay products and calibration; the beam/bottle discrepancy does not demonstrate a boost-law failure. The electron-detection beam measurement is particularly informative about competing instrumental/decay-channel hypotheses. No dark decay or other particular explanation claimed.

## DELPHI local reproducibility route (public archival data)

The [2024 release](https://opendata.cern.ch/docs/delphi-data-release-2024) provides data, simulation and software. These records are accessible as metadata; no binary files downloaded in this session.

| Record | Content | Size | Proposed role |
|---|---|---:|---|
| [81431](https://opendata.cern.ch/record/81431) | 1994 LEP1 collision short DST fix 2, 5,753,343 mixed events | 35.7 GiB | Preferred analysis-format starting point; identify tau topology |
| [81438](https://doi.org/10.7483/OPENDATA.DELPHI.V3II.37FR) | 1994 leptonic long DST, 828,851 mixed events | 11.2 GiB | Smaller alternative if required fields/format valid; do not count overlap independently |
| [81398](https://doi.org/10.7483/OPENDATA.DELPHI.5EM7.66EX) | 1994 KORALZ40 simulated tau pairs long DST, 292,666 events | 3.7 GiB | Candidate response sample; confirm reconstruction version and compatibility |
| [82674](https://doi.org/10.7483/OPENDATA.DELPHI.MBX5.ZEHV) | 1998 LEP2 extended short DST fix 2, 13,867,887 mixed events | 81.7 GiB | Higher boost sample; selection and MC verification required, relatively low tau cross section |

The [DELPHI setup guide](https://opendata.cern.ch/docs/delphi-getting-started) recommends short/extended short analysis data for post-reconstruction fixes. Read and accept the data access rules before use. [Official container instructions](https://opendata.cern.ch/docs/delphi-guide-docker) provide CERNLIB/dstana and example code for preserved ZEBRA-based data. Avoid assuming ROOT directly reads these files. Docker on Windows is not tested by the documentation; use a Linux environment or validated WSL2. A local workstation with 16 CPU cores and 128 GB RAM can stream files sequentially; provision at least ~200 GiB free disk for the selected samples, container, outputs and MC; do a single-file smoke test first. GPU not required for initial extraction. No download requested or performed by this report.

## Local-agent work packet: T01–T05

1. **T01 access and provenance:** read policy and sample records, pin chosen processing versions, container image digest, calibration/conditions, complete file indexes, checksums and licensing. Inspect a tiny official example before bulk download. Stop if geometry, beam/run energy or required track covariance cannot be extracted.
2. **T02 reference reproduction:** reproduce a published LEP1 tau lifetime method from [DELPHI full report](https://arxiv.org/abs/hep-ex/0410010) using an agreed data subset plus matching response MC and systematic controls. Export raw and corrected observables separately to columnar data with an explicit schema. Do not mix 1-prong and 3-prong formulas.
3. **T03 matched-domain expansion:** look for compatible LEP2 simulation at same run energy, geometry and reconstruction, with the [LEP2 tau selection note](https://cds.cern.ch/record/2627673/files/2000_147_phys_869.pdf) as starting point. Control ISR, two-photon and electroweak backgrounds, energy spectrum and alignment. No duplicate data across versions. Use published example calibrations and blinding protocol.
4. **T04 sensitivity:** before unblinding freeze momentum ranges, nuisance parameters, event selection, precision target and all exclusion rules. Compare reference fit with a model allowing a boost-dependent proper lifetime. Blind-inject into simulated samples, profile acceptance and length/energy-scale uncertainty, verify recovery and false-positive control. If years are perfectly correlated with boosts, allow year effects and diagnose rank; do not claim a unique boost slope.
5. **T05 decision:** publish all fitted bins, covariance, selection effects, missing inputs, reference reproduction status, independent review and negative results. Treat low statistics as a failed precision gate. This is one mechanism and a test conditional on the reconstruction physics. Four-cell contrasts across two mechanisms still require matched preparations.

This path is complementary to LHCb custom ntuples and NA62 permission-based acquisition. It is not a mandate to replace or duplicate those other analyses.
