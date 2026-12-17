# Charged-kaon lifetime tensions: 1969–2024 and the NA62 route

Status: source screen and exploratory scalar calculation. No new empirical analysis or Lorentz-violation claim. In this focused search, a seemingly anomalous measurement is retained together with the original uncertainty and its known limitations.

## Historical cross-check (R02/R09)

[Bachelor thesis, primary 2024](https://inspirehep.net/literature/2802969) and the [1977 Bailey article](https://doi.org/10.1038/268301a0) highlight the value of time-of-flight/attenuation data. Bailey's Table 3 gave a charged-kaon rest-minus-flight contrast 0.9 +/- 0.3 percent at gamma approximately 3.38/4.17; this was a literature comparison, not a CERN kaon experiment. Its pion comparison gave -2.5 +/- 0.9 percent, based on historical measurements. The [D1-092 primary-data screen](https://github.com/clickbytes/time-matters/blob/main/directions/d1-duration/stored-ion-rates/pion-muon.md) already documents the more precise TOF pion result 26.02 +/- 0.04 ns and independent stopped-pion reference 26.04 +/- 0.05 ns, which agree. Do not equate older tension with a replicated discrepancy.

| Charged-kaon experiment | Condition / method | Published mean proper lifetime (ns) |
| --- | --- | ---: |
| [Lobkowicz 1969](https://doi.org/10.1103/PhysRev.185.1676) | Attenuation of 1.6 and 2.0 GeV/c beams; absolute lifetime ancillary to charge-ratio test | 12.272 +/- 0.036 (PDG) |
| [Ott and Pritchard 1971](https://doi.org/10.1103/PhysRevD.3.52) | Stopped positive kaons | 12.380 +/- 0.016 |
| [KLOE 2008](https://doi.org/10.1088/1126-6708/2008/01/073) | Phi-factory, decay length and time methods with correlated average | 12.347 +/- 0.030 |
| [PDG compiled inputs](https://pdgprod.lbl.gov/pdgprod/pdgLiveJson/DataBlock.action?home=MXXX020&node=S010T) | Multi-experiment average, not independent of those rows | 12.379 +/- 0.021 (error scaled by 1.9) |

The old beam/stopped difference is 0.108 ns, 2.74 nominal combined standard deviations if errors independent. KLOE vs stopped: 0.033 ns, 0.97 nominal SD. Other stopped-target measurements also scatter. PDG still lists the old beam input in the included group at the accessed listing. Preserve this distinction rather than claiming the measurement was removed.

The [INFN working-group reanalysis note](https://www.lnf.infn.it/wg/vus/content/tau_lobko.pdf) describes large residuals and questions the detector daughter-count correction, finds fits without that correction near 12.37–12.39 ns (fit-only uncertainties), and identifies possible pion contamination. The [companion uncertainty note](https://www.lnf.infn.it/wg/vus/content/tau-errors.pdf) also questions understated systematic errors in multiple old inputs. These are expert working notes, not an independent experiment or official retraction. This is a credible instrumental explanation with no confirmed reproducible boost effect yet.

## 2024 NA62 thesis: a particularly useful research lead

[Full text](https://inspirehep.net/files/e669effc5166bedef97dcbe4eb638ccf), Díaz Rodarte, UASLP, supervised by J. Engelfried. Bachelor thesis, not collaboration-approved precision lifetime publication. Read pp. 49–53 (Tables 11–12, Fig. 44–45, conclusions) and appendix (fit function, simulation-based acceptance, histogram fit). Also [2022 predecessor thesis](https://www.ifisica.uaslp.mx/~jurgen/MarianaSegura-Lic.pdf) from the same research group: fit-window sensitivity, not independent replication.

The 2024 work uses real data, nominal charged-kaon momentum and simulated acceptance. It explores three decay modes. The full muonic-channel fit (105–178 m) is poor (chi-square/ndf 2396/144, candidate 9.571 +/- 0.010 ns). A selected 159–169.5 m sub-range for the muonic channel gives 11.28 +/- 0.25 ns with chi-square/ndf 1.055. Neighboring fit windows give different central values; some share events. The two hadronic channels were judged unreliable due to window dependence. The thesis calls for improved treatment of simulation and systematic errors before a definitive result. Neither 11.28 nor 9.571 ns is a completed physical lifetime determination.

Using the 1971 independent reference, 11.28 ns is 8.885% lower, corresponding to 4.39 nominal SD **only** if all errors are independent and complete and selection of the window ignored. These conditions do not hold; no physical significance is assigned. Do not use the average of overlapping fit windows as independent repetitions.

## Quantitative acceptance identifiability

At p=74.85 GeV/c (Fig. 44), with [PDG 2024 mass](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-charged-kaon-mass.pdf) 493.677 MeV/c², u=p/(mc)=151.617; gamma=151.621 conditional on SR dispersion. The nominal standard decay length L0=c*u*12.380 ns=562.72 m. An 11.28 ns proper lifetime corresponds to L1=512.72 m.

Suppose the true decay-position density before correction is proportional to exp(-z/L0), and a residual efficiency factor after correction is exp(s*z). At fixed p this is exactly indistinguishable in shape from exp(-z/L1) if s=1/L0-1/L1 = -0.00017330/m. Over 10.5 m this is a relative residual efficiency change of -0.1818%, and over 73 m it is -1.2571%. This is a required hypothetical slope, not a measurement of actual efficiency. A good exponential chi-square in one short window cannot distinguish the two models.

For ideal accepted independent events with known acceptance and free normalization, the conditional truncated exponential has per-event Fisher information for log L of 1 - x² exp(x)/(exp(x)-1)² with x=W/L. At W=10.5 m, L=562.72 m, information is 2.90e-5; attaining fractional SE 0.25/11.28 around the reference would need about 70.2 million accepted events in that interval under this ideal shape-only model. W=73 m gives 1.45 million. This is a planning check, not an assertion about actual NA62 counts, bin weights or uncertainties. Exact binned normalized-shape equality verified with [code](kaon_acceptance.py) and [output](kaon-acceptance.json). Result is deterministic, no random draws and no thesis data files accessed.

## Next step / decision gate

Request access to the data and MC histograms from the two thesis analyses with permission; seek event-level momentum/momentum error, vertex, decay channel, trigger, year, run and selection, plus uncertainty and correlation models for acceptance. Separate generation, reconstructed and control-sample populations. Check lifetime-generation assumptions in MC; reweight jointly in z and p, and verify efficiency with independent controls. Fit raw counts with joint response and background model, not an arbitrary selected range. Freeze window, year/channel splits and equivalence margin before evaluation. Cross-validate by year/channel and blind the injected lifetime. A modern independent high-boost kaon measurement would complement existing low-boost measurements. No validated new data are currently available here. No claim promoted.
