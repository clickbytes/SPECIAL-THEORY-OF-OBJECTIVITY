# R05C · Two kinds of transition data can identify individual energies

[Plan](STABILITY-PLAN.md) · [curvature-free extension](ENVELOPE-PLAN.md) · [calculation](stability.py) · [output](stability.json) · [one-support counterexample](PHASE.md)

**Conditional result.** A complete family of transitions at a shared velocity can hide a nonstandard dispersion. Adding the corresponding energy gap at a shared momentum is much stronger. With the assumptions below, two levels suffice to recover their individual relativistic dispersion relations on a momentum ball. A quantitative bound needs care when the levels are close. It is an inverse statement within a convex model, not an experimental validation or a derivation of the assumed transition laws.

## Inputs and coverage

Write P for the vector momentum multiplied by c, β for velocity divided by c, and m<M for two strictly positive rest energies. Let Δ=M−m, Sₐ(P)=√(a²+|P|²), s(β)=√(1−|β|²). All energies, momenta in these units and errors have the same energy unit. Take differentiable strictly convex Eₘ and E_M on all finite momenta, with gradients in the open unit ball and every speed vector there attained. Assume Eₐ(0)=a and a calibrated minimum at zero. No rotational symmetry of the tested branches is required. Set

$$
F_a(\beta)=\min_P [E_a(P)-\beta\cdot P].
$$

For all momenta in the closed ball of radius R, and for all required velocities below, suppose independent information gives uniform bounds

$$
|(E_M-E_m)-(S_M-S_m)|\le\delta_E,\qquad
|F_M-F_m-\Delta s|\le\delta_F.
$$

These measurements have opposite constraints. Momentum matching generally gives two different velocities. Velocity matching gives different momenta. Reconstructing one from the other with an assumed mass shell would defeat the test. Rest energies and each calibration have to be determined independently, with their errors included. These are simultaneous absolute bounds, not one-sigma errors.

## The comparison step

Define the auxiliary energy

$$
C(P)=\min_Q [ E_m(Q)+ S_\Delta(P-Q)].
$$

This is mathematical infimal convolution, without assuming that a particle of rest energy Δ exists. The strictly convex objective has a unique minimizer. Stationarity gives β=∇Eₘ(Q)=(P−Q)/SΔ(P−Q). Convexity at the minimum of Eₘ implies Q·β≥0. Therefore |Q|≤|P| and |P−Q|≤|P|. In particular the velocity needed for C has magnitude at most R/√(Δ²+R²).

For any admissible β the value Fₘ(β)+Δs(β)+β·P is a lower bound for C(P), and equality holds at the stationary β. The analogous expression with F_M is exact at ∇E_M(P). Comparing at these **two** maximizers suffices for |E_M−C|≤δF. For a velocity ball a sufficient radius is the larger of the preceding bound and an independently certified maximum of |∇E_M| over the tested momentum ball. The sufficient radius can be close to one for a small gap. A low-speed scan cannot be promoted to full coverage without such a check.

Let h(P)=Eₘ(P)−Sₘ(P), δ=δE+δF and introduce the conventional cost

$$
c(P,Q)=S_m(Q)+S_\Delta(P-Q)-S_M(P)\ge 0.
$$

The inequality is the Euclidean triangle inequality on (m,Q) and (Δ,P−Q), with equality at Q=aP for a=m/M. Combining the two inputs gives

$$
\left|h(P)-\min_Q\{h(Q)+c(P,Q)\}\right|\le\delta .
$$

## Explicit envelope without a fitted curvature

For the upper side use the trial Q=aP. Iterate h(P)≤h(aP)+δ. Since |∇Eₘ|≤1 and Eₘ(0)=m, h(P)≤|P|. For the lower side write gₘ=Sₘ−m and g_M=S_M−M. The independent lower bounds on c are zero and gₘ(Q)−g_M(P). If h(Q)≥−θ gₘ(Q)−jδ for all Q in the ball, 0≤θ≤1, then at the true minimizer

$$
h(P)\ge -\theta g_M(P)-(j+1)\delta.
$$

Indeed c≥θ[gₘ(Q)−g_M(P)] by convex combination. Initialization with θ=1 and j=0 follows from Eₘ≥m. The ratio g_M/gₘ extends continuously at zero and is increasing with |P|, since its logarithmic derivative with respect to the radius on a log scale is M/S_M−m/Sₘ. It is bounded by

