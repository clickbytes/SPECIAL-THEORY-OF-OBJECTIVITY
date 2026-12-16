# Proper time, material history and biological ageing

**Research proposal · 16 December 2026.** This note records a question and proposed checks. It does not change the active hypothesis, register an experiment, advance a milestone or certify a result. H1–H8 and R01–R15 below are local discussion labels. Existing project IDs retain their meanings.

## What would distinguish a new effect?

Compare ensembles that start in the same distribution of internal states, accumulate equal proper durations and experience equivalent local conditions as functions of proper time. Can a specified feature of their paths predict a reproducible difference in final readings after accounting for the instrument? Choose paths with physically distinct histories. A coordinate transformation of one experiment must preserve its predictions.

| Question | Current interpretation | What would move it forward |
|---|---|---|
| H1 Is biological age identical to proper time? | Proper time measures duration. An ageing score estimates a defined endpoint. | Validate that endpoint independently of the dates used to train it. |
| H2 Do materials evolve at different rates? | Ordinary kinetics allows this. | Compare normalized rates under controlled changes. |
| H3 Does trajectory add an effect? | No extra effect established. | Predict its sign and size for a specified pair of probes. |
| H4 Is a physical parameter missing? | Underdetermined. | Exclude omitted state, history, instrument and calibration effects first. |
| H5 Does order matter? | Yes in the relaxation example below. | Test which compressed histories suffice. |
| H6 Can clocks disagree? | Ratios reveal differential changes only. | Use probes with independent sensitivities. |
| H7 Can state recover duration? | Sometimes, with a calibrated origin and rate. | Bound ambiguity over all allowed initial states. |
| H8 Does all matter intrinsically age? | No evidence for universal degradation or finite half-life. | Specify an observable and a falsifiable law for stable systems. |

## R01–R04 · Duration, state and the twins

In flat spacetime integrate dτ = dt sqrt(1 − v²/c²) along each path. In curved spacetime use c²dτ² = −gμν dxμ dxν with signature (−+++). Local rates use the proper time of the material element. An extended body may need many such elements. A remote signal also requires a propagation model.

Represent state X and exposures E separately. For net damage D, dD/dτ = generation − repair. Recovery, steady conditions and deterioration can all occur while τ increases. A phase, temperature, entropy, damage score and biological function answer different questions. Replacing τ by a measured Y through dX/dY = (dX/dτ)/(dY/dτ) works only on invertible segments with nonzero denominator. It does not eliminate the need for calibration.

An ideal out-and-back journey at 0.8c over ten Earth years gives six traveller years when turnaround duration and gravity are neglected. For D = kτ, Earth at k = 1 accumulates 10 units. Traveller rates 0.5, 1, 1.5, 2 and 3 give 3, 6, 9, 12 and 18 units. Equality requires k_travel/k_home = 5/3. These are illustrative inputs. Immunity would require a locally detectable departure from normal rates relative to a co-moving standard. No such result follows from a damage score.

For biological claims keep functional, molecular and structural endpoints separate. Account for recovery, sampling composition, instrument drift, radiation, stress and selection. Chronological prediction alone cannot validate a functional endpoint. Use existing aggregate literature. [Biomarker evaluation](https://www.nature.com/articles/s43587-025-00987-y) and the [NASA Twins Study](https://pubmed.ncbi.nlm.nih.gov/30975860/) do not isolate an anomalous dilation law.

## R05–R08 · Memory, inversion, pressure and E6

For dimensionless dx/du = k − x, x(0) = 0, each unit step maps x to k + (x − k) exp(−1). Inputs [1,3] and [3,1] have identical exposure sums and durations. Endpoints are 2.1289058344205025 and 1.3297530326330467. The difference is 2(1 − exp(−1))². Switch both to one common environment at readout. After a further duration u their difference falls by exp(−u). A weighted history integral suffices here. An unweighted sum loses information. No extra physics is involved.

For N = N0 exp(−λτ), a known positive λ and N0 permit inversion in the ideal mean model. An observed mean of 100 follows from initial means 200, 400, 800 and 1600 after one through four half-lives. Equilibrium can erase duration information entirely. Include counting uncertainty, renewal and reset.

Static hydrostatic equilibrium can give d ln N_lapse = −dP/(ε + P) for a suitable perfect fluid. Local pressure can also change reaction kinetics. A constant pressure permits continuing change. Avoid extrapolating the static relation to arbitrary motion or inserting the same effect twice.

Read [the moving calorimeter](moving-calorimeter.md) before applying [E6](correspondence.md). For E² = p²c² + U² the derivative with respect to U is 1/γ at fixed p and γ at fixed velocity. An observer change cannot heat a receiver. Separate boundary energy and momentum fluxes, endpoint virial terms and averaging. The raw integrated negative trace can decrease over part of an interval. An isolated stationary identity supplies no general biological clock. For open systems specify the boundary, exchanged matter, heat and work before attempting a new derivation.

## R09–R12 · Differential tests

For co-moving rates rᵢ = C fᵢ(1 + εᵢΦ), a common C cancels. To first order the change in ln(rᵢ/rⱼ) relative to calibrated fᵢ/fⱼ is (εᵢ − εⱼ)Φ. A constant offset can be confused with miscalibration. Specify the physical origin, units and independent measurement of Φ. Arbitrary observer velocity cannot serve as a local physical input.

Keep three models separate.

1. Standard local evolution. Check [muon lifetimes](https://www.nature.com/articles/268301a0) and [lithium ion spectroscopy](https://arxiv.org/abs/1409.7951) in their own regimes.
2. O6 concerns composition-dependent sensitivity to v_EW/Λ_QCD. Here v_EW denotes the electroweak scale. Preserve the assumptions of [N1–N11](../proofs/core_numbers.py). A SEED scan among hypothetical worlds needs an additional dynamical law before it can predict drift here.
3. A preferred CMB frame with unequal rate exponents is an extra exploratory assumption. See [the molecular comparison](https://github.com/clickbytes/time-matters/blob/main/reviews/moving-calorimeter.md). Its extreme example predicts MHz-scale modulation against Hz-scale scatter. This scale check supplies neither a fitted limit nor a constraint on metabolism.

## R13–R15 · Decision procedure

Use dX/dτ = F(X,E,H,p), dH/dτ = G(X,E,H), Y = M(X,H) + noise. H stores relevant memory missing from X. Compare nested explanations where physically appropriate: elapsed duration, calibrated kinetics, environment, order, known interaction, specified extra parameter, differential coupling. If models predict identical observations, report non-identifiability.

Freeze probes, units, baseline, uncertainty, sampling, path definition, exclusions, covariance and held-out comparisons before fitting. Test null, common scaling, differential injection, reversed histories, coordinate relabelling and sensor substitution. Reject a proposed interpretation if a conventional control reproduces it. Report limits for nulls, unresolved alternatives for degeneracies and independent replication for surviving residuals. A simulation validates inference under its assumptions. Only measurements can support a new physical dependency.

[HARMONY](https://github.com/clickbytes/HARMONY) owns proposed numerical controls. [SIRA](https://github.com/clickbytes/SIRA) tests static recovery. [time-matters](https://github.com/clickbytes/time-matters) handles relative readings. No new proof, release or change to O6 follows from this note.
