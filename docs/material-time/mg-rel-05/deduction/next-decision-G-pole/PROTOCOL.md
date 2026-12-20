# G-pole — exact integer Dirichlet bound and numerical Schur-series brackets

20 December 2026. Development follow-up to ../next-decision-G-modes (3fe6ed5132). The harmonic and quadratic archive results are known. Test all same 144 paired histories and 832 edited arms at g5. No fresh holdouts or outcome tuning. Obtain the interior operator exclusively from the untouched g5 control. The passive replay's g3 terminal identities imply all arms share this interior block.

Let L=D-A be the combinatorial Laplacian, partitioned into old g3 vertices and interior vertices created later. The first eliminated Dirichlet level δ* is the smallest generalized eigenvalue of L_ii v=δ* D_i v. Construct a positive integer test vector w by solving L_ii t=D_i 1, rounding 2^30 t, and verifying int64 products cannot overflow. With denominator q=2^40 calculate p=min_i floor(q (L_ii w)_i/(D_i w)_i) by arbitrary-precision integer arithmetic. Require p>0, verify the integer inequality q L_ii w≥p D_i w at every interior vertex, and retain p/q as an exact rational lower bound δ. This follows by the positive weight quadratic-form decomposition of the symmetric M-matrix, not a floating Ritz estimate. Use a separate positive inverse-operator eigenvalue estimate for δ*, check its residual, and compare it to δ. The full integer vector may be regenerated from recorded controls; retain its SHA256.

In harmonic coordinates, write B=D_i P_i, where P extends old vertex values to the interior harmonically. The exact dynamic Schur complement below the first interior pole is

S(λ)=K−λH−λ² B^T(L_ii−λD_i)^(-1)B.

With J=B^T L_ii^(-1) B and 0<λ<δ, the exact Loewner bounds are

K−λH−λ²J/(1−λ/δ) ≼ S(λ) ≼ K−λH−λ²J.

Because the interior block is positive definite, the number of negative eigenvalues of S determines the full generalized inertia. At a positive λ where the second eigenvalue of the lower matrix is robustly positive, λ is a lower bound on the full gap. At a λ<δ where the second eigenvalue of the upper matrix is robustly negative, λ is an upper bound. The harmonic Rayleigh upper bound is also available even above δ.

Compute the lower endpoint by fixed 36-step monotone bisection on [0,min(δ*(1−1e−6),harmonic gap)], requiring positivity of the second eigenvalue with guard 256 n eps max row-absolute-sum. For the upper endpoint first test the quadratic root padded upward by 1e−5, provided below δ and the second upper-matrix eigenvalue is below the negative guard. Otherwise use the harmonic gap padded upward by 1e−5 and mark fallback. No measured treated gap initializes endpoints or determines guards. These matrix bounds are exact-arithmetic results, but reconstructed K,H,J and eigenvalue signs are numerical: do not call the resulting archive bracket an exact rational certificate. Check both endpoints independently with native C guarded dynamic elimination v3; ambiguous or failed counts remain withheld. Compare every bracket against archived g5 reference after computation, retain all rows, relative widths, upper mode, pole proximity and discrepancy. A bracket passing numerical endpoint checks is admitted for this development study only.

The two already known largest quadratic errors (A4r2 h121 root0 far and h70 root0 far) receive an independent rational inertia diagnostic at the midpoint between their measured and quadratic g5 gaps, rounded down to denominator 10^9. This threshold is retrospective and verifies an overestimation, not a prediction. Reconstruct edited g5 hashes first; the exact sparse Fraction congruence is a separate bounded worker, 90 seconds maximum per graph. Retain any timeout or zero pivot. Report how many g5 arms have harmonic/quadratic roots beyond the exact pole lower bound; a failed sufficient condition is not proof of crossing the true pole.

Fixed exact small controls exercise the torsion inequality and Schur brackets. Use one BLAS thread, 3 GiB VM, nice 10. No large dense matrices or production output writes. No change of a solver release or scientific hypothesis level.
