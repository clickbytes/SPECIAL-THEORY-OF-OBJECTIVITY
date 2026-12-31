# R05I · Worst-case resolution from two sampled gaps

[Plan](GRADIENT-PLAN.md) · [First finite estimate](MESH.md) · [Mesh witness](INTERLACE.md) · [Slope audit](gradient.py) and [output](gradient.json) · [Noise audit](noise.py) and [output](noise.json)

**Conditional result, internal derivation.** Use exactly the dimensionless assumptions of [R05G](MESH.md). In particular the rest energies are 1 and 2, the momentum radius is 1, each velocity up to 4/5 is covered, stationary momenta on that velocity ball are bounded by 4, and the heavy speed on the momentum ball is bounded by 4/5. Each net has covering radius at most h. Denote by D the sum of the two maximum absolute gap discrepancies allowed at sample points. Take $t=D+h^2$ small and positive. The largest deviation of either individual energy from its standard curve on the half ball is bounded by

$$
O\big(t\log(1/t)\big).
$$

This holds in every fixed finite dimension. In **one dimension**, taking the worst case over the permitted nets, alternatives and allocations of the error allowance, the order cannot be improved. This does not optimize the constants or give the best achievable design. No assumption on a common curvature modulus for the alternatives is used. Sharp order for an arbitrary *fixed* sampling schedule is a different question.

## 1. Why the slope of the comparison energy is better controlled

Let $v_a(P)=P/S_a(P)$, $T(b)=b/\sqrt{1-|b|^2}$, so $T^{-1}=v_1$ is 1-Lipschitz. As in [R05C](STABILITY.md) let C be the infimal convolution of the light energy with $S_1$. Suppose the slope errors of both energies are bounded by L on a ball of radius $r\le0.6$. For a target P in that ball let Q be the minimizing light momentum, $b=\nabla C(P)=\nabla E_1(Q)$ and $b_0=v_1(Q)$. Calibration and convexity give $|Q|,|P-Q|\le |P|$. Thus both b and $b_0$ have magnitudes at most $0.6/\sqrt{1.36}$, since $P-Q=T(b)$ and $Q=T(b_0)$.

The heavy reference velocity satisfies $v_2(P)=T^{-1}((T(b)+T(b_0))/2)$. The largest singular value of the derivative of T on the velocity segment is at most $1.36^{3/2}$. Consequently

$$
|\nabla C(P)-v_2(P)|\le \tfrac12 1.36^{3/2}|b-b_0|\le0.8L.
$$

This strict contraction is local. For instance in one dimension $Q=30$, $b=1/2$ gives a ratio about 0.997. The algebraic pair is compatible with a monotone velocity law through the origin. A uniform factor 0.8 cannot be taken from this argument at arbitrary radii.

## 2. Transfer sample errors, then reduce L

Use $k=1/3$ as the common reference lower curvature. Move inward by $d=(3L+h)/k$. On this smaller ball the momentum-gap error between a point and its nearest sample changes by at most $2Lh$. For the two relevant velocities, the gradients of C and of the heavy energy, the segment to a nearest sample stays below $|v_2(r-d)|+L+h$ in magnitude, using the radial value. The outward derivative at r for either actual branch is at least $|v_2(r)|-L$, strictly larger for positive L. The reference branches also satisfy this condition. Thus all associated stationary momenta stay inside r, so the two inverse-gradient errors are bounded by $L/k$ each. The same argument as in R05G bounds the dual-gap change by $2Lh/k$.

Set $u=D+8hL$. By the two supporting velocities used in R05C, the heavy energy differs from C by at most the extended dual-gap bound. The light energy therefore differs from $C+S_1-S_2$ by at most u. Both comparison functions differ from their respective reference functions by the **same** function $C-S_2$ of Lipschitz constant at most $0.8L$.

At points another $2\sqrt u$ inside the smaller ball, apply the supporting-plane bound to each convex energy in either direction at distance $2\sqrt u$. The reference Hessian is at most I. The value error contributes $2u/(2\sqrt u)$, the reference quadratic remainder contributes $\sqrt u$, and the common Lipschitz term contributes at most $0.8L$. This gives the next slope bound

