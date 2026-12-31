# R01/R05B · Identical transitions need not determine the dispersion

[Plan](PHASE-PLAN.md) · [symbolic checks and inversion](phase.py) · [results](phase.json)

**Question.** Suppose every signed transition on a connected network of ideal internal clocks exhibits exactly the Einstein factor, for every subluminal speed. Must each energy–momentum relation be the standard mass shell? Under the following limited assumptions the answer is no. An independent measurement of momentum, or a stronger dynamical assumption, can separate the examples.

[The independent review](PHASE-REVIEW.md) proves a converse if fixed-momentum gaps are also supplied. [The stability analysis](STABILITY.md) quantifies the resulting bounds.

## Precisely what the phase measurements fix

Use one laboratory in one spatial dimension. Write mᵢ for the rest **energy**, P=pc for momentum in energy units and β=v/c. A smooth strictly convex branch Eᵢ(P) with positive curvature, rest at zero momentum and Eᵢ′ with image exactly (−1,1) has a unique stationary Pᵢ at any β. The phase convention is a wave exp(i(px−Et)/ℏ). The positive phase lag times ℏ per unit laboratory time along x=vt is

$$
F_i(\beta)=E_i(P_i)-\beta P_i,\qquad E'_i(P_i)=\beta.
$$

By the envelope identity Fᵢ′=−Pᵢ and Eᵢ=Fᵢ−βFᵢ′. With s=√(1−β²), every measured edge satisfying Fⱼ−Fᵢ=(mⱼ−mᵢ)s forces

$$
F_i=m_i s+A(\beta)
$$

on its connected component. Subtract the known mass term and propagate equality along paths. Conversely every admissible shared A cancels on every edge. Two disconnected components can have independent functions. Exact signed differences and independently calibrated rest gaps are assumed. Comparing only ratios of unknown transition rates would leave additional freedom. At rest A(0)=0. One absolute phase-lag law Fᵢ=mᵢs, if independently justified, removes A throughout the component and gives Pᵢ=mᵢβ/s and Eᵢ=mᵢ/s. A single absolute value at one speed cannot fix a function.

## A regular counterexample with no change of rest inertia

Take the same energy ε at each level, with 0<2ε<min mᵢ. Suppress the level index and set

$$
A=\varepsilon(1-s)^2,\qquad
P=(m-2\varepsilon)\beta/s+2\varepsilon\beta,\qquad
E=(m-2\varepsilon)/s+\varepsilon(2+\beta^2).
$$

The map β↦P is strictly increasing with derivative (m−2ε)/s³+2ε. It covers the real line. Its derivative at zero is m and the group velocity is cβ. For b=|β|,

$$
E-|P|=(m-2\varepsilon)s/(1+b)+\varepsilon[1+(1-b)^2]>0.
$$

This tends to ε at high momentum, unlike the usual zero limit. The group speed still approaches c. The first lag correction is εβ⁴/4. The momentum difference from the usual relation starts at −εβ³. A linear term in β would amount to a boundary phase convention and constant momentum shift. The nonzero second derivative of A away from rest excludes that explanation here. Requiring the standard momentum law for one branch over all speeds also forces A′=0 and hence A=0. Independent absolute motion data are informative where internal differences are blind.

For m=3, ε=1/4 and β=3/5 the predicted P is 87/40 instead of 9/4 in the chosen energy units. The shell residual E²−P²−m² equals 353/5000. A level with m=4 at the same velocity has a phase lag larger by exactly 4/5, identical to the relativistic internal difference. This choice illustrates a distinguishable model. It is not a fit to nature.

## Holding momentum fixed changes the comparison

At a fixed positive P the modified momentum at any given positive β is smaller than the standard one. Inversion gives a larger speed magnitude and hence smaller s. Differentiating E with respect to the level parameter m at fixed P gives s by stationarity. Integrating between two rest energies therefore gives a strictly smaller energy gap than the conventional one at every nonzero fixed P for this family. The sign also holds at negative P by reflection. A 70-digit bisection independent of the expanded energy formula gave the following.

| P | Energy gap, m=3 to 4 | Conventional energy gap |
|---:|---:|---:|
| 0 | 1 | 1 |
| 1 | 0.96038343 | 0.96082797 |
| 3 | 0.74491192 | 0.75735931 |
| 30 | 0.10114993 | 0.11586504 |

At P=3 the two levels travel at about 0.7257c and 0.6101c. Their energy difference is **not** what a pair following one worldline automatically records. A real experiment would need a phase reference, momentum calibration independent of the tested dispersion, a treatment of overlap, recoil, forces and interactions, and a consistent definition of clocks across branches. No direct bound follows from this table.

This kinematic example explicitly singles out a laboratory and does not supply Lorentz-covariant interactions, a relativity principle, a quantum field theory or a gravity model. It does not imply that actual clocks implement these stationary phases. It limits an inference from a restricted set of measurements. For the distinct question of boost symmetry see [R389](https://github.com/clickbytes/EUREKA/blob/b4cdeb2f17dfe840bc5a5fd47cd8c532ed4a8801/experiments/R389/NOTES.md). See also [the orbit design](ORBIT.md) for a separate loss of identifiability through unknown calibration.