$$
\rho=\frac{S_m(R)+m}{S_M(R)+M}<1.
$$

Here the argument R in a radial function denotes a vector of length R. Thus for **any** nonnegative integers j,k,

$$
-\rho^j g_m(P)-j\delta\ \le\ h(P)\ \le\ a^k|P|+k\delta.
$$

The upper side can be tightened by subtracting gₘ(aᵏP). For the heavy branch enlarge each side by δE, directly by the input gap bound. When both errors vanish, send both indices to infinity. Both branches are exactly standard on the ball. This argument needs neither a lower Hessian bound nor radial symmetry. It also recovers the conventional well-defined zero-radius case.

As a separate check, if ∇²Eₘ≥μI on this ball, Q·β≥μ|Q|². Project P=Q+Δβ/s along Q to obtain |Q|≤q|P| with q=1/(1+Δμ). Iterating the true minimizer and using c≥0 and gₘ(P)≤|P|²/(2m) gives h(P) ≥ −q^(2j) |P|²/(2m) − jδ. The extra premise does not always improve the numerical bound.

## Resolution of the inverse problem

Use m=3, R=3 and δF=δE=10⁻⁶ in one arbitrary energy unit. For the final column use μ=0.1 in reciprocal energy units. Minimize each bound independently over integer steps. For A bᵏ + kδ the first difference is δ−A(1−b)bᵏ, so the first nonnegative difference gives a global minimizer. Values below are magnitudes of worst-case bounds for h, not inferred errors. No fit to observations.

| Δ | Upper | Lower, no curvature input | Lower, with μ |
|---:|---:|---:|---:|
| 1 | 0.00009716 | 0.00011799 | 0.00013505 |
| 0.1 | 0.00071995 | 0.00090554 | 0.00106638 |
| 0.01 | 0.00571883 | 0.00703881 | 0.00831688 |
| 0.001 | 0.04329386 | 0.05080203 | 0.06010886 |

For a fixed positive gap these conservative bounds shrink at least as fast as a constant times δ log(1/δ) in fixed units. The constants deteriorate as Δ tends to zero. The table alone cannot establish an optimal rate. The [subsequent sharp comparison](OPTIMAL.md) gives the leading constant in a specified worst-case class. At equal rest energies identical nonstandard branches pass both zero-gap tests.

## Finite coverage and an anisotropic control

Suppose a calibrated momentum net covers the full ball to maximum distance ηP. The gap residual there extends to the ball with an extra error at most 4ηP by bounding the four gradients separately. For a velocity net of covering radius ηβ on |β|≤b<1, independently bound both stationary momenta by B. The dual gradients are minus these momenta, so add at most (2B+Δb/√(1−b²))ηβ to the velocity residual. Mesh and interpolation bounds require genuine directional coverage. A finite set of directions cannot be silently assumed to span the ball to a chosen tolerance.

In two dimensions take Fₐ=a s+εβᵧ² with 0<2ε<m. Its Hessian is negative definite. The lag gap is exact and the fixed-momentum gap is exact along the entire x axis. Away from this axis the individual energies differ from the standard ones. To verify independently, evaluate the primal energy in two ways. First use the stationary velocity from Pₓ=aβₓ/s and Pᵧ=aβᵧ/s−2εβᵧ. Second use

$$
E_a(P)=\sup_t \left[S_a(P+t e_y)-t^2/(4\varepsilon)\right],
$$

obtained by representing εβᵧ² as a supremum of tβᵧ−t²/(4ε). The fixed-point derivative for t is bounded by 2ε/a. Both computations agree within 10⁻⁵² at the tested points using 70 decimal digits. The script also checks the convolution and velocity matching there. For ε=10⁻⁶ both branches differ by at most ε from standard because the additive lag term lies between 0 and ε. For ε=0.2 the same axis-only observations still miss the change. These controls demonstrate missing directional information and verify algebra. They do not model a clock's interaction with a drive or detector.

## Scope of the argument

See [the second review](STABILITY-REVIEW.md) for a separate numerical audit. The [one-dimensional review](PHASE-REVIEW.md) examines related composition and support issues. The use of co-moving gradients in energy minimization is established kinematics, for example [Baccetti, Tate and Visser](https://arxiv.org/abs/1111.6340). The argument above supplies the comparison and its assumptions explicitly. No precedence claim. An empirical test would need two independently reconstructed transition datasets on the stated supports, consistent energy and momentum conventions, uncertainties for the rest gaps, and a model of readout and recoil.
