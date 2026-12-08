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
    L["L1 to L6 read; two in full text only in part<br/>see discharge-literature.md"]:::warn
    G1a{"G1a direction"}:::done
    G1b{"G1b does nucleation<br/>change ΔΛ?"}:::warn
    G1c["G1c walls in ⟨T⟩: w = −2/3,<br/>x = 10/9 ≠ 1 (H14, proved)"]:::done
  end
  A1a["Down: yes. KW 2023 eq. 24, 25 (own arithmetic);<br/>HKL 2026: down-tunnelling only, up is<br/>suppressed by e^(−ΔS)"]:::done
  A1b["Not established. KW 2023 eq. 21: the step comes from<br/>the flux term. Whether the sequestering ratio of<br/>fluxes ΔΛ changes is not found in the text read"]:::warn

  subgraph S2["Stage 2: the calculation that decides"]
    R1["R1/R2 rate: B = 27π²T⁴/(2Δρ³);<br/>Γ = H₀⁴ needs B = 555"]:::done
    G2a{"G2a natural?"}:::done
    R3["R3 percolation: the transition redshift<br/>differs across the sky by (1+η)/(1−η)"]:::done
    G2b{"G2b what does the observer see?"}:::done
  end
  A2a["Passed: T^(1/3) = 2.5 meV for a full step,<br/>the same scale as ρ_Λ^(1/4) = 2.2 meV.<br/>Bubbles nucleate 0.4 mm wide.<br/>Open price: the flux strength F ≈ (4 TeV)²<br/>has its own energy, 10⁶¹ ρ_Λ"]:::warn
  NEG4["NEG-4 (estimate): one O(1) step cannot be<br/>isotropic; η ~ O(1) at percolation<br/>⇒ factor ~3 in transition redshift"]:::lose
  SMALL["Many small steps (δ ≪ 1): a smooth decaying<br/>vacuum energy; w_eff ≥ −1 (H13)"]:::done

  subgraph S3["Stage 3: data (BAO only)"]
    D["D1 to D3: DR2 distances, flat ΛCDM validated;<br/>CPL and a step-down fitted"]:::done
    G3{"G3: Δχ² against CPL"}:::done
  end
  WHY["BAO-only, h·r_d free: CPL Δχ² = 4.7, step-down 2.9<br/>(both for 2 extra parameters); not distinguishable.<br/>No CMB, no SNe"]:::warn

  subgraph S4["Stage 4: synthesis"]
    F1["O5: discharge does not by itself<br/>rule between the forms (G1b open)"]:::warn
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
| D2 | The transcribed DR2 BAO table (seven bins) gives flat ΛCDM Ω_m = 0.297, h·r_d = 101.55 Mpc, χ² = 10.5 for 13 data and 2 parameters. The published fit is 0.2975 ± 0.0086 and 101.54 ± 0.73 (eq. 17). D_V recomputed from D_M and D_H agrees to 4 × 10⁻⁴. | **checked**; the table came from a model summary of the page, not verbatim | `analysis/discharge_bao_fit.py`, `test_bao_fit_reproduces_the_published_lcdm_point` |
| D3 | BAO only, flat, h·r_d free: CPL χ² = 5.8 (Δχ² = 4.7, w₀ = −0.18, wa = −2.7); a smooth step down of ρ_DE (δ ≤ 3, 0.1 ≤ z_s ≤ 1.5) χ² = 7.7 (Δχ² = 2.9, δ = 0.62 at the edge z_s = 0.1; z_s ≥ 0.8 gives no gain). Not distinguishable with 13 data. | **computed** | same script |
| R3 verdict | Near percolation the nearest bubble is at a distance of the order of the elapsed time, so η ~ O(1) and a single O(1) step shows up at redshifts differing by a factor of about 3 across the sky. That is not a homogeneous step. | **estimate**, not a Coleman–De Luccia calculation | – |

## Stop criteria, and what happened

| Gate | Written before | Outcome |
|---|---|---|
| G1a | stop if discharge can only raise Λ | not triggered: down-tunnelling is the allowed direction |
| G1b | no O5 claim if ΔΛ stays constant | **not decided**; no claim to O5 is made |
| G2a | stop if the tuning is worse than Λ itself | not triggered at the level of T; the flux sector is the open price |
| G2b | stop if only a mosaic of bubbles results | triggered for a single large step (NEG-4); a patchwork of small steps remains |
| G3 | step-down must not fit worse than CPL by Δχ² > 4 | not triggered: step-down 2.9 against CPL 4.7 over ΛCDM; no preference between them |

## Conclusion at this point

1. **Discharge has no observable of its own at the level of w(z).** BAO alone cannot tell a step from CPL (D3). Either it is one large step, which makes the transition anisotropic, or it is many small steps, which is a decaying vacuum energy with w ≥ −1 that the CPL fits cover. Its value is that it gives a mechanism, with a tension at the meV scale, for a transient that the global form of O5 needs.
2. **It does not decide O5.** Whether nucleation changes the sequestering constant ΔΛ is the open question (G1b), and the answer is in the reading, not in more data.
3. **The curvature half of the bet recovered.** With dynamical dark energy allowed, the 2.1σ pull to open space (decision-o5.md) is gone. The global form is not refuted by DESI DR2.

## What would reopen it

- A full text reading of Kaloper–Westphal 2023 sections 4 and 5, Kaloper 2018 appendix A and the sequestering papers on whether the flux-ratio constant is changed by a nucleation (G1b).
- A Coleman–De Luccia calculation in an expanding background (the estimate of R3 is flat-space geometry).
- Stage 3 with the CMB distance priors (θ*, ω_b, ω_bc: only θ* was found, 100θ* = 1.04110 ± 0.00053, unverified) and the supernovae. Those are what give CPL its 2.8 to 4.2σ, so the BAO-only comparison above is weaker than the published one.
- A published limit on the direction dependence of the transition redshift.
