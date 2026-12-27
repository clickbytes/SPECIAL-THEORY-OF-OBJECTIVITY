# Decision: the form of O5

**Status: the theory takes the local form as its base and keeps the global form as a named optional hypothesis. The comparison below is kept as its record; its recommendation was not followed.** (review.md R12; plan.md step 1.)

O5 in its global form says that the vacuum curvature is fixed by the history of matter. Vacuum-energy sequestering comes in two forms, which are one equation with one constant (C5, from Kaloper, Padilla, Stefanyszyn and Zahariade 2016, eqs. 9 and 10):

  Λ = κ⟨T⟩/4 + ΔΛ.

| | **Global form: ΔΛ = 0** | **Local form: ΔΛ free** |
|---|---|---|
| What it is | Kaloper and Padilla 2014. Two global constraints; the 4-volume must be finite. | KPSZ 2016. The same cancellation of vacuum energy, from local 4-forms; ΔΛ is a ratio of fluxes, "to be fitted to observations". |
| Relation to GR | GR plus one global equation (E4) | exactly GR with a free Λ, plus the cancellation of the vacuum energy of matter loops (E4) |
| The universe | must be closed (H5, H6) and must recollapse | any curvature; may expand for ever |
| Today's acceleration | almost all of it must be a transient that decays before the turnaround (H8: the constant part is below 0.42 % of the observed Λ) | may be ΔΛ itself |
| The sign of the constant part | fixed by the history: negative for fluids with p ≤ ρ/3 (C3, Avelino 2014); positive with a light scalar and a high cutoff (H10) | free |
| What the principle can say at the singular ends | a cutoff-independent bound (H11), with a physical cutoff in one model (H12) | nothing is needed: ΔΛ absorbs it |
| Refuted by | a measured Ω_K > 0 beyond errors (open space, k < 0; Ω_K = −k/(aH)², so closed space has Ω_K < 0); a dark energy that stays constant (w = −1) for good; a universe that does not recollapse (the last two cannot be shown by any finite record) | nothing cosmological; the two-origin model behind O6 can fail if several clock drifts or free-fall differences do not fit one d ln(v/Λ_QCD) (theory.md, "What would count against the two-origin model") |
| Status of O5 | a prediction | a cancellation without a prediction |
| Results that count as predictions | H1 to H12, C3, C4, C6, and everything in the other column | E1 to E7, O6 with N2 to N11, the cancellation C1 |

## What each choice commits the theory to

- **Global.** The theory makes two cosmological bets beyond GR: space is closed, and the present acceleration ends. Only the first is open to measurement now (Ω_K); today's w(z) does not test the second, since the closure allows the change to come later. A robust detection of Ω_K > 0 (open space) would end the theory in this form; a flat universe can only be approached, never confirmed, so the test is one-sided. Planck 2018 with BAO allowed it (Ω_K = 0.0007 ± 0.0019). DESI DR2 with the CMB and w = −1 leans the other way, 2.1σ toward open space; with the dark energy left free that pull is gone (see *The data since*, below).
- **Local.** The theory keeps every result that does not need ΔΛ = 0: the whole correspondence with Einstein (E1 to E7), duration as accumulated scale breaking (P1 to P3), the trace anomaly (A1 to A3), and its one observable, O6 (N2 to N11). It gives up the claim to explain the value of Λ.

## The data since (checked 2026-12-08)

DESI DR2 BAO (arXiv:2503.14738 v3, Phys. Rev. D 112, 083515; Table 5 and Table 6 read in the full text):

| Quantity | Value | What it does to the global form |
|---|---|---|
| Ω_K, DESI + CMB, ΛCDM + Ω_K | (2.3 ± 1.1) × 10⁻³ | the closed region (Ω_K < 0) lies 2.1σ out; DESI itself says it finds no significant preference for non-flat. Not yet "beyond errors", but the first measurement on the wrong side of the bet. H8 at 3σ (Ω_K ≥ −1.0 × 10⁻³) tightens from 0.42 % to about 0.14 % of the observed Λ (u*(−Ω_K)/Ω_Λ, Ω_Λ ≈ 0.70) |
| w₀, w_a, DESI + CMB + SNe | w₀ = −0.84 to −0.67, w_a = −0.62 to −1.09; 2.8σ to 4.2σ over ΛCDM, by SN sample | w₀ > −1 today: dark energy weakening, the direction the global form needs (a transient). It does not show that it decays to zero before the turnaround |

Caveats, not yet resolved here:

