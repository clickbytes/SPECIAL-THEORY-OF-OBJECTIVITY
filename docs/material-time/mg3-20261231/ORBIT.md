# R04B · One more orbit can leave the same ambiguity

[Protocol](ORBIT-PLAN.md) · [exact design check](orbit.py) · [result](orbit.json). This is a hypothetical two-response model for a co-located reader. It is not a reduction of flight data. The quantities below are perturbations of a clock **ratio**. A common relativistic factor cancels.

## Exact signals

Use a single Newtonian central mass, true anomaly f, semilatus rectum p, eccentricity 0 ≤ e < 1 and u = √(GM/p)/c. Let P point towards periapsis and Q along the velocity there. For a circle choose an arbitrary phase origin. Write w = W/c for a constant frame boost in velocity units divided by c. To the specified order the dimensionless potential and velocity are

$$
U=-u^2(1+e\cos f),\qquad V=u[-P\sin f+Q(e+\cos f)] .
$$

Consider y = log(A/B) = a_i + b U + d |V+w|²/2 with an unknown additive zero for each orbit i. The signs in this equation use a negative potential. No real preferred frame, anomaly, coupling or gravitational source law is inferred. Calibration of V, U and each response derivative must come from outside the fit.

For known w the cosine and sine coefficients of the two regressors are the columns of

$$
H_i=\begin{pmatrix}
-u_i^2 e_i & u_i^2 e_i + u_i w\cdot Q_i\\
0 & -u_i w\cdot P_i
\end{pmatrix}.
$$

With independent support for the constant, sine and cosine, a single orbit identifies both slopes precisely if e is nonzero and w has a periapsis component. A circle supplies at most one column. An out-of-plane boost or a purely tangential one leaves at most a cosine on a single orbit. Sampling only the two apses loses the sine even when the frame would allow separation.

For several orbits stack the H matrices. Two rank-one designs can suffice. In our example the common w is normal to the first plane and tangent at the second periapsis. The two cosine ratios differ. For w=0 no number of such orbits with independent offsets suffices.

Even full rank need not be useful. For orthogonal equal-norm cosine and sine after intercept removal, normalize each signal column. If the second column has absolute sine/cosine ratio r>0 and the first is nonzero, the two-column condition number is (√(1+r²)+1)/r. At r=0.001 it is about 2000, at r=1 it is 2.414. Real observation times and covariances change this calculation.

## A persistent ambiguity for unknown w

The energy integral U+|V|²/2 = E_i is constant. After absorbing constants into each intercept, data identify at most

$$
(b-d) U + (d w)\cdot V .
$$

Only four linear combinations of five lifted coefficients remain, even on many planes. For any nonzero d′ set b′=b−d+d′ and w′=d w/d′ and adjust each intercept. This is an exact alias in this model when the new frame is allowed. At d=0 the frame is unobservable. When physics fixes w externally the preceding known-frame test applies instead.

The raw rational design uses four quadrature points plus (cos f,sin f)=(3/5,4/5). For one, two and three specified eccentric orbits the ranks after offsets are 2, 4 and 4. The first implementation incorrectly expected 3 on one orbit. The failing assertion exposed the two-harmonic ceiling. The expectation was corrected to 2 with no change of input or rank algorithm. The program checks 24 known-frame configurations against H, missing support, conditioning and equivalence of (b,d,w)=(3,1,w) and (4,2,w/2) after subtracting orbit zeros. These are synthetic basis coefficients, freely scalable together. Output keys have suffixes 0 for circular, 1 for one eccentric orbit, 2 and 3 for additional planes.

A matched observation immediately after an idealized velocity change at fixed position with **nonzero kinetic energy change** raises the three-orbit lifted rank to 5. Giving that observation a new offset leaves rank 4. The extra constraint comes from energy variation on the same calibration, not simply from more samples. With a fixed source frame even one eccentric orbit and the matched change suffice. A pure rotation at unchanged speed does not break the energy relation. The rank calculation assumes zero transient and a shared reference. It does not show that an impulsive change is experimentally clean. Independent offsets, temperature, acceleration, propagation and unequal integration windows must be priced before designing flight hardware.

## Connection to published tests

The [Rb/Cs longevity and potential test](https://pubmed.ncbi.nlm.nih.gov/23002732/) reports a differential slope against potential. [Tobar and colleagues](https://arxiv.org/abs/0912.2803) explicitly specify boost frames and include rotation. Those analyses are not the same observing design as this toy point orbit. An omitted daily velocity can add independent information. We did not refit either experiment. The next step is a covariance-weighted design using actual epochs, independently calibrated velocities, source convention, rotation, gaps and common systematic terms. The present result is a warning against treating a single seasonal slope as two independent constraints.
