# Vacuum discharge: plan, tree and status

**Question.** Can the transient part of today's dark energy be a vacuum that is held up and steps down by membrane nucleation (a *discharge*), and does that settle the fork of O5 ([decision-o5.md](decision-o5.md))?

The working rule behind the plan is the owner's: first a small problem where the principle gives a number, then the unknown, with the failure criteria written before the calculation. Proofs: [`proofs/discharge.py`](../proofs/discharge.py). Literature: [discharge-literature.md](discharge-literature.md). Status below is of 2026-12-08.

## Tree with status

Green: done, passed. Red: the branch ended negative (the reason is a number). Yellow: open or not run.

```mermaid
flowchart TD
  Q["Question<br/>Is the transient dark energy a vacuum that<br/>discharges in steps, and does it decide O5?"]:::root

  subgraph S0["Stage 0: warm-up with a number"]
    E0a["H13: negative constant + fields with w ≥ −1<br/>⇒ w_eff ≥ −1 (proved, tested)"]:::done
    E0c["Prior art: Gómez-Valent and González-Fuentes<br/>2508.00621 (known idea)"]:::done
  end

  subgraph SP["Parallel track P0"]
    P0["Ω_K with w₀, w_a free<br/>DESI DR2 + CMB + SNe"]:::done
    PW["10³Ω_K = 0.6 to 1.1 ± 1.3, within 1σ of flat.<br/>The 2.1σ pull to open space of ΛCDM+Ω_K<br/>disappears. H8 bound: 0.14 % → 0.38 to 0.45 %"]:::done
  end

  subgraph S1["Stage 1: literature as a gate"]
    L["L1 to L6: L2 to L5 now read in full text (PDF),<br/>see discharge-literature.md"]:::done
    G1a{"G1a direction"}:::done
    G1b{"G1b does nucleation<br/>change ΔΛ?"}:::done
    G1c["G1c walls in ⟨T⟩: w = −2/3,<br/>x = 10/9 ≠ 1 (H14, proved)"]:::done
  end
  A1a["Down: yes. KW 2023 eq. 24, 25 (own arithmetic);<br/>HKL 2026: down-tunnelling only, up is<br/>suppressed by e^(−ΔS)"]:::done
  A1b["Yes, in the local form only. Kaloper 2018: flux Q = Nq,<br/>a discharge changes Q and so Λ, and does not spoil the<br/>sequestering of QFT vacuum energy. The global form<br/>(ΔΛ = 0) has no flux-changing membranes"]:::done

  subgraph S2["Stage 2: the calculation that decides"]
    R1["R1/R2 rate: B = 27π²T⁴/(2Δρ³);<br/>Γ = H₀⁴ needs B = 555"]:::done
    G2a{"G2a natural?"}:::done
    R3["R3 percolation: the transition redshift<br/>differs across the sky by (1+η)/(1−η)"]:::done
    G2b{"G2b what does the observer see?"}:::done
  end
  A2a["Passed: T^(1/3) = 2.5 meV for a full step,<br/>the same scale as ρ_Λ^(1/4) = 2.2 meV.<br/>Bubbles nucleate 0.4 mm wide.<br/>Open price: the flux strength F ≈ (4 TeV)²<br/>has its own energy, 10⁶¹ ρ_Λ"]:::warn
  NEG4["NEG-4 (estimate): one O(1) step cannot be<br/>isotropic; η ~ O(1) at percolation<br/>⇒ factor ~3 in transition redshift"]:::lose
  SMALL["Many small steps (δ ≪ 1): a smooth decaying<br/>vacuum energy; w_eff ≥ −1 (H13).<br/>Corrected below: frozen today for |q| < 1"]:::warn

  subgraph S3["Stage 3: data (BAO only)"]
    D["D1 to D3: BAO + CMB priors + Pantheon+,<br/>flat ΛCDM, CPL, step-down fitted"]:::done
    G3{"G3: Δχ² against CPL"}:::done
  end
  WHY["Full: CPL Δχ² = 7.2, step-down 3.6 (2 extra parameters each).<br/>The step prefers z_s = 0.3, δ = 8 %; it is not excluded<br/>and not preferred over CPL"]:::done

  subgraph S4["Stage 4: synthesis"]
    F1["O5: discharge lives in the local form;<br/>it cannot be the transient of the global form"]:::done
    F2["BETS.md row"]:::done
    F3["dessert: same bubble calculation,<br/>another vacuum (pointer in LOG)"]:::done
  end

  Q --> E0a --> E0c
  Q --> P0 --> PW
  E0c --> L --> G1a --> A1a
  L --> G1b --> A1b
  L --> G1c
  A1a --> R1 --> G2a --> A2a --> R3 --> G2b
  G2b --> NEG4
  G2b --> SMALL
  SMALL --> D --> G3 --> WHY
  A1b --> F1
  NEG4 --> F1
  WHY --> F1
  PW --> F2
  F1 --> F2 --> F3

  classDef root fill:#1f3a5f,color:#fff,stroke:#1f3a5f
  classDef done fill:#d8f3dc,stroke:#2d6a4f
  classDef lose fill:#fde2e4,stroke:#9d0208
  classDef warn fill:#fff3bf,stroke:#b08900
```

