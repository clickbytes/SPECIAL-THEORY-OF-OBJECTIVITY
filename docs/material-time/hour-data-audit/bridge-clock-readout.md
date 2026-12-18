# R11/R12 — bridge from subatomic clocks to matter and quantum phase

2026-12-18; synthetic designs and literature, not a new experimental finding.

## Why a moving electron does not need a speed sensor

In SR, a clock's local dynamics is described in the frame local to that system. No particle measures an absolute speed. For an isolated composite two-level system with ground rest mass M, internal energy difference ΔE₀, and shared canonical lab momentum p in two components, mass-energy equivalence gives the excited rest mass M+ΔE₀/c². Its lab energy splitting is

ΔE(p) = sqrt((Mc²+ΔE₀)² + p²c²) − sqrt(M²c⁴ + p²c²).

To first order in ΔE₀/(Mc²), the ratio ΔE(p)/ΔE₀ is 1/γ. The phase evolves at this splitting/hbar. This is a mechanism in ordinary relativistic quantum mechanics, not an information signal propagated to electrons from the surroundings. In a shared-velocity formulation the phase also contains momentum×position; one must not compare only lab energies at different momenta. For an interacting or bound many-body system, the internal Hamiltonian and environment are required; do not model each constituent as an isolated clock with its lab speed and multiply time factors. A chemical concentration, mutation or tissue-age marker is a state variable and can have additional local rates; SR predicts the same proper-time argument of identical local dynamics, not identical numerical rates across distinct environments.

The 2026 quantum clock paper [Sorci et al., PRL](https://doi.org/10.1103/qhj9-pc2b) predicts squeezed-motion and zero-point contributions and clock-motion entanglement in trapped ions. It is a theoretical proposal, not measurement of a violation. Our much simpler free two-level baseline verifies the exact splitting and leading approximation numerically. A two-component momentum superposition (β=.1,.71, equal amplitudes) develops reduced internal coherence C=0.5 exp(-i f₁φ)+0.5 exp(-i f₂φ), fᵢ≈1/γᵢ. Visibility is not reproduced by replacing f by its mean. First ideal contrast zero at rest phase 10.804 rad; reduced internal purity 0.5 at that point, while the joint state is still pure and evolves unitarily. This is distinguishability/entanglement, not irreversible physical ageing. k=0 and k=.5 diagnostic variants are not covariant theories and require a physical interaction or preferred-frame model to be serious alternatives. This prevents a false anomaly arising from averaging speeds or using a single clock reading to represent all local dynamics.

[Protocol](quantum_clock_protocol.md) · [Code](quantum_clock.py) · [Results](quantum-clock-results.json)

## Molecular-clock and nuclear-clock transport requirements (R11)

A strong near-term bridge is comparing a molecular vibrational clock, electronic atomic clock and nuclear clock under the same worldline. Co-moving ratios cancel common universal proper time but test differential sensitivity; comparisons against a stationary calibrated reference identify common mode. The proposed transport protocol cannot be considered an engineering-ready flight experiment.

Sources: [Leung et al. Sr2 2023](https://doi.org/10.1103/PhysRevX.13.011047) (measured vibration frequency ~31.825 THz, systematic uncertainty 4.6e-14 in a stationary lattice); [2026 second-generation Sr2 conference report](https://meetings-archive.aps.org/damop/2026/w12/5/) describes platform construction, no achieved new performance bound; [Toscani De Col et al. Th 2026](https://arxiv.org/abs/2606.04997) reports room-temperature nuclear clock temperature slope 1.8 kHz/K at 295 K for the line used and between-day reproducibility ~5e-13, despite much better in-run stability. These are published stationary performance values, not proof of portable capability. [NIST 2026 multispecies electronic ratios](https://doi.org/10.1103/g865-9mk1) achieved fractional uncertainty ≤3.2e-18 while reporting historical differences near 1e-16 for Sr ratios and 1.6e-17 for Al+/Yb. This supports rigorous replication/accuracy checks, not a velocity-linked anomaly; older uncertainty and correlations must be included rather than dividing discrepancy by latest error alone.

At 300 m/s, purely inertial kinetic fractional shift ~−5.0069e-13; 1 hour at this speed in a simplified inertial lab is ~−1.80 ns. At illustrative 52° latitude the rotating surface speed is ~286 m/s. East/west relative to ground at 300 m/s gives different kinetic shifts against a stationary ground clock: −1.4554e-12 east, +4.5404e-13 west (−5.24/+1.63 ns per hour); equal-weight mean recovers the quadratic term. Height 1 km contributes ~+1.09e-13 fraction. A full flight uses the integrated worldline with geopotential, actual velocities, trajectories and synchronization; this is only weak-field arithmetic.

| budget target as fraction of 300 m/s quadratic SR shift | Th thermal error max (K) | potential height error equivalent (m) | balanced speed error (m/s) |
| ---: | ---: | ---: | ---: |
| 1% | .00562 | 45.9 | 1.5 |
| 10% | .0562 | 458.7 | 15 |
| 100% | .562 | 4587 | 150 |

Each error is separately allocated the entire target; combined uncertainty requires tighter individual budgets. At 1% the currently reported stationary Sr2 systematic is 9.2 times target; Th between-day repeatability ~100 times target. At 10% Sr2 stationary uncertainty is near target, but acceleration, optical link, laser Doppler, thermal gradients, strain, gas/field and reference stability remain unverified. For pure same-worldline ratio, common geometry largely cancels; geometric terms still matter for external reference and any claimed differential parameter.

Synthetic design rank: single-speed one direction leaves only rank 2/5; balanced directions but temperature proportional to signal gives rank 4/5 and unidentifiable differential coupling. Independent temperature variation gives rank 5/5; randomized 120-run toy design further improves condition number to 4.00 and conditional η precision 0.00537 for independent 2e-14 noise, known trajectory, no unmodeled shifts. η quantifies differential kinetic fractional clock response relative to the reference, with η=0 for universal SR. This precision is conditional and not an achieved bound. Use interleaved speed/temperature blocks, ABBA clock identity swaps, blind trajectory labels, pre-registered calibration segments, independent reference link and station-to-station controls. Start with lab moving/trapped-clock test, not animal or human experiment.

[Protocol](transport_protocol.md) · [Code](transport_design.py) · [Results](transport-results.json)

Run `python transport_design.py > transport-results.json` and `python quantum_clock.py > quantum-clock-results.json` from this folder, with numpy. The simulations constrain experiment design, not empirical physics. New claim promotion requires calibrated measurements with independent replication.
