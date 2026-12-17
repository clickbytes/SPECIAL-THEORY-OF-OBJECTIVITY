# Material Time continuation — laboratory data audit (2026-12-18)

**Status:** retrospective summary-data and figure-source reproduction, educational collider selection diagnostic. No raw-data-based independent measurement of time dilation or accepted theory change.

## 1. Xe-124: nuclear level lifetime at two beam speeds, not two independent clocks

Chester et al., [preprint, sections 3, 5 and Table 3](https://arxiv.org/abs/nucl-ex/0601002), report a recoil-distance experiment with an excited Xe-124 beam emerging at beta=0.278(1) and slowed by a foil to beta=0.178(1). The 354 keV nuclear transition supplies two Doppler-separated peak intensities. The downstream survival amplitude is varied by the **upstream gap**, so both peaks share an upstream lifetime constraint. The downstream boost does not give a second independent decay-length estimate. Equation (3) already uses the SR conversion D=beta*c*gamma*tau; it is not raw lifetime evidence. Their stated D=5.6 (+0.8/-0.6) mm, tau=64 (+10/-8) ps. The paper derives beam speed from the photon Doppler shift, so that procedure is not a Lorentz-law-independent speed calibration.

Our [fixed retrospective analysis](xe124_protocol.md) of five published rounded normalized low-energy intensities gives D=5.669 mm, profile approximately [5.029,6.342] mm (delta chi-square=1, diagonal Gaussian approximation). Lab mean lifetime 68.026 ps, SR-rest equivalent 65.344 ps. Removing the infinity (background-only) row yields D=6.477 mm instead. This illustrates the influence of background constraints. The 2004 lower-speed comparison [Saha et al.](https://doi.org/10.1103/PhysRevC.70.034313) quotes tau=67.5±1.7 ps in the Chester paper; it also uses recoil-distance spectroscopy and has an [erratum](https://doi.org/10.1103/PhysRevC.71.039902) whose text was not accessible here. Saha's thesis [Table 7.1](https://kups.ub.uni-koeln.de/1246/1/Dissertation.pdf#page=54) independently lists 67.5(17) ps. This is a quoted reference, not a proven independent stopped-state measurement.

Conditional comparison fixing D=beta*c*tau_ref*gamma^k, with Gaussian penalties for beta and tau_ref, gives chi-square 2.465 (k=0) and 2.537 (k=1), a difference of -0.072. The quoted measurement cannot distinguish these two slopes; k=0 is not a complete alternative dynamical theory. No inference of anomaly. The scan's gamma ratio 1.02441 would produce only a 2.44% differential if the downstream rate were independently resolved. Study an independently scanned downstream observation distance and two randomized beam energies with geometric flight timing and separate loss/repopulation controls.

[Python](xe124.py) · [results](xe124-results.json)

## 2. Th-229: experimental frequency and decay time in a millimetre solid

Huang et al., [Nature, 7 October 2026](https://doi.org/10.1038/s41586-026-11122-1) ([full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC13686941/)), use thorium nuclei embedded in calcium fluoride. TS1: 1.09 mm diameter, 4.94 mm length, mean Th concentration 2.2e17/cm^3. They report fluorescence following excitation of the QU structure, tau=631(2) s, and an in-loop frequency lock on QR line b with a fixed-white-frequency-noise amplitude ~5e-13 at 1 s. The lifetime and frequency are NOT measured under a controlled speed change; QU and QR are different subsets of the nuclear spectral manifold. Some fluorescence spectra use the earlier lifetime fixed in their fit; such derived measurements do not count as independent evidence.

The publicly linked [figure source dataset v1](https://doi.org/10.6084/m9.figshare.33386191.v1) (landing page CC BY 4.0) was actually obtained. Fig2 and Fig3 archives verified against the repository's published MD5; SHA256 in JSON. No third-party data or code republished here. Independent implementation reads only the figure-source CSVs (not original photon events, servo logs or unbinned repeated-run counts).

| Diagnostic | Source | Reproduction / sensitivity |
| --- | ---: | ---: |
| 3001 displayed decay rate points; tau | 631.1455±1.8175 s | OLS 634.4668±2.5096 s nominal iid; HAC lag 30 s 3.1114 s |
| Same displayed data using reported marginal error weights | — | 637.5488±2.0981 s nominal conditional; reduced chi-square 1.483, HAC lag 30 s 3.5460 s |
| Prespecified time-window changes (both methods) | — | 629.17–648.36 s; errors increase for shorter windows |
| Four Fig3 fixed -1/2 log-weighted amplitudes | source fit parameters | all four reproduced to relative tolerance 1e-10 |
| Optimized TS1 Fig3 amplitude | 4.86074873387e-13 | identical numerically; free slope -0.5825 is descriptive only |

The first lifetime fit is near the source result but **not an exact reproduction of the published estimator**. Fig2 README states fitting code is not provided. Error estimates, averaging/repetition counts and weights at the original-event level are missing; we cannot determine the reason for the small disagreement. Do not select a convenient time interval. The in-loop result is not independent external time stability; repeated/overlapping Allan points are correlated. No statistical rejection of white noise was performed.

A second contemporaneous system, Toscani De Col et al., [Nature 658, 897–902](https://doi.org/10.1038/s41586-026-11084-4), ([full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC13686927/)), continuously compares to a Yb+ ion clock. The measured day-scale stability is near 1e-15, but different-day reproducibility is ~5e-13 and reported thermal coefficient is 1.8 kHz/K at 295 K for the chosen line. Its publicly listed [Zenodo data](https://zenodo.org/records/23341251) were not acquired: endpoint returned HTTP 403. This is separate apparatus; do not combine it with the Huang lifetime as a paired clock observation.

[protocol](th229_protocol.md) · [Python](th229_reproduce.py) · [results](th229-results.json)

## 3. LHCb D0: a real detector-data stress test

The [CERN Open Data record](https://opendata.cern.ch/record/lhcb-401), DOI:10.7483/OPENDATA.LHCb.E7EJ.JUWR, CC0, was obtained from its file link. CERN metadata claims 53,948 events, but the checksummed file contains 91,583 entries in each of two identical nonempty ROOT TTree cycles (the other cycle is empty). They are candidate entries, not necessarily distinct events. Of 152 named branches only D0_MINIPCHI2, D0_PT, D0_MM and D0_TAU have data. Four filled array hashes match across cycles; not double counted. Full P/PX/PY/PZ, PV/SV, time errors, event IDs and daughter information are empty. This confirms and strengthens the data gate: the file cannot give an independent boost or raw flight interval.

The [Masterclass lesson](https://lhcb-outreach.web.cern.ch/lhcbinternationalmasterclasses/d0-lifetime/) explicitly demonstrates signal/background and impact-parameter selection; the sample is derived for education, not a fully calibrated analysis. The [retrospective fixed stress test](lhcb401_protocol.md) uses approximate sideband subtraction and a finite-window exponential mean estimator in a proper-time-like tuple field D0_TAU. Units provisionally inferred from conventional MeV and ns tuple values and Masterclass UI; full data dictionary not retrieved. Inclusive D0 reference 410.3±1.0 fs ([PDG 2026 summary](https://ccwww.kek.jp/pdg/2026/tables/rpp2026-sum-mesons.pdf)); do not optimize cuts to this number.

Same file, same pT interval 2.5–20 GeV, same 0.2–5 ps and sidebands:

| IPCHI2 upper cut | net candidates | diagnostic lifetime (fs) |
| --- | ---: | ---: |
| 5 | 15,476 | 386.7±3.7 |
| 20 | 22,218 | 373.4±3.2 |
| 100 | 24,740 | 391.3±3.6 |
| none | 27,154 | 486.4±5.6 |

These nominal errors condition on independent candidates, flat symmetric mass-background transfer and no acceptance/resolution model; those assumptions are unverified. Examined 64 fixed combinations of cuts, pT intervals, time windows and sidebands. The large variation is a selection/background/production diagnostic, not a measurement of dilation variation. pT is NOT total momentum nor a monotone proxy for speed in all events. The lesson describes secondary D0 contamination; the available IP variable may affect sample composition. Nothing in these numbers identifies a physical rate change versus detector/selection effects. No endorsement by CERN or LHCb. For a real boost test seek full P and independently reconstructed flight path with trigger efficiency, run/event identity, prompt/secondary controls, true-momentum resolution and MC/control samples.

[Python](lhcb401_audit.py) · [results](lhcb401-results.json)

## Reproduction

From this directory, acquire published archives (no external source code executed), use Python 3.12, numpy, scipy; for ROOT use uproot 5.7.9 and its dependencies.

```sh
curl -fL https://ndownloader.figshare.com/files/68503591 -o fig2.zip
curl -fL https://ndownloader.figshare.com/files/68503594 -o fig3.zip
curl -fL https://opendata.cern.ch/record/lhcb-401/files/MasterclassData.root -o MasterclassData.root
python xe124.py > xe124-results.json
python th229_reproduce.py > th229-results.json
python lhcb401_audit.py > lhcb401-results.json
```

All files are publication-source/educational data checks, not a new physical theory test. Preserve the existing claims, negative results and gates.
