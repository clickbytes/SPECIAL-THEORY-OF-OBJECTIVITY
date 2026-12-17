# Molecular internal lifetimes in moving beams

2026-12-17 · R07 extension · source screening and prospective design, not a new dilation measurement.

## Direct molecular bridge

| Facility / source | Species and internal observable | Beam kinetic energy | Reported intrinsic mean lifetime |
| --- | --- | ---: | ---: |
| Heidelberg CSR (2017), [paper, Table I](https://arxiv.org/abs/1707.04889) | OH⁻, rotational J=1 | 60 keV | 193 ± 7 s |
| CSR, same paper | OH⁻, J=2 | 60 keV | 20.9 ± 2.1 s |
| CSR, same paper | OH⁻, J=3 | 60 keV | 5.30 ± 0.37 s |
| Stockholm DESIREE (2018), [paper](https://arxiv.org/abs/1803.10518) | OH⁻, J=1, depopulate/repopulate | 10 keV | 145 ± 28 s |

CSR fitted state-specific populations and radiative rates; DESIREE inferred the spontaneous rate after removing thermal repopulation. These are measurements of internal molecular evolution, not merely survival of the circulating beam. Both use photodetachment spectroscopy. The publication estimates are intrinsic-rate fits, not raw laboratory time readings. No common boost scan, matched thermometry or covariance has been established. Whether either analysis explicitly applies a tiny kinematic correction must be verified before reusing its estimator.

Approximate mass 17 u (15.835 GeV/c²). At fixed kinetic energy T, gamma=1+T/(mc²), hence the difference between the two gammas is 3.1575e-6. Under SR a 193 s rest lifetime would differ by only 0.609 ms between these beams. The published central values differ by 48 s, about 1.66 nominal combined standard deviations if independent. This is not a test of relativistic universality: the difference is much larger than the expected kinematic contrast and the uncertainty budget is not matched. In particular, blackbody occupation, probing cross sections, rotational state mixtures, depletion and ring losses differ.

## Feasibility gate

A possible 20–300 keV scan (conditional on facility/species feasibility, not a booked or demonstrated run) yields delta-gamma 1.7682e-5, equivalent to 3.41 ms for J=1. A much lighter 3 u molecular ion has delta-gamma 1.002e-4 at the same energies. Higher molecular mass at fixed accelerator voltage reduces leverage, rather than automatically enhancing it. Compare same velocity or gamma when testing size, and do not confound charge-to-mass ratio with composition. For an ideal fully observed exponential, relative statistical error scales as 1/sqrt(N); at 20–300 keV, two independent equal-sized OH⁻ samples would require roughly 1.599e+11 independent decay times per setting for a five-standard-deviation full SR shift, even before systematics. Population spectroscopy does not provide these independent event times; use its actual likelihood and effective sample size instead.

## Proposed experiment

1. Reproduce the published population kinetics, including spontaneous/stimulated transitions and probe depletion; extract channel and beam loss separately.
2. Test same molecule at multiple energies in one ring, interleaved in randomized order. Log beam energy, orbit, deflecting fields, radiation temperature and occupancy, pressure, transmission and probe alignment.
3. Fit population trajectories with one shared time factor and independently calibrated rate/selection nuisances. Include blackbody repopulation and energy-dependent collisional quenching; neither is an intrinsic clock.
4. Introduce an independent rest/low-speed rate anchor and a second clock mechanism on the same carrier (rotation versus vibration or electronic transition, subject to accessible-state and preparation constraints). J=1/2/3 are different levels of the same mechanism, not independent mechanisms.
5. Freeze power, precision, calibration and exclusions before testing. If the required precision cannot be reached, retain the beam experiment as a design/validation benchmark rather than claim an empirical bound.

The existing [material-time contrast](../material-time.md) applies, but common-rate and differential-rate tests must stay separate. A molecule is a useful scale extension even if today's measurement does not resolve its kinematic time factor. No biological inference follows from these results.
