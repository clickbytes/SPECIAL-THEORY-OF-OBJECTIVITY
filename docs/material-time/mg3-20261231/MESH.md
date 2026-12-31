# R05G · Finite samples can control energy between the grid points

[Exploratory plan](MESH-PLAN.md) · [Continuous bound](STABILITY.md) · [Arithmetic checks](mesh.py) · [Recorded runs](mesh.json)

## Scope and answer

Use the calibrated, differentiable, strictly convex branches and both independent gap measurements of R05C. Fix units with m=1, M=2, R=1 and c=1. These constants illustrate the issue without a nearly degenerate level pair. Work in any fixed finite dimension. Take two nets of covering radius at most h contained in the respective balls of momenta up to 1 and velocities up to 4/5. Require independent certificates that the heavy speed at momenta up to 1 is at most 4/5 and that both stationary momentum magnitudes on the velocity ball are at most 4. The reference branches satisfy these assumptions. The two gap residuals at the samples have absolute upper bounds summing to D. These are simultaneous errors relative to the conventional record, including calibration. A missing direction or an uncovered boundary can violate the hypotheses.

For $t=D+h^2$ small and positive, the uniform error of **each individual energy** on the inner half ball is at most

$$
O\big(D\log(1/t)+h^2\log^2(1/t)\big).
$$

No uniform curvature of the alternative branches is assumed. The proof uses the curvature of the two known reference functions. The improvement over a first-order mesh term costs an interior margin. In one dimension an exact regular grid still admits an invisible deviation of order $h^2$. This first example leaves a logarithmic gap between lower and upper estimates at D=0.

## A step that can be repeated

Write $S_a(P)=\sqrt{a^2+|P|^2}$. On this unit ball the two reference Hessians lie between $kI$ and $I$, for $k=1/3$. Indeed the radial eigenvalues at the outer edge are $1/2^{3/2}$ and $4/5^{3/2}$. The first is slightly smaller. Set

$$
\rho=\frac{\sqrt{2}+1}{\sqrt{5}+2},\qquad
n=\left\lceil\frac{\log t}{\log\rho}\right\rceil .
$$

If the sum of continuum gap errors on any ball of radius up to 1 and its required velocities is u, the two individual errors are at most $t+(n+1)u$ by the R05C inequalities with both indices n. This uses $1/2<\rho$, $S_1(1)-1<1$ and the extra heavy-branch allowance. The ordinary gradient bounds first give $u=D+(4+8+4/3)h$ on the whole unit ball. The velocity certificate suffices since the comparison speed is at most $1/\sqrt 2$ for the infimal convolution C in R05C.

Suppose the two energy errors are bounded by e on the ball of radius r. Then $|C-S_2|\le e$ there too. Its minimizer stays inside the ball by the calibrated minimum, and the reference minimizer is P/2. C is convex and differentiable by the unique minimizing split and smooth complementary cost.

Let $T=\sqrt e$. At distance at least 2T inside the ball, the gradient error for each of the three functions is at most 2T. To see this, compare the supporting plane in any unit direction with the reference at a forward step 2T. The value errors contribute at most $2e/(2T)$ and reference curvature contributes at most T. Reverse the direction for the opposite inequality.

Now restrict the target to radius $r-d$, where

$$
d=2T+(5T+h)/k.
$$

Only perform this step when $r-d\ge1/2$. For the momentum gap, the segment to a nearest sample stays in the gradient-controlled region. Its residual changes by at most $4Th$.

For the other gap the required velocities are the gradients of C and of the heavy energy. Their magnitudes are at most $v_2(r-d)+2T$ with $v_a(x)=x/\sqrt{a^2+x^2}$. The whole segment to the nearest velocity sample has magnitude at most $v_2(r-d)+2T+h$. At radius $r-2T$ the outward derivatives of either energy are at least

$$
v_2(r-2T)-2T\ge v_2(r-d)+3T+h.
$$

Thus every stationary momentum for those segments is interior to that smaller ball. Indeed along every ray the derivative of energy minus the velocity pairing is then positive at its boundary. The same holds for the references. Strong monotonicity of the **reference** gradient bounds each momentum error by $2T/k$. The dual gradients are minus the stationary momenta. Hence the velocity-gap residual changes by at most $4Th/k$. Only the two required velocities per target momentum enter the continuum comparison, even though the samples cover a larger region.

Consequently the next uniform error bound is

$$
e'=t+(n+1)\left[D+4(1+1/k)h\sqrt e\right]
\le K(t+h\sqrt e),\qquad K=1+4(n+1)(1+1/k).
$$

Stop once $e\le4(Kt+K^2h^2)$. Above this threshold $e'<3e/4$. The initial error tends to zero as t tends to zero. The sum of the consumed margins tends to zero as well, since $h<\sqrt e$ during each step and the successive square roots are bounded by a decreasing geometric progression. Thus for small enough t the iteration reaches its threshold while retaining at least the inner half ball. This proves the claimed order. At a particular finite spacing always test the actual margins.

## What can still hide

In one dimension take $h=1/N$ with N a multiple of 5, sampling momenta and velocities at multiples of h including both respective boundaries. Keep the heavy branch. Replace the light one by

$$
S_1(P)\ \pm\ \frac{h^2}{2048}\,[1-(4P/h-2)^2]_+^3.
$$

The correction is twice continuously differentiable, supported on $[h/4,3h/4]$. Its curvature magnitude is at most $16\cdot6/2048<1/3$, using the polynomial $-6+36z^2-30z^4$ on $[-1,1]$. Strict convexity and all rest and coverage conditions persist. All sampled momenta miss the support. The reference light stationary momentum for a sampled nonzero velocity has magnitude at least h. It remains stationary and unique. Zero also lies outside. Both gaps therefore agree exactly at every sampled point, while at $P=h/2$ the two possibilities differ by $2h^2/2048$. The construction only requires a finite grid. It does not impose a uniformly bounded fourth-order remainder.

## Numerical audit and exclusions

| h | D | First bound | Steps | Returned bound | Retained radius |
|---:|---:|---:|---:|---:|---:|
| 10⁻⁵ | 0 | 0.00560 | 0 | 0.00560 | 1 |
| 10⁻⁷ | 0 | 7.867 × 10⁻⁵ | 3 | 2.775 × 10⁻⁸ | 0.8286 |
| 10⁻⁹ | 0 | 1.0001 × 10⁻⁶ | 4 | 3.338 × 10⁻¹² | 0.9822 |
| 10⁻¹² | 0 | 1.334 × 10⁻⁹ | 4 | 8.976 × 10⁻¹⁸ | 0.9993 |
| 10⁻¹² | 10⁻¹⁴ | 7.873 × 10⁻¹⁰ | 1 | 6.265 × 10⁻¹³ | 0.9995 |

Rounded illustrations. At 10⁻⁵ the first shrink would consume too much radius. At 10⁻³ the stopping threshold itself exceeds the initial allowance. Neither gains resolution. The script audits 16 schedules including both failures to improve. It computes the bounds without materializing enormous nets. A binary64 comparison of two nearly equal outward speeds lost the strict inequality on tiny examples. The script repeats the margin comparison and recurrence with 65 decimal digits. A preliminary calculation using only the heavy radial curvature was corrected to the common 1/3 bound above. No interval arithmetic is claimed.

The separate grid test actually solves 35,560 stationary problems across N=10,100,1000,10000 and both signs. The largest absolute dual residual was below $4\times10^{-16}$. The exact argument is the certificate. No speed or momentum measurement has been collected. The next question is whether a structured sampling design can remove either logarithmic loss.