$$
L'=0.8L+2\sqrt{D+8hL}.
$$

Zero allowances can also be handled by continuity. Positive upper bounds L may always be used.

## 3. Check that the retained domain suffices

Start with $n=\lceil\log(t)/\log(\rho)\rceil$ and the ordinary net bound $e=t+(n+1)(D+40h/3)$ from R05G. The initial slope bound $L=2\sqrt e$ on radius 0.6 is valid when $2\sqrt e\le0.4$. While $L>4000(h+\sqrt D)$, the new bound is less than $0.9L$ because $2\sqrt{4000^{-2}+8/4000}<0.1$. The sum of the losses $d+2\sqrt u$ is bounded by a constant times the initial L and tends to zero. At the stopping value take one last inward step d for the gap comparison. For all sufficiently small t the entire process stays outside radius 0.5. We now have $u=O(D+h^2)$ by $2h\sqrt D\le h^2+D$. Apply the continuous energy estimate $t+(n+1)u$ on the retained domain. This proves the upper order.

## 4. Two separate mechanisms attain this order

If $h^2\ge D$, use [the interlaced construction](INTERLACE.md) with N the next even integer at or above $1/h$. Its spacing is at most h and asymptotic to h. The record is exact and the deviation at 1/2 has the stated order.

If $D\ge h^2$, put the entire allowance in the velocity gap. For $0<D\le1$ add to both reference energies the same function

$$
f(P)=\lambda D\log\left(1+\frac{P^2}{D(1+P^2)}\right),\qquad \lambda=0.01 .
$$

This last witness is an exploratory check after the slope plan. The fixed-momentum gap stays exact. Write $A=D+(1+D)P^2$. The derivative is $2\lambda DP/[A(1+P^2)]$ of magnitude at most $\lambda\sqrt D$. The second derivative equals $2\lambda D/[A(1+P^2)]$ times $1-2(1+D)P^2/A-2P^2/(1+P^2)$. It is bounded below by $-6\lambda/(1+P^2)^2$. Both reference curvatures are at least $1/[2(1+P^2)^{3/2}]$. The branches are strictly convex with calibrated minimum and unchanged limiting speeds. The heavy speed at 1 remains below 4/5, and both stationary momentum magnitudes at 4/5 stay below 4 because f increases radially. This example does change rest curvature, which R05G leaves free.

At a fixed velocity the reference stationary momenta are x and 2x. The difference $f(2x)-f(x)$ lies between zero and $\lambda D\log4$. For each level the true lag shift lies between f at the corresponding reference momentum and that value minus $36\lambda^2 D$. Indeed on the segment between minimizers the reference curvature is at least 1/72, and minimizing a quadratic cost minus the Lipschitz allowance gives this loss. The dual discrepancy is at most $(\lambda\log4+36\lambda^2)D<D$ for every velocity in the measured ball. Yet $f(1/2)=\lambda D\log(1+1/(5D))$. This proves the remaining lower order. Taking the two regimes together gives a matching worst-case order, without claiming matching constants.

## Audit

* The slope sampler started with 400,000 pairs in dimensions 1, 2, 3 and 7. After geometric filters, 190,810 remained. The maximum measured ratio was below 0.557. The filter only tests the local algebra, without asserting a joint physical realization.
* The 75-digit schedule checks cover 18 pairs of h and D. Six coarse cases fail to retain the required margin or to initialize. At $h=10^{-9}$, D=0 the 34 slope steps and final comparison retain radius 0.5065 and give an energy bound below $2.206\times10^{-12}$. At $h=10^{-12}$, D=0 the analogous 50 steps give less than $3.04\times10^{-18}$. The first method can be better at finite tolerances. These calculate conservative schedules without enumerating the grids.
* The noise check uses 72-digit arithmetic at 86 velocities for each of five D values. All sampled residuals used less than 1.39% of D. The proofs above carry the uniform claims.
* A practical design would need independently measured velocities and momenta, with uncertainties in level energies, recoil and direction. An error floor in any of them cannot be removed by decreasing mesh spacing. A higher priority than further numerical refinement is an external mathematical review of the two supporting velocities, coverage certificates and lower constructions.
