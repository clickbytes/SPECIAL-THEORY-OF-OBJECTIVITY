# R05C · Independent review of the two-support argument

[Claim and notation](STABILITY.md) · [Decimal replay](stability_replay.py) · [Output](stability_replay.out)

31 December 2026. This is an internal mathematical check. The derivation and reported controls were visible before the replay. The review does not certify that two suitable experiments exist.

**Support.** The lower bound on the convolution follows by applying each velocity dual at the same velocity before minimizing in the momentum allocation. Equality follows at the unique minimizer, which exists because the light energy is bounded below and the additional mass shell grows at infinity. Conversely the heavy energy is attained at its own gradient. The two velocity supports can differ. The stated coverage condition is sufficient. The second support cannot be inferred merely from a low-speed bound or from a mass shell imported into the reconstruction.

**Iteration.** The calibrated light minimum places the minimizer and the complementary momentum inside the tested ball. The upper step uses a trial allocation. The lower step must use the true minimizer so that the ball bound applies. The two lower cost bounds combine with a weight in [0,1]. The ratio of conventional kinetic energies has positive logarithmic derivative away from zero and limiting ratio m/M at zero. These facts give the stated contraction without assuming the physical branch is radial or uniformly curved. The optional Hessian argument needs its extra lower bound on the whole connecting segment. Finite nets require an actual covering radius and a bound on the stationary momenta between measured velocities.

**Directional failure.** In the anisotropic example the maximizer t of the auxiliary one-dimensional supremum satisfies

$$
t=2\varepsilon(P_y+t)/S_a(P+t e_y).
$$

Since $2\varepsilon<a$, this t has the sign of $P_y$ off the axis, and vanishes on the axis. The maximizing branch is unique by strict concavity. Differentiating the optimized excess at fixed momentum gives

$$
\partial_a(E_a-S_a)
=a\left[\frac1{S_a(P+t e_y)}-\frac1{S_a(P)}\right]<0
\quad(P_y\ne0).
$$

Thus every off-axis fixed-momentum gap is strictly smaller than its conventional value for this family. On the axis the individual energies coincide with their conventional values. The velocity gap agrees identically because the perturbation cancels. An axis-only measurement misses an entire directional discrepancy, even with exact velocity data.

**Replay.** Run `python3 -B stability_replay.py` next to `stability.json`. Python 3.12.16 standard-library Decimal arithmetic at 75 digits reproduces the twelve integer minimizers and their bounds by iterating the first differences directly. Bisection in the auxiliary variable reproduces all twelve directional examples. Comparison with the archived rounded decimals uses absolute tolerance 1e-16. The replay does not refit the data or determine whether the envelope is optimal.
