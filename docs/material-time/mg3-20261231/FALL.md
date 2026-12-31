# R05E · Why testing a clock and dropping it from rest can still miss a change

[Scope and plan](FALL-PLAN.md) · [symbolic and numerical checks](fall.py) · [readout](fall.json)

[Time Matters D1-097](https://github.com/clickbytes/time-matters/blob/4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1/proofs/D1-097.md) demonstrates universal redshift with non-universal fall in a particular walk. Here we ask a different question. Can a common phase correction preserve internal clock readings **and** the acceleration of different carriers? Which extra assumption makes moving probes informative?

## Fixed model

Use one laboratory coordinate, c=1, |v|<1 and s=√(1−v²). Two carriers have distinct positive rest parameters m and M. At the same position x take the same prescribed positive static function b(x), a common smooth correction A(x,v), and

$$
L_m=-m b(x)s-A(x,v),\qquad
A(x,0)=A_v(x,0)=A_{vv}(x,0)=0.
$$

These conditions fix the rest reading, an endpoint convention and rest inertia. Adding a total derivative χ′(x)v does not change trajectories. For the argument we require a positive velocity Hessian of each L and use smoothness for mixed derivatives. The difference of the two lag rates at the same x,v is always (M−m)b s.

Writing w=Aᵥᵥ, D=Aₓ−vAᵥₓ and g=b′/b, the Euler–Lagrange equation gives

$$
(mb/s^3-w)\dot v=-mb'/s-D.
$$

At rest this yields −g for every branch in the model. At a shared position and velocity, equality of accelerations of the two distinct carriers is equivalent to

$$
D+g s^2 w=0.
$$

Subtract the original equations at equal acceleration to obtain the value −g s², then substitute back. This reference force is specific to the stated scalar action. It is not a universal formula for coordinate acceleration in general relativity.

## Two different answers

If A is independent of x, D vanishes. At a point with g nonzero, universal fall over a connected speed interval containing zero forces w=0 there. Thus A is affine in v on that interval and the chosen zero conditions remove it. Merely checking release from rest does not suffice. For example A=v⁴/20 passes the rest test and changes the acceleration at nonzero speeds.

If A depends on position, differentiating the compatibility condition in v gives

$$
-vw_x+g\,\partial_v[(1-v^2)w]=0.
$$

Conversely this equation and the rest conditions recover the compatibility condition by integration at fixed x on a velocity interval containing zero. Along the reference trajectories dx/dt=v and dv/dt=−g s², both b/s and b²w are constant. On connected characteristic segments w=b⁻²H(b/s). Distinct disconnected segments at the same b/s may carry different values. In a monotone observed interval b∈[b₀,b₁], with complete speed coverage, every characteristic with b/s≤b₁ reaches a rest point or has one in its closure, possibly under backward continuation. Continuity suffices in the latter case. There w vanishes. The implied local speed range is

$$
|v|\le\sqrt{1-(b/b_1)^2}.
$$

Above that range the characteristic need never meet a measured rest point. With reduced observation support one must check the entire connecting segment. A single measured speed at one point cannot enforce the differential equation elsewhere.

The [independent derivation](FALL-REVIEW.md) also explains which high-speed boundary data rule out the construction.

## Constructive escape at larger speed

Take b=x on [1,2], m=3, M=4. Put H(z)=exp(1−1/((z−2)(4−z)))/4 on 2<z<4 and zero outside. This smooth function lies in [0,1/4]. Define

$$
A(x,v)=\int_0^v (v-u)\,b(x)^{-2}H\!\left(\frac{b(x)}{\sqrt{1-u^2}}\right) du .
$$

This gives the required w, an even A, the three rest conditions and a strictly positive velocity Hessian since mb/s³≥3. A is not a total derivative because its second velocity derivative is nonzero inside the support. The exact compatibility equation makes the coordinate accelerations identical everywhere. After the support ends A may remain affine with a nonzero offset. It is w, not necessarily A, that has compact support along speed. Phase differences between levels on one path cancel A. A path-dependent phase, conjugate momentum or independent coupling law can still distinguish this construction.

The script checks the symbolic equations and uses direct quadrature of the action with fourth-order finite differences in position and velocity. Across two laws, three positions, six velocities and two masses, the maximum absolute difference in acceleration from the formulas was 3.11 × 10⁻⁸ or less in the chosen units. This is a numerical consistency check, not an observational limit. Both a nonzero motion-dependent difference and an exactly universal fall with nonzero w were tested. A field equation, backreaction, bound states, detector response and physical time standards remain unspecified.
