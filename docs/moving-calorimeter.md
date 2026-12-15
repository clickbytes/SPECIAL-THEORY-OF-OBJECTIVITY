# A moving calorimeter and the finite-time limit of E6

Research note, 2026-12-15. This checks the scope of [E6](correspondence.md) in flat spacetime. It does not promote a new proposition to the proof register or identify a biological clock with a stress integral.

## What changes when a cup is heated?

Idealize a 0.250 kg receiver with net rest-energy gain Q = 83,680 J. This resembles heating water from 20 to about 100 °C at one atmosphere with constant specific heat, before evaporation. Actual constant-pressure heat includes expansion work. Q here is defined by the invariant mass change, including the container and retained energy. Ignore container mass for the numerical example.

At β = 0.999999 relative to the lab, γ ≈ 707.106958. Write U = Mc² and E = γU before absorption. Applying the invariant relation to the receiver before and after equilibrium gives

    (E + ΔE)² − (pc + cΔp)² = (U + Q)².

| Fully absorbed input | Lab ΔE | Lab ΔK = ΔE − Q |
|---|---:|---:|
| Opposite pulses equal in the initial receiver frame, fixed velocity | 59,170,710.24 J | +59,087,030.24 J |
| Opposite pulses equal in the lab, fixed momentum | 118.34 J | −83,561.66 J |
| One head-on pulse | 59.17 J | −83,620.83 J |
| One pulse from behind | 118,341,361.31 J | +118,257,681.31 J |

All four cases add Q/c² ≈ 0.931066 ng. For fixed velocity ΔE = γQ and Δp = γvQ/c². A co-moving battery loses this exact four-momentum in an ideal recoil-free transfer. The whole isolated apparatus has unchanged total mass. At fixed momentum the receiver slows and ΔE = Q(2U+Q)/(√(E²+Q(2U+Q))+E). For a single pulse ΔE = (Q+Q²/(2U))/[γ(1±β)] with plus for head-on incidence. Bulk kinetic energy can change through physical transfer. Changing observers alone cannot cause boiling.

The differential identity dE = v dp + dU/γ separates the fixed-momentum derivative 1/γ from the fixed-velocity derivative γ. For a separable classical Hamiltonian H = F(p,U), U = M₀c² + H_internal, every internal observable A independent of center variables and explicit time obeys dA/dt = F_U {A,H_internal}. Universality here follows from the assumed shared coupling. See [Krause and Lee](https://arxiv.org/abs/1608.03253) and [Einstein's opposite pulses](https://courses.physics.ucsd.edu/2023/Fall/physics2d/einstein19052.pdf).

## The whole apparatus during heat transfer

Now M denotes the invariant mass of the isolated whole, including source, walls and fields. Assume signature (−,+,+,+), x⁰ = ct, symmetric conserved stress-energy, finite moments, timelike total four-momentum and vanishing weighted boundary flux. Use constant-t slices of one inertial frame. Define energy density e = T⁰⁰, momentum density gᵢ = T⁰ⁱ/c, total energy E, momentum P, energy centroid X = ∫x e d³x/E and V = dX/dt = c²P/E.

    G = ∫(x−X)·g d³x
    L = ∫(−tr(T)) d³x                (negative spacetime trace)
    dG/dt = ∫ Σᵢ Tⁱⁱ d³x − V·P
    L = E − V·P − dG/dt = Mc²/γ_V − dG/dt
    (∫ L dt + G₂ − G₁)/(Mc²) = Δt/γ_V.

The third line follows by integrating momentum conservation by parts. The right side of the final line is the proper time of the energy centroid. Equal endpoint G suffices for the uncorrected interval identity. No claim follows for an open cup with omitted surface forces or for an individual transition phase. Instantaneous L depends on the slicing. See [Gaite, before Eq. 21](https://arxiv.org/pdf/1306.0722) and [Giulini on Laue's theorem](https://arxiv.org/abs/1808.09320).

## What is actually bounded?

Assume nonnegative e and causal energy flux. Let u = c²g/e where e > 0 and use energy-weighted averages. Define R² = ⟨|x−X|²⟩. Continuity gives R dR/dt = ⟨(x−X)·(u−V)⟩ = c²G/E. Cauchy–Schwarz and ⟨|u−V|²⟩ ≤ c²−|V|² yield

    |V|² + (dR/dt)² ≤ c²   (R > 0)
    |G| ≤ McR
    |∫ L dt/(Mc²) − Δt/γ_V| ≤ (R₁ + R₂)/c.

For endpoint radii at most 10 cm the last bound is 0.667 ns. It bounds an estimator, not a physical clock error. R measures spatial spread. At constant R the interior may still change rapidly.

Two equal opposite light pulses starting together in their center frame have M > 0, R = ct, L = 0 and G = Et. They saturate the bound. Confinement requires including the walls. A second counterexample removes the objection that the pulses disperse.

## A bounded counterexample to instantaneous monotonicity

Set c and the support radius to one, s = max(1−r²,0), f = s⁴, ω = 1000. Define a symmetric tensor

    T⁰⁰ = 1.5 f + 0.02 s² + (∇²f) cos(ωt)/ω²
    T⁰ⁱ = (∂ᵢf) sin(ωt)/ω
    Tⁱʲ = −δᵢⱼ f cos(ωt).

The tensor is continuously differentiable across the boundary. Differentiating cancels both divergences. Inside, ∇f = −8x s³ and ∇²f = (72r²−24)s². With density ρ, flux j and isotropic pressure p, ρ−|p|−2|j| ≥ 0.5 f + (0.02−16/ω−48/ω²)s² ≥ 0. This suffices for the dominant energy condition since ρ−j·b ≥ |j−pb| for |b| ≤ 1.

Volume means of s² and f are 8/35 and 128/1155. The Laplacian integrates to zero. At cos(ωt) = −1 the mean negative trace is 0.02 × 8/35 − 1.5 × 128/1155 ≈ −0.16166. Thus the raw accumulated trace decreases on part of a cycle. The endpoint correction vanishes over a full period. This is a kinematic counterexample under the listed assumptions. No equation of state or microscopic realization is asserted. It does not describe water or reversed biological aging.

## Reproduction and open work

Run **python analysis/moving_calorimeter.py** from the repository root with Python 3.10+ and the standard library. The 13 checks cover the four balances, moving packets, exact radial averages, and illustrative controls for phase shares and annual modulation. The latter are explained in the [companion note](https://github.com/clickbytes/time-matters/blob/main/reviews/moving-calorimeter.md). These are algebra and model checks. No fit or physical measurement is performed.

Further work requires a specified matter law, explicit boundary terms for an open subsystem, and a map from the integrated quantity to an observable clock phase. Quantum states and curved backgrounds remain open.

### Related external research intake (2026-12-15)

[Middle Ground / Pressure research note](pressure-radiation-stress.md): exploratory external evidence, constraints, negative results and proposed follow-up; no new native claim or completed gate.
