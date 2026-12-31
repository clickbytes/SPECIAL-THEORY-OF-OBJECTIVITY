# R05D · How much can a common phase hide?

[Assumptions](STABILITY.md) · [verification plan](OPTIMAL-PLAN.md) · [endpoint variant](ENDPOINT-PLAN.md) · [code](optimal.py) · [numerical audit](optimal.json)

## Claim and quantifiers

Fix **two rest energies** 0<m<M, a **positive finite radius** R and a finite spatial dimension ≥1. Use the convex branches, common momentum origin and calibrated coverage of R05C. Take the supremum B(δ) of |Eₘ(P)−Sₘ(P)| on the ball |P|≤R over all admissible pairs whose two uniform gap errors relative to the standard laws have **sum at most δ**. Use full velocity coverage, or the two maximizing velocities per momentum specified in R05C. Common momentum coverage includes the whole ball. We obtain

$$
\lim_{\delta\downarrow 0}\frac{B(\delta)}{\delta\log(m/\delta)}
=\frac{1}{2\log(M/m)}.
$$

The upper and lower proofs in fact give a remainder of order δ after subtracting the leading term for fixed parameters. The result also holds for the heavier branch by the gap bound, with at most δ difference in either direction. The upper proof needs only the indicated coverage. The lower example works even with both kinds of information everywhere. It spends the error budget on the fixed-momentum gap. The [signed extension](SPLIT-REVIEW.md) handles separately fixed error budgets. A noise distribution or a class with uniform bounds on higher derivatives is a different question. The worst-case pair is allowed to vary with precision. This is a mathematical result within the model and has not been reviewed by a physicist.

## Upper proof

Let a=m/M, Δ=M−m and h=Eₘ−Sₘ. From [the comparison step](STABILITY.md), testing Q=0 and h(0)=0 gives

$$
h(P)\le S_\Delta(P)-\Delta-[S_M(P)-M]+\delta
\le |P|^2/(2\Delta)+\delta .
$$

After k steps with Q=aP the upper bound is a²ᵏR²/(2Δ)+(k+1)δ. Here and below a²ᵏ means a raised to 2k.

For the other side the conventional cost c(P,Q) has its minimum zero at Q=aP. The Hessian in Q of the first reference shell alone is bounded below by κI on the ball, with κ=m²/(m²+R²)^(3/2). The second shell adds a positive semidefinite contribution. Consequently

$$
c(P,Q)\ge\tfrac12\kappa |Q-aP|^2.
$$

The true minimizing split Q lies inside the ball. We do not assume any lower curvature estimate for the unknown branch. By R05C, after j steps we have h(P) ≥ −ρʲ |P|²/(2m) − jδ, with ρ<1. Choose j once, independently of δ, such that b₀=ρʲ/m≤b★/2 where b★=κ(1−a²). If h(Q)≥−b|Q|²/2−lδ, the lower estimate at P follows by minimizing the quadratic

$$
\frac{\kappa}{2}|Q-aP|^2-\frac b2|Q|^2
$$

over all Q, which can only weaken the bound. The coefficient therefore obeys

$$
b_{k+1}=\frac{a^2 b_k}{1-b_k/\kappa},\qquad
b_k=\frac{b_0 a^{2k}}{1-(b_0/b_\star)(1-a^{2k})}\le 2 b_0 a^{2k}.
$$

All denominators stay positive. Thus h(P)≥−b₀ a²ᵏR²−(k+j)δ. Setting k to the ceiling of log(m/δ)/(2 log(M/m)) makes both geometric terms O(δ) in fixed units and yields the claimed upper coefficient. The argument works with anisotropic branches.

## A matching family

Measure energy and momentum times c in units of m for the rest of the proof. Write y=M/m>1, d=δ/m and ε=d/(2 log y). For every u between 1 and y choose

$$
F_u(\boldsymbol\beta)=u\sqrt{1-b^2}+A(b),\qquad b=|\boldsymbol\beta|,\qquad
A(b)=\varepsilon\psi(t),\quad
\psi(t)=\log(1+t)-\frac{t}{1+t},\quad t=b^2/\varepsilon.
$$

The gap of the two lags is exact. The correction starts at fourth order in speed at fixed ε, so the usual rest inertia is preserved. Its radial derivatives are