- ~~The Ω_K figure assumes w = −1, which the global form denies.~~ Read on 2026-12-08, same paper, Table 5, w₀w_aCDM + Ω_K block: 10³Ω_K = 1.1 ± 1.3 (DESI + CMB + Pantheon+), 0.6 ± 1.3 (Union3), 0.8 ± 1.3 (DESY5); DESI alone −2 ± 56. All within 1σ of flat and on the open side. H8 at 3σ then bounds the constant part of Λ below 0.38 to 0.45 % of the observed value, back at the earlier 0.42 %. The paper states that freeing Ω_K does not move w₀ and w_a toward ΛCDM. `proofs/discharge.py::p0_gate_dynamical`.
- CMB alone (Planck PR4 likelihoods) pulls the other way, 10³ Ω_K = −8.7 (+6.2/−5.6) [search summary, not read].
- DESI DR2 Results IV (arXiv:2607.27410, abstract only) gives 2.7σ (DESI + CMB) and 3.2σ (with SNe) for w₀w_a; its Ω_K was not read.

So, corrected: **the curvature pull against the global form exists only if the dark energy is a constant.** With the dark energy free, as the global form requires, closed space is not disfavoured and the w(z) data are compatible with the transient but do not test it. DESI DR2 does not refute the global form. These numbers change neither column's proofs. The question of whether the transient can be a vacuum that steps down is worked in [discharge-plan.md](discharge-plan.md): a discharge changes the flux that ΔΛ is made of, so it belongs to the local form, and a late step fits the data half as well as CPL.

## What the electron literature and the crossing add (2026-12-16, SIRA K173, R178; written before the decision)

- **The crossing.** DESI's extended dark-energy paper (arXiv:2503.14743, text) says models without a crossing cannot yet be ruled out; flat thawing models trail w₀w_a by 7.8 to 14.9 in χ² (our subtraction of its Table 3), and reconstructions that assume no parametrisation also cross near z ≈ 0.5. The minimal global form (a negative constant plus fields with w ≥ −1, H13) cannot cross. So in flat space it costs 4 to 15 in χ² against CPL (3.6 to 8.5 for the late step-down fitted here).
- **What closes the gap in the literature.** (i) Curvature: Dinda and Maartens fit thawing quintessence in a curved background as well as w₀w_a; they call the models "open", and their Figure 5 (the realistic model oTQR) gives an initial curvature 10⁶Ω_Ki = 7.3 (+3.9/−3.4), positive, which converts (our arithmetic: initial redshift ≈ 1100 from their Ω_ri = 0.244, not stated in the text) to Ω_K0 ≈ +3.4·10⁻³ (+1.8/−1.6), open, about 2σ from flat. The global form allows only closed space (Ω_K < 0): this route is not available to it. DESI's own Ω_K for ΛCDM + Ω_K is on the open side (2.3 ± 1.1 · 10⁻³), and the H₀ world cup II gives Ω_K = 0.0015 ± 0.0016 for the electron-mass model. (ii) A varying electron mass: with Smith et al., thawing dark energy plus Δm_e/m_e ≈ 1 % trails CPL + m_e by about 1.5 to 3 in χ². N12 shows a quadratic coupling can carry such a shift without a hidden sector (window 7·10⁻³⁰ to 5·10⁻²⁹ eV for the free field, which has onset factor 3/2; the equivalence-principle bound is not yet shown to hold, SIRA V185 and M187). *Noted (2026-12-25): computed since; free fall is passed only for part of the unknown phases (row N12 of [theory.md](theory.md), third note).* *Noted (2026-12-27): the upper error quoted above for Dinda and Maartens is misquoted. Figure 5 of the source (arXiv:2504.15190v3, page 4) prints 10⁶Ω_Ki = 7.3 (+3.0/−3.4), not +3.9. The conversion Ω_K0 = (Ω_Ki/Ω_ri)·Ω_r0·(1+z_i)², with their Ω_ri = 0.2440 and 1+z_i ≈ 1100, then gives Ω_K0 ≈ +3.3·10⁻³ (+1.35/−1.5), not +3.4·10⁻³ (+1.8/−1.6). It is still open and about 2σ from flat (2.15 with the lower error); the centre moves from 3.1 to 3.5·10⁻³ as the assumed 1+z_i goes from 1066 to 1137. The source prints no present-day curvature and no significance for it. Its potential is a positive inverse power of the field, which never decays and never lets space recollapse, so that fit stands next to the global form and does not contain it (EUREKA R612 and its review; STO-CORR-08 in [FINDINGS.md](../FINDINGS.md)).*
- **What this does to the choice.** These data did not decide it. For the optional global form, the test now has three parts that can be fitted together (thawing dark energy with a negative constant, closed space, Δm_e at recombination; SIRA M181, not yet run). If any of the fits needs open space or a crossing, the minimal global form loses and the local form (C5) remains.

## Recommendation (Claude's, not the author's)

Adopt the **global form as the theory's main statement**, and keep the local form as the declared fallback. The reasons, in the order of the repository's rules:

1. Only the global form makes O5 refutable. The local form makes it an accounting identity.
2. Every proved result stays proved under either choice. The choice changes which results count as the theory's predictions, not which are true.
3. The fallback is not *ad hoc*: it is the same equation with one constant freed (C5). If the global bets fail, the theory loses its claim about Λ and keeps everything else.

Status: local form taken (see the top); results that depend on the global one stay marked.