## Results, with how each was obtained

| # | Result | Kind | Where |
|---|---|---|---|
| H13 | A negative constant plus any components with ρ_i > 0 and w_i ≥ −1 has w_eff ≥ −1 wherever ρ > 0. | **proved** (symbolic), idea known | `discharge.h13_*` |
| H14 | A wall network has w = −2/3; the closure ratio x(−2/3) = 10/9 ≠ 1, and x = 1 only at w = −1. Defects of dimension p have w = −p/3. | **proved** | `discharge.h14_*` |
| P0 | With w₀, w_a free, DESI + CMB + SNe give 10³Ω_K = 1.1 ± 1.3 (Pantheon+), 0.6 ± 1.3 (Union3), 0.8 ± 1.3 (DESY5). H8 at 3σ then bounds the constant part of Λ below 0.38 to 0.45 % of Λ_obs; with ΛCDM + Ω_K it was 0.14 %. | **imported** (DESI DR2 Table 5, read in the full text), bound **computed** | `discharge.p0_closed_space_bound` |
| R2 | A full step (Δρ = ρ_Λ) with Γ = H₀⁴ needs B = 555 and a tension T^(1/3) = 2.5 meV (0.8 meV for a 1 % step). Critical radius 0.4 mm (1 % step: 1.2 mm), against a Hubble radius of 1.3 × 10²⁶ m. | **computed** from the thin-wall exponent (KW 2023 eq. 3, HKL 2026 eq. 4.4), gravity ignored | `discharge.r1_*`, `r2_*` |
| R2 caveat | The wall thickness (~1/T^(1/3), about 0.08 mm) is within a factor of about 5 of the radius: the thin-wall form is marginal. | **open** | – |
| R2 price | The weak-gravity bound Q/T ≥ 1/√(8π)M_Pl gives Q ≥ 1.3 × 10⁻³⁶ eV², so the flux strength F = Δρ/Q ≥ 1.9 × 10²⁵ eV² ≈ (4 TeV)². Its energy F²/2 is about 10⁶¹ ρ_Λ and must itself be cancelled (that is sequestering's job, not shown here). | **computed**, conditional on KW eq. 14 | `discharge.r2_wgc_*` |
| R3 | A wall is the future light cone of the nucleation point. An observer inside, at η = d/a, sees the past light cone cross it at look-back (a² − d²)/(2(a + d cos θ)); longest/shortest = (1 + η)/(1 − η) = 3 at η = 1/2. | **proved** (geometry, flat space) | `discharge.r3_crossing_ratio` |
| D2 | BAO alone: the transcribed DR2 table gives flat ΛCDM Ω_m = 0.297, h·r_d = 101.55 Mpc (published 0.2975 ± 0.0086 and 101.54 ± 0.73, eq. 17); D_V from D_M, D_H agrees to 4 × 10⁻⁴. | **checked**; the table came from a model summary, not verbatim | `analysis/discharge_bao_fit.py` |
| D3 | BAO + Planck 2018 distance priors (R, l_A, ω_b; Chen, Huang, Wang 2018 Table 1, wCDM block, read verbatim) + Pantheon+ (1590 SNe, z > 0.01, no Cepheid calibration, M marginalised); flat. χ²: ΛCDM 1420.2 (BAO 12.1, CMB 2.4, SN 1405.7; Ω_m = 0.302, h = 0.685). CPL 1413.0, Δχ² = 7.2 (w₀ = −0.86, w_a = −0.50; DESI's own DESI + CMB + Pantheon+ gives −0.84, −0.62). Step-down 1416.6, Δχ² = 3.6 (δ = 0.08, z_s = 0.30, h = 0.677). Profile over z_s: Δχ² = 3.0, 3.6, 1.3, 0.0 at z_s = 0.15, 0.3, 0.5, ≥ 0.8. | **computed** | `analysis/discharge_full_fit.py` |
| D3b | The same with the DES-SN5YR Dovekie supernovae (1820 SNe, STAT+SYS inverse covariance, M marginalised): ΛCDM 1649.5 (Ω_m = 0.302, h = 0.685); CPL Δχ² = 10.4 (w₀ = −0.82, w_a = −0.62; about 2.9σ, near DESI's published 2.8 to 4.2σ for DES-based combinations); step-down Δχ² = 6.2 (δ = 0.079, z_s at the lower bound 0.1, h = 0.674). | **computed** | `discharge_full_fit.py ... des` |
| D3c | The same with Union3 (UNITY1.5, compressed to 22 nodes, inverse covariance): ΛCDM 42.8; CPL Δχ² = 13.3 (w₀ = −0.69, w_a = −0.97; DESI's own 3.8σ for this sample); step-down Δχ² = 8.5 (δ = 0.16, z_s at the bound 0.1). | **computed** | `discharge_full_fit.py ... union3` |
| D3d | The bound z_s ≥ 0.1 is binding. With z_s ≥ 0.03: Union3 Δχ² = 8.6 (δ = 0.18, z_s = 0.08), DES-Dovekie 7.1 (δ = 0.12, z_s = 0.03), BAO alone the same trend. Ratio step/CPL over the four data sets: 0.5 (BAO), 0.5 (Pantheon+), 0.6 (DES), 0.64 (Union3). | **computed** | same script, `ZS_MIN` |
| D3e | Direction test (`analysis/discharge_dipole.py`): GLS fit of ΛCDM residuals of Pantheon+ (full STAT+SYS covariance) to a + b·n̂. 0.01 < z < 0.06 (N = 567): Δχ² = 8.8 for 3 dof, \|b\| = 0.035 mag; z < 0.1 (630): 10.4, 0.039 mag; z < 0.15 (715): 7.0, 0.032 mag; z < 0.3 (1096): 4.1, 0.025 mag. Direction RA ≈ 50°, Dec ≈ 30° to 40°. In H₀ terms 1.4 to 1.8 %. | **computed** | same |
| D3f | Check of the compressed CMB priors with Planck 2018 plik-lite (TTTEEE, ℓ ≥ 30, plus the two low-ℓ TT bins; `planck-lite-py`) and CAMB 2.0.5 spectra at the Pantheon+ best-fit late-time parameters of each model; A_s, n_s, τ (prior 0.054 ± 0.007) and A_planck (prior 1 ± 0.0025) minimised, ω_b, Ω_m, h and the dark-energy parameters held. χ²(plik-lite): ΛCDM 594.46, CPL 590.14, step 594.01. So CPL − ΛCDM = −4.32 and step − ΛCDM = −0.45, against −1.8 and +1.6 from the compressed priors. | **computed** | `analysis/discharge_planck_lite.py` |
| D3g | Replacing the compressed-prior CMB term by plik-lite in the Pantheon+ totals (late parameters not re-minimised, so these are lower bounds on the gain): CPL Δχ² ≈ 7.2 + 2.5 = 9.7; step-down ≈ 3.6 + 2.1 = 5.7. Ratio step/CPL 0.59. | **computed** (arithmetic on D3, D3f) | – |
| D3h | The same dipole fit with the redshift **before** the Pantheon+ peculiar-velocity correction (zCMB) and after it (zHD, which uses the 2M++ reconstruction of Carr et al. 2022): z < 0.06: Δχ² = 42.0 → 8.8, dipole 0.086 → 0.035 mag (4.0 → 1.6 % in H₀); z < 0.1: 43.2 → 10.4, 0.085 → 0.039 mag; z < 0.15: 35.0 → 7.0; z < 0.3: 27.1 → 4.1. The direction of the residual moves from (RA, Dec) ≈ (35°, 50°) to ≈ (50°, 30°). | **computed** | `analysis/discharge_dipole.py` |
| D3i | The full Planck set that does not need `clik`: low-ℓ TT, low-ℓ EE, plik-lite TTTEEE and lensing, in Cobaya's native Python versions (data from CobayaSampler/planck_native_data), with CAMB, at the same late-time parameters; A_s, n_s, τ, A_planck minimised (A_planck prior in the objective). ΛCDM 1017.29 (A_planck = 1.0006), CPL 1013.56, step 1016.59. CPL − ΛCDM = −3.73, step − ΛCDM = −0.70 (compressed priors: −1.8, +1.6; plik-lite alone: −4.3, −0.45). The step enters CAMB as a tabulated w(a), PPF. | **computed** | `analysis/discharge_planck_cobaya.py` |
| D3j | Totals with the D3i CMB term in place of the compressed priors (Pantheon+; late parameters held, so lower bounds): CPL Δχ² ≈ 7.2 + 1.9 = 9.1, step-down ≈ 3.6 + 2.3 = 6.0. Ratio 0.65. | **computed** (arithmetic on D3, D3i) | – |
| D3k | Joint fit with the **unbinned** Planck NPIPE CamSpec TTTEEE likelihood (Cobaya native Python; 9915 data points, 9 nuisance parameters free) plus low-ℓ TT and EE, lensing, DESI BAO and Pantheon+, every late-time and nuisance parameter free in one minimisation (`analysis/discharge_joint_camspec.py`, scipy minimiser with Planck covmat). The official `clik` tarball was tried first: the Planck Legacy Archive returned HTTP 503, and `clik` needs a C build not attempted here. First attempts failed in instructive ways: BOBYQA gave spreads of 6236 to 6456 for ΛCDM alone, a positive w passed to CAMB crashed the step run, and starting the nested models away from the ΛCDM minimum gave minima above ΛCDM (an impossible result for nested models, caught and used as a check). Final, with nested models started exactly at the ΛCDM minimum: −log posterior ΛCDM 6191.44 (four restarts 6191.4 to 6193.6), CPL 6190.52 (w = −0.89, w_a = −0.34), step-down 6191.55. **Δχ²(CPL − ΛCDM) = −1.8, Δχ²(step − ΛCDM) ≈ 0.** Starts from the compressed-prior best fits end higher (CPL 6193.97, step 6192.56), so the minimiser's reliability is about ±3. | **computed** | same script |
| D3m | MCMC for the same joint likelihood (`analysis/discharge_joint_mcmc.py`, Cobaya mcmc, one chain per model, about 30 to 60 minutes). First run (proposal scales 1 % of the start value): **useless**, the CPL and step chains never left their start (w = −1.003 ± 0.006), and I wrongly reported the processes as stopped while they were still running; killed afterwards. Second run with physical proposal scales (0.05 and 0.2 for w and w_a, 0.03 and 0.1 for δ and z_s), discarding the first third: CPL w = −0.98 ± 0.03, w_a = −0.02 ± 0.08 (1859 samples, lowest −log posterior 6193.6); step δ = 0.047 ± 0.03, z_s = 0.29 ± 0.05 (3028 samples, lowest 6193.3). **Indicative only, and for CPL superseded by D3o**: one chain each, the R−1 test (one chain, split) did not reach its threshold, the lowest values sit above the minimiser's 6190.5 and 6191.6. What it does say: the CPL posterior is centred within 1σ of ΛCDM (w = −1, w_a = 0), the step amplitude is 1.6σ from zero and not preferred, in line with D3k. No Bayes factor. | **indicative, not converged** | same script |
| D3n | Four independent chains each for CPL and step (`analysis/discharge_joint_mcmc.py`, eight processes in parallel, about 40 minutes), Gelman–Rubin on the second half of each chain. **Not converged**: the chains hold 100 to 870 samples each and R̂ = 3.5 to 4.0 (CPL w, w_a) and 15 to 34 (step), against the 1.05 needed. Eight parallel processes ran at about a quarter of the single-chain speed. A converged run is a matter of hours on a machine with free cores, not of method; the single-chain D3m values stay marked indicative. | **not converged** | same script |
| D3o | **Converged MCMC for CPL** (`analysis/discharge_joint_mcmc.py`, four independent chains of 4300 to 5500 samples each, second half of each chain, about 2 hours with four processes). Gelman–Rubin R̂ = 1.005 (w), 1.008 (w_a), 1.051 (H0). Posterior: w = −0.860 ± 0.048, w_a = −0.47 ± 0.19, correlation −0.87, H0 = 67.58 ± 0.56; P(w > −1) = 1.00, P(w + w_a < −1) = 0.997. Lowest −log posterior per chain 6191.5 to 6191.8 (ΛCDM minimiser 6191.4, CPL minimiser 6190.5). **This corrects D3m**, which said the CPL posterior was centred within 1σ of ΛCDM: that was the burn-in phase of a single chain; once the chains left the start, the posterior moved to the same region as the compressed-prior fit (w = −0.86, w_a = −0.50). The ΛCDM point (−1, 0) lies about 2.4σ from the posterior mean by a two-dimensional Gaussian approximation, which overstates it for this banana-shaped posterior; the direct best-fit gain stays Δχ² ≈ 1.8 (D3k). So with the unbinned CamSpec likelihood there is a mild, volume-limited preference for w_a < 0, not the 9 of plik-lite, and not zero. The step-down has no converged chain; its D3m values stay indicative. | **computed**, CPL only | same script |
| D3q | **Converged MCMC for the step-down** (four fresh chains, 4331 samples each in the second half, R̂ = 1.018 for δ, 1.016 for z_s, 1.007 for H0; supersedes the near-converged D3p). Posterior: δ = 0.073 ± 0.040 (95 % interval 0.004 to 0.157; P(δ < 0.02) = 11 %, P(δ > 0.1) = 25 %), z_s = 0.46 ± 0.27 (95 % 0.14 to 1.2), H0 = 67.66 ± 0.49. Lowest −log posterior per chain 6192.1 to 6193.0 (ΛCDM minimiser 6191.4). Reading: the step amplitude is about 1.8σ from zero with a broad posterior and z_s is only weakly constrained; **the step is allowed, not demanded**, in line with D3k. | **converged** | same script |
| D3p | **MCMC for the step-down, near convergence** (four chains of 6700 to 9800 samples each, second half, about 5 hours with four processes). Gelman–Rubin R̂ = 1.026 for δ, **1.115 for z_s, 1.085 for H0**: δ has converged, z_s and H0 have not reached 1.05, so this is not a converged result. Posterior: δ = 0.064 ± 0.040 (95 % interval 0.006 to 0.154; P(δ < 0.02) = 12 %, P(δ > 0.1) = 20 %), z_s = 0.40 ± 0.26 (poorly constrained, as expected: when δ is small z_s means little), H0 = 67.77 ± 0.48. Lowest −log posterior per chain 6191.8 to 6193.1 (ΛCDM minimiser 6191.4). Reading: the step amplitude is about 1.6σ from zero, the same weak preference as the minimiser's Δχ² ≈ 0 for the step in D3k suggests, and the posterior is broad. **The step is allowed, not demanded; z_s is not determined by the data.** | **near-converged (δ only)** | same script |
| D3l | What D3k says: with the unbinned NPIPE CamSpec likelihood the preference for dynamical dark energy in this data combination is about 2 (CPL) and none (step), against about 9 and 6 with plik-lite (D3i, parameters held). The CMB likelihood choice matters at the level of the whole effect. Both are within the ±3 of the minimiser, but the sign of the difference is the same in every start tried. Consequence for the discharge: **there is no preference for the step with the better CMB likelihood.** The step is allowed, not demanded, and the earlier gains (D3 to D3j) should be read as an upper range. | **computed**, with the caveat above | – |
| D3 caveats | Compressed CMB priors; checked against the fuller likelihood (D3f, D3i), which changes the CPL and step gains by about +1.9 and +2.3 and not the ranking. The official `clik` code and the unbinned plik likelihood were not run (plik-lite stands in, and its nuisance parameters are the calibration only); the late-time parameters were not re-minimised inside the CMB likelihood; r_d from a fitting formula [memory]; Pantheon+ without the SH0ES calibrators (it enters only the H₀ tension, not this comparison); Union3 not fetched. With Pantheon+ the CPL gain (7.2, about 2.1σ) is below DESI's 2.8σ, with DES-Dovekie (10.4) it is at it. With DES the step prefers z_s at the lower bound 0.1 and Δχ² = 6.2: the step is the more favoured the more the supernovae favour dynamical dark energy. | – | – |
| D4 | The step prefers a late, small drop: ρ_DE about 8 % higher before z ≈ 0.3. In that regime the anisotropy of R3 is not O(1) in amplitude: δH/H ≈ ½ Ω_DE δ ≈ 3 %, modulated in redshift by (1 + η)/(1 − η). That is a prediction, not yet compared with a published limit. | **estimate** | – |
| R2b | In the regime \|q\| > 1 the decay rate saturates: Kaloper–Westphal 2023 eq. 37 (read in full text), S ≈ 27π²T⁴/2(Δρ)³, "the decay rate saturates for a broad range of Λ". With Γ constant per 4-volume and H falling, Γ/H⁴ ∝ H⁻⁴ grows with time, so a discharge is naturally late. It still needs one number, T^(1/3) ≈ 2.5 meV, and that is the coincidence relocated, not solved (dimensionally T^(1/3) ~ ρ_Λ^(1/4) is what B ≈ 555 gives). Our case has \|q\| = 4M²Δρ/3T² ~ 10⁶⁰ ≫ 1 (own arithmetic from eq. 24, 25), so eq. 37 is the right regime. | **computed** | – |
| R2c | KW's electric bound is printed as Q/T ≥ √G_N (eq. 14) and used as M_Pl Q/T ≥ 1 (eq. 39, 44); section 4 says it ignores the factor 8π ≈ 5. With M_Pl Q/T ≥ 1: Q ≥ 6.6 × 10⁻³⁶ eV², F ≈ 4 × 10²⁴ eV² ≈ (2 TeV)²; with eq. 14, (4 TeV)². Same order. | **checked** | – |
| R3 verdict | Near percolation the nearest bubble is at a distance of the order of the elapsed time, so η ~ O(1) and a single O(1) step shows up at redshifts differing by a factor of about 3 across the sky. That is not a homogeneous step. | **estimate**, not a Coleman–De Luccia calculation | – |

## Stop criteria, and what happened

| Gate | Written before | Outcome |
|---|---|---|
| G1a | stop if discharge can only raise Λ | not triggered: down-tunnelling is the allowed direction |
| G1b | no O5 claim if ΔΛ stays constant | **decided (full texts)**: a discharge changes the flux Q and with it Λ, in the local form; the global form has no such membranes. So the discharge belongs to the local column of O5 |
| G2a | stop if the tuning is worse than Λ itself | not triggered at the level of T; the flux sector is the open price |
| G2b | stop if only a mosaic of bubbles results | triggered for a single large step (NEG-4); a patchwork of small steps remains |
| G3 | step-down must not fit worse than CPL by Δχ² > 4 | not triggered: 3.6 against 7.2 over ΛCDM (the sharp step gets half of CPL's gain) |

## Conclusion at this point

1. **At the level of w(z), discharge is allowed but not preferred, and with the unbinned NPIPE CamSpec likelihood not even weakly (D3k, D3l).** A late step (8 %, z_s 0.1 to 0.3) fits half to 60 % as well as CPL with the compressed and plik-lite CMB terms (D3, D3b, D3i). Only a single step is possible in the Kaloper–Westphal framework (see the correction below). Its own prediction is a few-percent anisotropy of the low-redshift expansion (D4). Either it is one large step, which makes the transition anisotropic, or it is many small steps, which is a decaying vacuum energy with w ≥ −1 that the CPL fits cover. Its value is that it gives a mechanism, with a tension at the meV scale, for a transient that the global form of O5 needs.
2. **It does not support the global form.** Discharge needs membranes charged under the 4-forms, whose flux Q = Nq changes (Kaloper 2018, section 3). That is the local form, where ΔΛ is a flux ratio that differs between regions and between discharges. It therefore strengthens the argument of bridges.md (C5) that ΔΛ is not an absolute structure, and it moves the discharge, if real, into the local column of [decision-o5.md](decision-o5.md). The transient of the global form would have to be something else (a decaying field, H7, H10).
3. **The curvature half of the bet recovered.** With dynamical dark energy allowed, the 2.1σ pull to open space (decision-o5.md) is gone. The global form is not refuted by DESI DR2.

## Correction from reading Kaloper–Westphal section 4 in full

The branch "many small steps, a smooth fluid" assumed that the number of steps can be large at today's Λ. In KW 2023 section 4 (PDF text, eq. 36, 46 to 50) it cannot:

- Membranes with |q| < 1 change Λ by tiny amounts, ΔΛ/Λ ~ T/M_UV³ (eq. 50), but their rate is exp(−24π²M⁴/Λ) (eq. 36). For today's ρ_Λ that exponent is 3 × 10¹²², so these discharges are frozen. Λ* = 3(T/4M)² = 8 × 10⁻⁷² eV⁴ for T^(1/3) = 2.5 meV is far below ρ_Λ.
- Only membranes with |q| > 1 act at today's Λ (here |q| ~ 10⁶⁰). Their rate is uniform (eq. 37, "approximately uniform rate, independent of initial and final cosmological constant values") and their step is not tied to a tiny number: the data pick it, δ ≈ 8 %.

So the two branches of G2b are not equal. The smooth-fluid branch is not available in this framework; the surviving one is a single, small, late step with the anisotropy of D4. That is a sharper statement than "no observable": **in the Kaloper–Westphal setting the discharge predicts a localised step of a few percent in ρ_DE and a few-percent anisotropy**, and the data (Δχ² = 3.6 to 6.2) neither demand nor forbid it.

Khoury–Muntz–Padilla 2026 (text of sections III.2 to V.3 searched and the relevant passage read): no late-time change of Λ and no nucleation; the only time dependence is an early phase transition whose effect is diluted. It is not a source for this plan.

## What the preference for a very late step means

The step wants to be at z ≲ 0.1 with δ = 8 to 18 %, and the preference hardly changes between 0.03 and 0.1. Three readings, none excluded:
1. **A low-redshift calibration mode.** A drop at z ≈ 0 is degenerate with the normalisation E(0) = 1 and the marginalised supernova offset, and the lowest-redshift supernovae are where the known systematics sit. This is the cautious reading, and the first one to rule out.
2. **A nearby wall.** In the geometry of R3 an observer close to a bubble wall sees the crossing at small look-back, in a direction-dependent way. Then a step at z ≲ 0.1 is what a discharge would look like to us, and the test is the direction dependence of the low-z Hubble diagram. This is consistent with the data; it is not evidence.
3. **A real late transient** at the level CPL already finds. The data cannot tell it from 2 with the compressed samples.

The direction test was done (D3e). There is a dipole of 1.4 to 1.8 % in the low-redshift expansion at about 2.2 to 2.4σ, falling as more distant supernovae are added. That is of the size a nearby wall would give (D4 predicted a few percent), and also of the size of the residual peculiar velocities that the Hubble-diagram redshifts leave (a bulk flow of about 250 km/s at z = 0.03 is 0.06 mag). **It does not separate 1 from 2**: it is not significant, and it has a standard explanation that is not excluded. The honest status of the prediction D4 is: not contradicted, not confirmed. The peculiar-velocity test was then done with the field already in the data (D3h): the 2M++-based correction removes about 60 % of the dipole (Δχ² 42 → 9), and what remains, 1.6 to 1.8 % in H₀ at about 2.3σ, is not significant. Reconstruction errors from modes outside the 2M++ volume could still account for it, and a nearby wall could too; the data cannot say which. A sharper test needs the DES and Union3 positions or a velocity-field uncertainty model, not done here.

## Puzzle pieces: what the awkward results turned out to say

- **BAO alone pushed h·r_d to 82 to 91 Mpc (h ≈ 0.6).** Not an error: a degeneracy between the dark-energy shape and h·r_d. The CMB priors and the supernovae remove it (h = 0.677 to 0.685). The same sign shows that a step down in ρ_DE lowers H₀ a little (0.677 against 0.685), so it does not help the Hubble tension.
- **The first step fit ran to z_s = 0.006, δ ≈ 8000.** A drop at z ≈ 0 only rescales the normalisation E(0) = 1: it is a local-calibration degeneracy. It shows that anything at z < 0.1 is untestable with BAO.
- **The weak-gravity bound printed two ways in one paper** (eq. 14 against eq. 39, a factor of about 5) is a stated convention; the conclusion F ~ TeV² does not depend on it.
- **The rate saturates** (R2b): the "when" comes for free, the "how big" does not.
- **DESI's wa upper limit changes between two blocks of Table 5** (< −1.34 against < −1.43): a prior-volume effect of adding Ω_K, not a different result.

## What would reopen it

- Khoury–Muntz–Padilla 2026: the abstract, introduction, section II (the early phase transition) and the whole Discussion (section VII) were read; sections III to VI were read at their openings and in the two vacuum-energy-cancellation subsections (3.B, 5.D); the section IV conclusion was read (eqs 4.30 to 4.32: the scalar ghost mass grows without bound in the Fierz-Pauli limit, healthy branch alpha = mu; the paper itself restricts this to the quadratic action, its footnote 11), and the Planck archive was retried on 2026-12-08 and still returned HTTP 503. Section V.A (eqs 5.1 to 5.23) was read in full and its structure checked: in unitary gauge X = 1/N so the geodesic condition gives N = N(y) (the projectable limit), and the coarea formula sqrt(-g) = sqrt(q)/X follows from the unit-normal lapse 1/X. The paper itself flags that non-linear ghost freedom (Boulware-Deser) is left open (footnote 11). Sections V.B to V.D were read for their logic (not re-derived line by line): the khoron equation, the purely normal constraint stress tensor, and the cancellation of the three vacuum-energy terms in the effective Einstein equation through the leafwise einbein constraint, which fixes the flux constant f. Section VI states that Casimir energies, which depend non-trivially on the circumference L, are NOT cancelled by the mechanism and need a spectral condition; this is the one place where a residual late-time vacuum term could enter, and it is a static one. None of this has a time-dependent or nucleation element, so it feeds no number here. Not re-derived: the algebra of V.B to V.D and the Casimir calculation in VI. ( the khoron equations in V.B and V.C, the Casimir calculation in VI) were not verified here. They concern the static cancellation of vacuum energy and a ghost-free spectrum, not a rate or a time dependence, so they cannot change a number in this plan; a check would be a review of that paper, not of this plan. The Discussion confirms the vacuum energy is cancelled algebraically and statically, with finite winding Casimir terms left over. Kaloper–Westphal 2023 was read from section 3 to the conclusions (section 5), and its conclusions change nothing: the |q| > 1 channels have a uniform rate.
- A Coleman–De Luccia calculation in an expanding background (the estimate of R3 is flat-space geometry).
- A fully converged MCMC for the step-down z_s and H0 (D3p has δ only; D3o has CPL), the same with the same with CamSpec 2021 and the official `clik` if the Planck archive is reachable again, and the DES and Union3 supernovae in the joint fit.
- The dipole test with a model of the reconstruction's errors, and on the DES and Union3 positions.
- A published limit on the direction dependence of the transition redshift.