$$
A'=2bt/(1+t)^2,\qquad A''=2t(3-t)/(1+t)^3.
$$

The transverse eigenvalue A′/b is at most 1/2. For the radial eigenvalue, 1−A″ has positive numerator 1−3t+5t²+t³. Hence F is strictly concave, with the radial derivative tending to minus infinity at the speed boundary. Its dual Eᵤ exists uniquely at every finite momentum. Eᵤ≥Sᵤ since A≥0. In this first version the large-momentum energy minus momentum magnitude approaches the small positive constant A(1). The endpoint control below removes that feature.

At a fixed momentum of magnitude p, the maximizing speed b satisfies p+A′(b)=ub/√(1−b²). The derivative of the reconstructed energy with respect to the rest parameter u is √(1−b²). For the reference it is u/√(u²+p²). On the segment from p to p+A′, the magnitude of the derivative of u/√(u²+x²) in x is the reference speed times the squared reference lag factor divided by u. This is at most b/u there. Hence the absolute difference between the two u derivatives is bounded by

$$
b A'(b)/u\le 2\varepsilon/u.
$$

Integration from 1 to y gives an error at most d in the fixed-momentum gap **uniformly**. For any one fixed p>0 in the ball evaluate the dual energy at the conventional maximizing speed b₀=p/√(1+p²). This gives h(p)≥εψ(b₀²/ε)=ε log(1/ε)+O(ε) in normalized units. Restoring m proves the lower coefficient. None of the numerical examples are needed in this argument.

## Control with standard leading asymptote at high momentum

Replace t by b²(1−b²)/ε inside the same ψ. Write s=√(1−b²). The transverse upper correction is at most 1/2 after multiplication by s. The radial bound is

$$
s^3 A''\le \frac{4t(1-t)_+}{(1+t)^3}+\frac{2t}{(1+t)^2}<1.
$$

Indeed 8t(1−t)<(1+t)³ follows from 1−5t+11t²+t³>0. The sign of A′ now changes at b=1/√2. On the nonnegative part b A′≤2ε as before. On the negative part, use the segment from p+A′ to p. The squared lag factor is at most s² there, and |A′|s²≤2ε since (2b²−1)/b≤1. This proves the same gap bound. At each fixed 0<b₀<1 the logarithmic lower estimate is unchanged to leading order. For fixed ε at b approaching one, A=O(s⁴/ε) and A′=O(s²/ε). Therefore Eᵤ−p is asymptotic to u²/(2p) and Eᵤ²−p² tends to u². These statements are not uniform as ε tends to zero.

Both examples have curvature control but higher derivatives can grow as precision increases. They are idealized kinematics. They do not address whether a local field theory, a conservation rule for reactions or an independent interaction calibration would admit these families.

[Independent endpoint calculations](ENDPOINT-REVIEW.md) check both signs and the limiting conditions. For separate error budgets see [the compatible-set diameter](SPLIT-REVIEW.md).

## Numerical checks

For m=3, M=4, R=3 the proposed coefficient is 1.738029748. The table divides the tested positive error at P=R and the two-sided analytical bound by δ log(m/δ). The bound uses the exact recurrence prefactor b₀/(1−b₀/b★) and independently optimized integer steps on each side.

| δ/m | Witness ratio | Upper ratio |
|---:|---:|---:|
| 10⁻³ | 1.17530 | 2.92909 |
| 10⁻⁶ | 1.45549 | 2.33368 |
| 10⁻¹² | 1.59676 | 2.03598 |
| 10⁻²⁴ | 1.66739 | 1.88713 |
| 10⁻⁵⁰ | 1.70412 | 1.80949 |
| 10⁻¹⁰⁰ | 1.72108 | 1.77367 |

[The 160-digit calculation](optimal.py) covers four parameter sets, six precisions and three momentum magnitudes per case. The step recurrence, unit rescaling, monotone inversion, pointwise lower estimate and gap bounds all passed. It includes a small gap M−m=0.01. The coefficient diverges as the two rest energies approach each other. The asymptotic result is for fixed distinct levels. It should not be used by taking a joint small-gap and small-error limit without another uniform estimate.
