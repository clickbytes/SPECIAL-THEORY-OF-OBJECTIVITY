# Mechanism and scale discriminators

Status: theoretical baseline and exploratory engineering estimates. No new empirical bounds.

## Why an electron needs no speed sensor

In a Lorentz-invariant local theory the internal dynamics are expressed in local coordinates; a boost changes the coordinates used to describe the same events. For an isolated pointlike composite with internal eigenenergy E_int and rest mass M, write H = sqrt(p²c² + (Mc²+E_int)²). At fixed p the derivative with respect to E_int at E_int=0 is 1/gamma. This gives the leading lab energy splitting for two internal states sharing p. For states sharing velocity, energy differences alone do not measure the ticking rate: the wave phase difference along their common path is (ΔE - v·Δp)t / hbar = ΔMc² t/(gamma hbar), using ΔE=gamma ΔMc² and Δp=gamma ΔM v. This is a consistency check, not an independent proof of Lorentz invariance. Fixed-p and fixed-v preparations can differ as wave packets propagate, and driven clocks require a full interrogation/measurement model.

- [Paige et al. 2020](https://doi.org/10.1103/PhysRevLett.124.160602) treats distinctions between quantum momentum/velocity preparations and nonideal clock behavior.
- [Smith and Ahmadi 2020](https://doi.org/10.1038/s41467-020-18264-4) gives theoretical proper-time statistics for quantum clocks in motional superpositions.
- [Dębski et al.](https://arxiv.org/abs/2211.02425) derives universal kinematic response in its quantum model, with gravitational and higher-order qualifications. The literature is theoretical, not a set of confirmed violations.

## Three orthogonal ladders

| Ladder | Hold fixed | Vary | Primary nuisance |
|---|---|---|---|
| Mechanism | carrier and trajectory | transition or partial decay channel | fields, state selection, readout |
| Composition | interaction and trajectory | isotopes, electronic configuration | mass defects, internal energy, channel opening |
| Extent | material and nominal local mechanism | clock or sample geometry | gradients, stress, heat, worldline distribution |

Larger apparatus can contain different worldlines. A rigidly translating unaccelerated sample has no SR size dependence of its local time factor. On a disc at angular speed omega the local factor is sqrt(1-(omega*r/c)^2), and a distributed sensor needs a weighted model across r. In ideal flat-spacetime Rindler coordinates for a Born-rigid accelerating apparatus, clocks at displacement x from the reference have dτ(x)/dτ(0)=1+a*x/c² for constant reference proper acceleration a along x, within the coordinate domain. These gradients are conventional effects, not evidence for a new material law. Stress-induced changes in an actual oscillator must be modeled separately.

## Same-ion near-term experiment

The [2014 single-ion Yb+ E3/E2 ratio](https://doi.org/10.1103/PhysRevLett.113.210801) and [2021 precision ratio](https://doi.org/10.1103/PhysRevLett.126.011102) demonstrate the means for comparing transitions; the latter also constrains changes in constants with time and solar potential. Neither is counted here as a controlled two-speed E3/E2 measurement. A [2025 Sr+ interleaved micromotion study](https://arxiv.org/abs/2507.02603) measures polarizability from the balance of Stark and second-order Doppler shifts, demonstrating a technique and an important confounding variable. [2024 Yb+ clock characterization](https://doi.org/10.1088/1681-7575/ad53cd) models both RF Stark and Doppler contributions.

Proposal: alternate E2/E3 interrogation of the same prepared ion at controlled low/high motional energy, use independent sideband or photon-correlation velocity diagnostics, vary RF drive and displacement direction to break the collinearity of Stark and kinematic shifts, include secular excitation with distinct field dependence, characterize laser/Zeeman shifts, and randomize blocks. Use common fractional response and transition-differential response as separate targets. Calibrate with the actual interrogation weighting; a time-varying velocity distribution requires averaging the local factor rather than substituting mean speed.

## SEED interface

Use frequency ratios and the derivative J_ij = d ln(f_i/f_ref)/d ln(X_j), with X_j the dimensionless SEED inputs. Then delta ln ratio = J delta ln X + differential motion response + nuisance. A shared shift to all frequencies cancels. In a one-parameter path X_j(s), delta ln ratio = J * slopes * delta s at leading order. One ratio cannot identify four slopes, a motion-linked field and calibration drift simultaneously. Require rank and uncertainties, independent perturbations and source-consistent coefficient definitions.

For example, the [2025 Th-229 alpha sensitivity analysis](https://doi.org/10.1038/s41467-025-64191-7) gives a model-based enhancement 5900 ± 2300, not a measured shift of alpha. [Optical clock sensitivity compilation](https://doi.org/10.3389/fphy.2023.1104848) gives E2/E3 relative alpha sensitivities around +1.03 and -5.95 in the same convention. [Molecular clock review](https://doi.org/10.1103/RevModPhys.90.025008) gives leading vibrational and rotational sensitivities -1/2 and -1 for mu=m_p/m_e relative to electronic scales. Real isotopologues require transition-specific derivatives; quark-mass coefficients require nuclear model covariance. These are handles on material mechanism, not observations of different time flow.

## Kinetics feasibility (R11)

For an illustrative Arrhenius process k=A exp(-Ea/kBT), with Ea=0.5 eV, T=300 K and constant A, d ln k/dT=0.06447 /K. A small motion-related rate shift can be imitated by a temperature offset delta T=(delta ln k)/(d ln k/dT). Using c=299792458 m/s and a stationary inertial comparison:

| Speed | 1-sqrt(1-v²/c²) | Lost clock time/day | Temperature-equivalent magnitude |
|---|---:|---:|---:|
| 300 m/s | 5.007e-13 | 43.26 ns | 7.77e-12 K |
| 7800 m/s | 3.385e-10 | 29.24 microseconds | 5.25e-9 K |

These are kinematic-only signals, not actual aircraft/LEO predictions; include gravitational potential, rotation, path history and experiment-specific temperature/pressure/radiation/transport. This does not imply picokelvin control is necessary if independently calibrated nuisance cancellation works, but demonstrates the scale of the problem for a single Arrhenius endpoint. Matched processes with equal temperature sensitivity can suppress common temperature noise yet remain blind to a universal change. A biological endpoint has additional state/history dependencies and no automatically valid conversion to proper time. Start with controlled molecular/solid-state frequency ratios before growth or organism experiments.
