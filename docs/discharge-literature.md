# Vacuum discharge: literature

Reading levels, as in [bridges.md](bridges.md). **[full]** the full text was read; **[part]** the text was read in part (stated); **[abstract]** only the abstract or a summary; **[memory]** recalled, not read. The first reading on 2026-12-08 used the arXiv HTML versions (partly verbatim). The PDFs of L2 to L5 were then downloaded and converted with `pdftotext`; the passages cited below (flux quantisation and discharge in L3, bounce regimes and the weak-gravity section in L4) were read in that text. Nothing below rests on the parts not read.

| # | Paper | Level | What it gives here | What it does not give |
|---|---|---|---|---|
| L1 | Brown and Teitelboim 1987, 1988 | **[memory]** | membrane nucleation lowers Λ in steps (the origin) | not read |
| L2 | Kaloper, Padilla, Stefanyszyn, Zahariade 2016, arXiv:1505.01492 | **[full]** (bridges.md §6, 2026-12-07) | ΔΛ = κ²⟨R⟩/4 from flux ratios, "to be fitted" | membranes are not discussed there as dynamics |
| L3 | Kaloper 2018, arXiv:1806.03308 | **[part]**: sections 1 to 3 up to eq. 9 verbatim; then, from the PDF text, the flux quantisation (eq. 9 to 12), the discharge paragraph of the inflation section and the QCD percolation remark | Eq. 4, 7: the residual is a ratio of fluxes; the 4-form must have the usual kinetic sign, else "vacuum instability in the very late universe"; charge quantum q, shift Q → Q + q | a rate. Read in the PDF text: Q = Nq changes by discharge, and discharges "do not spoil the sequester of QFT vacuum energy contributions"; the percolation remark is about bubbles in the QCD transition, not late discharge |
| L4 | Kaloper and Westphal 2023, arXiv:2309.07223 | **[part]**: sections 1 to 3 up to eq. 25 verbatim; then from the PDF text sections 3 to 4.2 (eq. 29 to 53) | eq. 3: Γ ~ exp(−27π²T⁴/2ΔΛ³); eq. 14: electric weak-gravity form Q/T ≥ √G_N; eq. 21, 24, 25: the step Λ_in − Λ_out = (3T²/4M²)q, q < 0 for decay (own arithmetic); a patchwork "of ever smaller constant curvature" | late-time discharge, DESI. Eq. 37: for |q| > 1 the rate saturates; section 4 ignores the factor 8π ≈ 5 in the weak-gravity bound |
| L5 | Khoury, Muntz, Padilla 2026, arXiv:2608.12460 | **[part]**: abstract, sections I to III.1, V.4 to VII verbatim | a different mechanism (bulk dynamics): constants shifts cancel; the vacuum energy is static | no late-time change of Λ, no nucleation, no percolation. Not a source for this plan |
| L5b | Halverson, Khoury, Long 2026, arXiv:2605.05357 | **[full]** (body) | eq. 4.4: B = (27π²/2)T⁴/ΔV³; eq. 4.14, 4.15: Γ = M⁴e^(−B), the vacuum must survive a Hubble time, Γ/H⁴ ≲ 1; only down-tunnelling is considered, up is suppressed by e^(−ΔS) | when transitions happen; DESI; percolation (cited only) |
| L5c | Liu and Padilla, JHEP 10 (2023) 014 | **[abstract]** (search summary) | a single four-form pair addresses the problem like the Kaloper–Westphal model | not read |
| L6 | Akarsu et al. 2026, ΛsCDM: arXiv:2603.09270, 2602.12347, 2608.15167 | **[abstract]** (search summary) | the opposite step: Λ switches from negative to positive at z† > 2.4 (DR2) | up not down; not read |
| L7 | Gómez-Valent and González-Fuentes, arXiv:2508.00621 | **[full text]** (agent reading through a fetch tool, 2026-12-16, SIRA K173) | not prior art for H13: their apparent crossing needs a component with ρ + p < 0, which H13 excludes, and a positive Λ; consistent with H13, not a restatement of it (corrected 2026-12-16; it was listed as prior art). Prior art for H13 is the null energy condition itself, stated for DESI by Gökçen, Akarsu and Di Valentino, arXiv:2602.21169, and Mukherjee, Kumar and Sen, arXiv:2501.18335 [abstract] | read |
| L8 | Dinda and Maartens, arXiv:2504.15190 | **[abstract]** (search summary) | the phantom crossing may be an artefact of the parametrisation | not read |
| L9 | DESI DR2 Results II, arXiv:2503.14738 v3 | **[part]**: Tables 5 and 6, sections VI, VII read verbatim | Ω_K and w₀w_a with and without curvature | the last 16 000 characters (sections IX, X) only as a summary |
| L10 | Guth and Weinberg 1983 | **[memory]** | the percolation parameter ε = 4πΓ/3H⁴ in de Sitter | the form is recalled; used only to name the scale |

## Novelty, honest

- H13 is known in idea (L7) and is not claimed.
- The discharge of a held vacuum as the transient part of the global form of O5, with the numbers T^(1/3) ≈ 2.5 meV, B ≈ 555 and the consequence for the anisotropy of the transition, did not turn up in the searches of 2026-12-08 (four searches; not exhaustive).
- Kaloper–Westphal's patchwork statement (L4, section 1) already contains the percolation difficulty in words. R3 only puts a number on it for a late, single step.

## Data and code used for stage 3

| What | Source | Read or run |
|---|---|---|
| DESI DR2 BAO distances | arXiv:2503.14738 Table IV (model summary of the page, checked by the D_V identity and by reproducing the published flat-ΛCDM fit) | run |
| Planck 2018 distance priors | Chen, Huang, Wang, arXiv:1808.05724 Table 1 (verbatim HTML) | run |
| Planck 2018 plik-lite and low-ℓ TT bins | heatherprince/planck-lite-py (data from the Planck Legacy Archive) with CAMB 2.0.5 | run (D3f) |
| Planck 2018 low-ℓ TT, low-ℓ EE, plik-lite, lensing | Cobaya 3.6.2 native likelihoods, data from CobayaSampler/planck_native_data, with CAMB | run (D3i) |
| Pantheon+ | PantheonPlusSH0ES/DataRelease, STAT+SYS covariance | run |
| DES-SN5YR Dovekie | des-science/DES-SN5YR, `4_DISTANCES_COVMAT` | run |
| Union3 (UNITY1.5) | rubind/union3_release, compressed 22-node file | run |
