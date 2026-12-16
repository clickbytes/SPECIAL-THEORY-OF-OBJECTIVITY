# The theory on one page

**Status: a proposal, not a confirmed theory.** Unpublished and not peer reviewed. Every number below comes from a proof in this repository, and the proofs run before every release of this document.

## The principle

A statement about the world is **objective** exactly when it stays the same under every admissible change of description. Einstein's relativity is this principle for one change, coordinates. The proposal is that five changes belong together: coordinates, units, the reference clock, the labelling of a history, and the renormalisation scale. Read as a selection rule, it says that **an objective theory contains no absolute structure except the causal class.**

## What follows

- **Time is broken scale.** The trace of the energy-momentum tensor, T, measures how far matter is from having no scale. Integrated along a history, −T counts Compton ticks: ∫(−T) d⁴x = Σ m τ = ħ × (Compton phase) (P1). Light has T = 0 and carries no duration (P3). A bound clock reads its whole mass, binding included, when its own gravity is negligible (E6; E6b for hydrogen, E6d for the Dirac electron). A self-gravitating one reads Mc² − 6∫PN dV (E10).
- **Einstein is recovered.** General relativity is this theory with the mass ratios v/M_Pl and Λ_QCD/M_Pl frozen and Λ taken as measured (E1 to E7). Every test of general relativity is passed wherever the bounds N2 and N5 hold.
- **One new observable (O6).** If v/Λ_QCD varies, kinds of matter keep different time and fall differently. Today the drift is below 8.4 × 10⁻¹⁷ per year (N5). The ²²⁹Th nuclear clock is about 10⁴ times more sensitive (N6). A free field cannot have shifted v/Λ_QCD by more than about 2 × 10⁻⁶ since recombination (N7). The Damour–Nordtvedt attractor allows about 2 × 10⁻⁴, as an estimate for one coupling (N8). A shift at the percent level needs a field that loses its energy: a decaying field with a lifetime between about 0.37 Myr and 0.8 Gyr would do, and its products are allowed if its coupling is d > 0.026, at the price of a universal coupling tuned to about 4 × 10⁻⁸ (N9, N10). Decay through gravity is about 100 orders of magnitude too slow (N11), so such a field would need a hidden sector.
- **One open choice (O5).** Under vacuum-energy sequestering, Λ = κ⟨T⟩/4 + ΔΛ (C5). With ΔΛ = 0, the global form, Λ is fixed by the history of matter. Space must then be closed (H5, H6), and the present acceleration must be transient. If that transient has decayed by the turnaround (H8's assumption), the constant part of Λ is below 0.42 % of the observed value. With ΔΛ free, the theory is exactly general relativity for cosmology. The choice is laid out in [decision-o5.md](decision-o5.md) and belongs to the author.

![The principle, its five changes of description, how general relativity sits inside it, what objectivity adds, and where the correspondence stops.](figures/correspondence-map.svg)

## In equations

Natural units (ħ = c = 1) unless shown. Each line names the proposition that proves it.

Time is accumulated scale breaking, for any motion of point matter (P1):

$$\int (-T)\,\mathrm{d}^4x \;=\; \sum_i m_i\,\tau_i \;=\; \hbar\,\Phi_{\text{Compton}}$$

A stationary, isolated bound system reads its whole mass, binding included, when its own gravity is negligible (E6; E6b, E6d for hydrogen). With self-gravity it reads Mc² − 6∫PN dV, short of its mass by about 2|W| (E10):

$$\int (-T)\,\mathrm{d}^3x \;=\; M c^2$$

Two origins of mass give one observable: the mass ratio of two kinds of matter moves only with v/Λ_QCD (S2), and free fall follows the local scale (S3):

$$\mathrm{d}\ln\frac{m_A}{m_B} \;=\; (f_A - f_B)\,\mathrm{d}\ln\frac{v}{\Lambda_{\mathrm{QCD}}}, \qquad f \;=\; \frac{\partial \ln m}{\partial \ln v}, \qquad \mathbf{a} \;=\; -c^2\,\nabla \ln m$$

The closure, with its one open choice, ΔΛ = 0 (global) or free (local) (C5):

$$\Lambda \;=\; \frac{\kappa}{4}\,\langle T \rangle \;+\; \Delta\Lambda$$

A black hole's lifetime counted in its own Compton ticks, with S its Bekenstein–Hawking entropy and g its emission coefficient (E5c):

$$N_{\text{ticks}} \;=\; \frac{S^2}{64\pi^2 g}$$

At a singular end only a bound is objective (H11); an effective bounce turns the cutoff into physics (H12):

$$\Lambda_{\text{res}}(\rho_{\text{cut}}) \;<\; \Lambda_{\text{edge}}, \qquad H^2 = \frac{\rho}{3}\left(1 - \frac{\rho}{\rho_c}\right) \;\Rightarrow\; \rho_{\text{cut}} = 4\rho_c$$

## Where the theory is silent

At singularities, results depend on a cutoff. By the principle (change 5) only what survives every cutoff is objective, and that is a bound: the residual Λ stays below the value at which the history still recollapses (H11). An effective bounce turns the cutoff into a physical density, 4ρ_c (H12). Starting the history with inflation does not help: the bang end is generically kinetic (H13). The Planck regime, quantum fields in general and black-hole interiors are stated edges (correspondence.md, section 4).

## How it can fail

- A composition-dependent drift of v/Λ_QCD above the bounds of N2 and N5 (or, once the nuclear clock has measured it, of N6) would rule out O6 as stated. So would a shift since recombination larger than N7 and N8 allow, unless the field that carries it decays.
- In the global form only: a measured Ω_K > 0 beyond errors, or a dark energy that stays constant for good.
- Anywhere: a contradiction between two rows of the dictionary (correspondence.md, section 5), or a proof that fails. The suite runs on every change.
