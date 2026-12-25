# The theory on one page

**Status: a proposal, not a confirmed theory.** Unpublished and not peer reviewed. It is a way of putting known physics together, plus one optional hypothesis that can be left out: ΔΛ = 0, which needs a closed universe. Every number below comes from a proof in this repository, and the proofs run before every release of this document.

## The principle

A statement about the world is **objective** exactly when it stays the same under every admissible change of description. Einstein's relativity is this principle for one change, coordinates. The proposal is that five changes belong together: coordinates, units, the reference clock, the labelling of a history, and the renormalisation scale. Read as a selection rule, it says that **an objective theory contains no absolute structure except the causal class.**

## What follows

- **Time is broken scale.** The trace of the energy-momentum tensor, T, measures how far matter is from having no scale. Integrated along a history, −T counts Compton ticks: ∫(−T) d⁴x = Σ m τ = ħ × (Compton phase) (P1). A massless particle has T = 0 and no proper time (P3). For a whole isolated body whose size stays bounded (with non-negative energy density and causal energy flow), the accumulated trace divided by Mc² is the proper time of its centre of energy, up to an endpoint term (O2); this says nothing about its parts. A bound clock reads its whole mass, binding included, when its own gravity is negligible (E6; E6b for hydrogen, E6d for the Dirac electron). For a self-gravitating one the trace integral is Mc² − 6∫PN dV (E10).
- **Einstein is recovered.** General relativity is this theory with the mass ratios v/M_Pl and Λ_QCD/M_Pl frozen and Λ taken as measured (E1 to E7). Every test of general relativity is passed wherever the bounds N2 and N5 hold and any universal scale field is within E8b.
- **One new observable (O6).** If v/Λ_QCD varies, kinds of matter keep different time and fall differently. Today the drift is below 1.04 × 10⁻¹⁶ per year (N5). The ²²⁹Th nuclear clock is expected to be much more sensitive than an atomic clock, by a factor not yet established (N6). A free field with a linear coupling cannot have shifted v/Λ_QCD by more than about 2 to 3 × 10⁻⁶ since recombination (N7). The Damour–Nordtvedt attractor allows about 3 × 10⁻⁴, as an estimate for one coupling (N8). With a linear coupling, a shift at the percent level needs a field that loses its energy: a decaying field with a lifetime between about 0.37 Myr and 0.8 Gyr would do, and its products are allowed if its coupling per reduced Planck mass is d > 0.026, at the price of a universal coupling tuned to about 2 × 10⁻⁸ (N9, N10). Decay through gravity is about 100 orders of magnitude too slow (N11), so such a field would need a hidden sector. *Noted (2026-12-25): this is not enough. Free fall toward the Sun excludes that coupling and tuning, unless an unspecified hidden sector, decay products included, screens the field (notes at N4 and N10 in [theory.md](theory.md)).* A quadratic coupling needs no decay (N12), but not every bound on it has been checked.
- **The closure (O5): local form, global form optional.** Under vacuum-energy sequestering, Λ = κ⟨T⟩/4 + ΔΛ (C5). With ΔΛ = 0, the global form, Λ is fixed by the history of matter. Space must then be closed (H5, H6), and the present acceleration must be transient. If that transient has decayed by the turnaround (H8's assumption), the constant part of Λ is below 0.42 % of the observed value. With ΔΛ free, the closure adds nothing to general relativity's cosmology. The theory takes the local form as its base and keeps ΔΛ = 0 as a named optional hypothesis; both are laid out in [decision-o5.md](decision-o5.md).

![The principle, its five changes of description, how general relativity sits inside it, what objectivity adds, and where the correspondence stops.](figures/correspondence-map.svg)

## In equations

Natural units (ħ = c = 1) unless shown. Each line names the proposition that proves it.

Time is accumulated scale breaking, for any motion of point matter (P1):

$$\int (-T)\,\mathrm{d}^4x \;=\; \sum_i m_i\,\tau_i \;=\; \hbar\,\Phi_{\text{Compton}}$$

A stationary, isolated bound system reads its whole mass, binding included, when its own gravity is negligible (E6; E6b, E6d for hydrogen). With self-gravity the trace integral is Mc² − 6∫PN dV, short of its mass by about 2|W| (E10):

$$\int (-T)\,\mathrm{d}^3x \;=\; M c^2$$

Two origins of mass give one observable: the mass ratio of two kinds of matter moves only with v/Λ_QCD (S2), and free fall follows the local scale (S3):

$$\mathrm{d}\ln\frac{m_A}{m_B} \;=\; (f_A - f_B)\,\mathrm{d}\ln\frac{v}{\Lambda_{\mathrm{QCD}}}, \qquad f \;=\; \frac{\partial \ln m}{\partial \ln v}, \qquad \mathbf{a} \;=\; -c^2\,\nabla \ln m$$

The closure, with ΔΛ free (local, the base) or ΔΛ = 0 (global, optional) (C5):

$$\Lambda \;=\; \frac{\kappa}{4}\,\langle T \rangle \;+\; \Delta\Lambda$$

A black hole's lifetime counted in its own Compton ticks, with S its Bekenstein–Hawking entropy and g its emission coefficient (E5c):

$$N_{\text{ticks}} \;=\; \frac{S^2}{64\pi^2 g}$$

At a singular end only a bound is objective (H11); an effective bounce turns the cutoff into physics (H12):

$$\Lambda_{\text{res}}(\rho_{\text{cut}}) \;<\; \Lambda_{\text{edge}}, \qquad H^2 = \frac{\rho}{3}\left(1 - \frac{\rho}{\rho_c}\right) \;\Rightarrow\; \rho_{\text{cut}} = 4\rho_c$$

## Where the theory is silent

At singularities, results depend on a cutoff. By the principle (change 5) only what survives every cutoff is objective, and that is a bound: the residual Λ stays below the value at which the history still recollapses (H11). An effective bounce turns the cutoff into a physical density, 4ρ_c (H12). Starting the history with inflation does not help: the bang end is generically kinetic (H13). The Planck regime, quantum fields in general and black-hole interiors are stated edges (correspondence.md, section 4).

## How it can fail

- A drift or a free-fall difference above the bounds of N2 and N5 would not end O6: it would be the effect O6 describes. N7 and N8 limit particular fields; a larger shift since recombination would count against those fields, not against O6.
- The two-origin model: detected clock drifts or free-fall differences that no single d ln(v/Λ_QCD) explains.
- In the global form only: a measured Ω_K > 0 beyond errors, or a dark energy that stays constant for good.
- Anywhere: a contradiction between two rows of the dictionary (correspondence.md, section 5), or a proof that fails. The suite runs on every change.
