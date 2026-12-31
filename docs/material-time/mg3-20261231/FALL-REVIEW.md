# R05E · Independent check and an extra endpoint condition

[Action and assumptions](FALL.md) · [Plan](FALL-PLAN.md) · [Original calculation](fall.py)

31 December 2026. This is an analytical review after seeing the model and the calculation. The momentum moment test below is an exploratory extension. It assumes additional information at asymptotically high speeds and a continuum of field values. It cannot be inferred from free fall alone.

## A check by the Jacobi multiplier

In the notation of R05E put $a=-g(1-v^2)$ and $W=A_{vv}$. For a stationary one-dimensional Lagrangian the acceleration identity is $L_x-vL_{vx}=a L_{vv}$. Differentiation in $v$ gives

$$
\partial_x(vL_{vv})+\partial_v(aL_{vv})=0.
$$

This is the Jacobi multiplier equation. See [Nucci and Leach, *Lagrangians Galore*, equations (1)–(2)](https://arxiv.org/pdf/0706.1008#page=2). Both the reference multiplier $b/s^3$ and the difference $W$ solve this linear equation when both carriers have the reference acceleration. The ratio $Ws^3/b$ is constant along the trajectories since the divergence terms cancel. Also $E=b/s$ is conserved directly by $\dot x=v,\ \dot v=-g s^2$. Multiplying the ratio by $E^3$ gives the invariant $b^2W$ of R05E. Conversely, differentiation can lose an arbitrary function of $x$. To recover the acceleration identity one needs its value at one velocity per connected velocity interval at fixed $x$. The given conditions at rest provide it on a full interval containing zero.

On a monotone continuous field range $0<b_0<b_1$ with full speed coverage, each moving segment of a level $E\le b_1$ reaches a turning point or has one in its closure, possibly backwards in time. When the gradient vanishes there, finite arrival time need not hold. Continuity and $W(x,0)=0$ suffice. For $E>b_1$, each direction separately has a connected moving level across the field range. Write

$$
W=b^{-2}H_\sigma(E),\qquad \sigma=\mathrm{sign}(v),\qquad H_\sigma(E)=0\quad (E\le b_1).
$$

Evenness of $W$ in $v$ makes $H_+=H_-$. Equivalently under the two affine normalizations on $A$, this is evenness of $A$. Equality would also follow from a justified continuation joining the directions with a common value of the invariant. The equations within this interval alone do not equate $H_+$ and $H_-$ above $b_1$. With missing velocities or positions, one must label each connected segment separately.

## Energy and momentum at the same velocity

With the rest conventions of R05E, write $\mathcal E_m=v(L_m)_v-L_m$ and $p_m=(L_m)_v$. Holding position fixed, the deviations from the reference law are

$$
\begin{aligned}
\mathcal E_m-mE &=A-vA_v=-\int_b^E H_\sigma(t)t^{-3}\,dt,\\
p_m-m b v/s &=-A_v=-\sigma\int_b^E
\frac{H_\sigma(t)t^{-3}}{\sqrt{1-b^2/t^2}}\,dt .
\end{aligned}
$$

Indeed $dE/dv=bv/s^3$ and $\partial_v(A-vA_v)=-vW$. The lower limit is set by the rest conditions. The square-root singularity at the lower endpoint is integrable for bounded $H_\sigma$. Along each moving branch $d\mathcal E_m/dE=m-H_\sigma(E)/E^3$. Positivity of this derivative is precisely positivity of $(L_m)_{vv}$, since the latter equals $(b/s^3)d\mathcal E_m/dE$. The example in R05E has a nonzero energy offset after leaving the support even though all trajectories agree.

Adding a total derivative $\chi'(x)v$ to $A$ changes $p_m$ by $-\chi'(x)$ at every velocity and leaves $W$ and $\mathcal E_m$ unchanged. One must fix the momentum origin at each position or subtract $p_m(x,0)$ from every momentum below. An uncalibrated single endpoint momentum has no such force.

## When an endpoint measurement would remove the freedom

For each sign suppose $\int_{b_1}^\infty |H_\sigma(t)|t^{-3}\,dt<\infty$. This includes smooth compact support **touching** $b_1$, as in R05E. Matching the high-speed energy offset to zero imposes just one weighted integral per sign. Two disjoint smooth bumps of opposite signs can cancel that moment while keeping the velocity Hessian positive by small scaling.

In contrast, suppose the **absolute deviation** of the rest-referenced momentum from the reference value tends to zero as $v\to\sigma$ for all $b$ in a nonempty open subinterval of $(b_0,b_1)$. A vanishing relative deviation is insufficient. Then

$$
J_\sigma(b)=\int_{b_1}^\infty H_\sigma(t)t^{-3}(1-b^2/t^2)^{-1/2}\,dt=0
$$

throughout that subinterval. This function is analytic for $|b|<b_1$. On every closed disk of smaller radius the binomial series converges uniformly in $t\ge b_1$ and the assumed integral dominates it. There is no need for a gap above $b_1$ or analytic continuation through it. The identity theorem and the nonzero binomial coefficients imply

$$
\int_{b_1}^\infty t^{-2j}H_\sigma(t)t^{-3}\,dt=0,\qquad j=0,1,2,\ldots
$$

Push the finite signed measure $H_\sigma(t)t^{-3}dt$ forward by $z=t^{-2}$ to $[0,b_1^{-2}]$. All its polynomial integrals vanish. Polynomial approximation of continuous functions on that compact interval forces the measure to vanish. The map is injective on finite positive $t$, so $H_\sigma$ vanishes almost everywhere, and everywhere by continuity. The rest normalization then removes both constants in the double integration of $W$ on that side. To eliminate both sides one needs both signs of the endpoint information, or a separately justified relation such as evenness.

This exact implication supplies no stable inversion from noisy or finite data. In particular a finite number of endpoint constraints still permits signed combinations of sufficiently many disjoint smooth bumps by linear algebra. A positive contribution of one known sign is a stronger prior. The momentum assumption describes a comparison at the same prescribed velocity and position. Its operational calibration is an additional physical question.
