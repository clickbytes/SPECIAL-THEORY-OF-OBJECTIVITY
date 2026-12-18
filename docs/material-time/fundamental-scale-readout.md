# Fundamental scale and Lorentz emergence — MIDDLEGROUND research checkpoint
2026-12-18 · exploratory, conditional mathematics and synthetic controls · no accepted physical law or empirical anomaly

## Decision in brief

The strongest constructive route identified is a **dynamically generated dimensionless gap on a common, statistically isotropic Euclidean relational substrate, followed by reflection-positive continuum reconstruction**. This gives both a scale and a Lorentzian effective description in a known class of models, without postulating Lorentz boosts at the microscopic level. It is not a fundamental derivation of the universe: the graph, local constraint, dimension, symmetry class, coupling, state, continuum limit and relation to actual matter are still inputs. The graph selection test below is negative. Exact microscopic Lorentz invariance generally fails on a regular bounded-band lattice; interacting-sector velocity convergence is possible but may be too slow.

The result therefore sharpens the programme into independent gates: (A) graph/relational structure; (B) scale selection relative to a microscopic count or independent physical yardstick; (C) common cone including interactions and gravity; (D) actual clocks/transport; (E) empirical validation. No hypothesis or registry promotion. Existing D1-127 exclusion and empirical acquisition gates remain in force.

## 1. Why scale alone cannot imply Lorentz symmetry

Separate: a choice of units, a dimensionless ratio of physical scales, a local metric conformal factor, a causal cone (signature and null directions), and a conversion speed. These are not interchangeable. The metrics ell² I and ell² diag(-1,1,...,1) have the same |determinant| and nominal length ell, but different signatures. Even fixing Lorentzian signature and determinant leaves tensors with different cones relative to a fixed apparatus. Galilean kinematics can also contain a material length scale.

**Conditional cone-volume theorem.** In tangent dimension d>=3, take eta=diag(-1,1,...,1). If an invertible linear A maps the entire future Lorentzian cone onto itself then Q=A^T eta A has Q((1,n),(1,n))=0 for every unit spatial n. Subtract the expressions for n and -n to get Q_0i=0. The remaining quadratic form is constant on the unit sphere; polarization gives Q_sp=-Q_00 I. Timelike interior fixes Q=lambda eta with lambda>0. If an independently normalized volume is preserved, |det A|=1; determinants give lambda^d=1, hence A^T eta A=eta. Spatial/time orientations specify the subgroup. This derives the normalization-preserving Lorentz group *given an existing cone*. It does not derive the cone, inertial flatness or matter dynamics. With arbitrary curvature it is a local tangent statement. The established continuum causal-order/conformal result in appropriate distinguishing Lorentzian spacetimes is related; it does not apply to a general finite poset without proving manifold-likeness. See [Surya, Living Rev Relativ 22, 5 (2019)](https://doi.org/10.1007/s41114-019-0023-1).

**Independent kinematic route.** For homogeneous inertial coordinates with a common origin, parity and reciprocity, write a collinear boost in (t,x) as [[A,C],[-Dv,D]]. Inverse B(-v) implies A=D and A²+A v C=1 (nondegenerate near identity). Closure of collinear boosts in this same family forces C(v)/(v A(v))=-K independent of v by equating diagonals of B(v)B(w). Thus
x'=gamma(x-vt), t'=gamma(t-Kvx), gamma=(1-Kv²)^(-1/2), composition (u+v)/(1+Kuv). K=0 is Galilean; a rotation-like K<0 is not compatible with global time-oriented boost causality under the relevant extra assumptions. A common finite invariant signal speed c selects K=1/c². Spatial isotropy and the usual rotation structure extend this to 3+1. This is a conditional group derivation, not a derivation of the relativity principle, finite universal c or unit of length. See [Lévy-Leblond, Am J Phys 44, 271 (1976)](https://doi.org/10.1119/1.10490).

Independent read-only mathematical review for HRCM #56 checked both arguments, the compensator below and the full D1-127 proof; no disagreement found. D1-127 excludes its specified continuous family of two mass-linear split-step walks, not these Hamiltonian and Euclidean models. No HRCM claim generated.

## 2. Positive local Hamiltonian: approximate Lorentz dispersion and failure of universal mass-scale explanation

Start with preferred evolution t, common spatial spacing a, and local stable quadratic Hamiltonian
H=1/2 sum_x [pi_x² + omega0² q_x² + kappa sum_i(q_(x+e_i)-q_x)²].
No microscopic boosts. Fourier modes give omega²=omega0²+4 kappa sum_i sin²(k_i a/2). At small ka,
omega²=omega0²+c_eff² |k|² - c_eff² a² sum_i k_i^4/12+O(a^4 k^6), c_eff=a sqrt(kappa).
The invariant approximation is E²=m²c_eff^4+c_eff²p² for E=hbar omega, p=hbar k, m=hbar omega0/c_eff². The gap omega0 and stiffness kappa are independent model parameters. The improved stencil adds (4/3) sin^4(ka/2) per axis to the symbol 4sin²(ka/2); its q^4 term cancels, leaving -q^6/90. Neither lattice is exactly Lorentz invariant globally. The mass-shell residual normalized to gap squared, for gap .1 and the worst of axis, face and body direction:

| ka | nearest | improved | largest relative phase error nearest / improved |
|---:|---:|---:|---:|
| .01 | 8.33e-8 | 1.11e-12 | 4.17e-8 / 5.56e-13 |
| .10 | 8.33e-4 | 1.11e-6 | 4.14e-4 / 5.55e-7 |
| .25 | .03248 | .0002698 | .01412 / .0001345 |
| .50 | .51651 | .016978 | .05293 / .007290 |
| 1.00 | 8.06046 | 1.01640 | .86895 / .22034 |

All 4 gaps and 3 directions pass the low-k gate; both stencils fail exact invariance at finite k. The relative mass residual can exceed one because the lattice error is compared with a small rest gap squared, not with total E². Comoving carrier phase omega-k·v_g matches omega0 sqrt(1-v_g²/c_eff²) only in the continuum. A wave carrier is not a measured material clock.

For a multiplet with positive time-kinetic G, normalize fields by G^(-1/2). Dispersion solves eigenvalues of M+k²B. If B=c²I then all masses have one limiting speed. Conversely if all branches equal m_i²+c²k² on an open interval, trace and trace of square give tr B=nc², tr B²=nc^4, hence tr(B-c²I)²=0, so B=c²I for symmetric B. General kinetic normalization gives B_original=c²G. Mass mixing alone does not force this. In 100 randomized rotated M/B trials, max residual for common B was 1.33e-15, generic B was .439943 at k=1; generic small-k slopes ranged .6422–1.4398 and asymptotic squared speeds .64,1,1.44. The requirement concerns characteristic principal tensors, not total rest masses.

**Finite-band exact exclusion.** A finite-dimensional finite-range Bloch Hamiltonian H(q) is bounded and analytic periodic on real q. If a positive KG branch E(q)=sqrt(m²+c²q²) for all q in a nonempty interval, det(H(q)-E(q)I)=0 there; real-analytic continuation on the positive q axis forces zero there everywhere, contradicting bounded H as q→infinity. For squared-frequency analytic matrices use det(A(q)-(m²+c²q²)I) and entire continuation directly, including eigenvalue crossings. This excludes exact relativistic dispersion in that restricted microscopic class; nonperiodic, nonlocal, unbounded and continuum-limit cases are outside the claim.

## 3. Exact quantum critical mechanism: transverse-field Ising chain

H=-J sum Z_i Z_(i+1)-Jh sum X_i, h>0. The known Jordan-Wigner solution gives E/(2J)=sqrt((1-h)²+4h sin²(ka/2)); no mass parameter in the spin Hamiltonian. Bulk transition h=1 is self-dual (bond and field exchange, overall energy rescaling); exact gap vanishes there. The gap Delta=2J|1-h|, speed c_eff=2Ja sqrt(h)/hbar, spectral imaginary-momentum length xi=a/|ln h|. The latter follows setting cos(ka)= (1+h²)/(2h) at the analytic zero; it is not every operator's actual correlation length. Consequently
Delta xi/(hbar c_eff) = |1-h|/(sqrt(h)|ln h|)=2 sinh(|ln h|/2)/|ln h| -> 1.
For h=.99, xi/a=99.499 and ratio 1.000004209; h=.999 gives 999.500 and 1.00000004171; h=1.001 gives 1000.500 and 1.00000004163. Criticality yields a hierarchy relative to a; J,a,h and dimension are not derived.

Direct bit-basis sparse spin diagonalization independent of the fermion matrix checked 15 open chains (N=4,6,8,10,12, h=.8,1,1.2) with max difference 9.09e-14 J. At h=1 open-chain gap=4J sin(pi/(4N+2)), N gap/J tends to pi (3.138526 at N=512). For h<1 the open-chain parity/edge-state splitting is not the bulk gap. The explicitly scaled family J=1/(2a), h=exp(mu a), hbar=1 converges to E²=mu²+p² as a→0; for mu=p=1 relative squared-energy error .2214 at a=.2 and .01258 at a=.0125. This demonstrates continuum emergence and deliberate tuning, not predictions of c or mu. Known physics [Pfeuty, Ann Phys 57, 79–90 (1970)](https://doi.org/10.1016/0003-4916(70)90270-8).

## 4. Strongest constructive candidate: constrained O(N) substrate, dynamically generated scale, common Euclidean symmetry

At sites of a d-dimensional Euclidean graph (no axis singled out), take n_x a unit N-vector, S=(N beta/2) sum_(x,mu)|n_(x+mu)-n_x|². No explicit mass. Put phi_x=sqrt(N beta) n_x and impose phi_x²=N beta with a Lagrange multiplier. Integration of N components yields the extensive saddle effective action per component and vertex f(m²)=1/2[Tr log(L+m²)/V - beta m²]. Uniform symmetric saddle requires beta=I_d(m)=Tr (L+m²)^(-1)/V. For the hypercubic graph L(q)=4 sum sin²(q_i/2). I_d(m) is strictly decreasing for positive m. The UV graph scale a remains; m is dimensionless and dynamically fixed given beta, not freely inserted. In d>2 beta_c=I_d(0) is finite; the disordered symmetric positive-gap phase has beta<beta_c, ordered phase requires condensate. In d=2 there is no finite beta_c; large beta generates exponentially small gap. This is known large-N nonlinear sigma/spherical-model physics, not a novelty claim. [Moshe and Zinn-Justin, Phys Rep 385 (2003) 69–228](https://arxiv.org/abs/hep-th/0306133).

Independently compute the integral using Schwinger parameter:
I_d(m)=integral_0^infty exp(-m² t)[exp(-2t) I_0(2t)]^d dt,
where I_0 is modified Bessel. Direct Fourier-grid integration (64^d) agrees with heat-kernel at m=.3,1 in d=2,3,4 to max 8.87e-10. Root residual max 2.85e-14. d=2 logarithmic slope at m=.001 is .159155943 vs 1/(2pi)=.159154943. d=3 beta_c=.252731009859 and critical difference/m=.079589626 vs 1/(4pi)=.079577472. d=4 beta_c=.154933390231; difference/[m² ln(1/m²)]=.00852907 at m=.001, theoretical leading .00633257, significant slow log correction retained.

In d=4:

| beta/beta_c | m (saddle) | xi/a (transfer spectral length) |
|---:|---:|---:|
| .5 | 2.355665 | .499149 |
| .9 | .677024 | 1.504397 |
| .99 | .171804 | 5.827744 |
| .999 | .047405 | 21.096968 |
| .9999 | .0135123 | 74.007208 |

The physical dimensionless ratio (for a graph cell counting density a^-4 in Euclidean coordinates) is rho xi^4=(xi/a)^4, ≈3.0e7 at .9999. Common rescaling a and xi does not change it; this is a calibration by count, not an absolute dimensionful observable. Nor is the Euclidean cell count automatically a Lorentzian spacetime volume.

**Reconstruction.** Choose any Euclidean axis and partially Fourier transform others. In lattice units the covariance in that direction is
C(n,q)=exp(-epsilon |n|)/(2 sinh epsilon),
cosh epsilon=1+[m²+4 sum_spatial sin²(q_i/2)]/2.
For positive indices i,j, C(i+j,q)=u_i u_j/(2 sinh epsilon), u_i=exp(-epsilon i), gives a positive semidefinite reflection Gram. Gaussian characteristic functions extend reflection positivity through Wick/Gaussian factorization. The positive transfer spectrum permits reconstruction of a Hamiltonian; reflection positivity, covariance and the other analytic regularity/clustering conditions of the continuum Osterwalder-Schrader theorem are important, not optional. [OS II, Commun Math Phys 42, 281 (1975)](https://doi.org/10.1007/BF01608978). The exact lattice dispersion is not Lorentz invariant. At long wavelength the continuum Euclidean kernel q_0²+q_space²+m² has rotational symmetry. Analytic continuation of a chosen axis to real time produces E²=p²+m_phys² in common units; Euclidean rotations involving that axis continue to Lorentz boosts (imaginary rotation angle becomes rapidity). This is a constructive Lorentzian description, not a claim that physical time is imaginary or a selection of a preferred physical direction.

Max independent Fourier-vs-transfer covariance disagreement 6.04e-14; normalized reflection Gram min eigenvalue -5.28e-16 (roundoff). At finite gap the exact small-q squared-speed coefficient epsilon0/sinh epsilon0 is .999850 for m=.03, .998337 for .1, .985265 for .3, .860818 for 1, all tending to 1 as m→0. At finite a orientation and dispersion corrections remain. 4D interacting continuum nontriviality, chiral fermions, gauge dynamics and dynamical gravity are not established by this uniform large-N scalar saddle.

**Why common symmetry helps:** signed permutations of all d Euclidean axes, acting trivially on scalar species indices, force every quadratic principal tensor K_ab,mu,nu = K_ab delta_mu,nu (sign flips rule out cross axes, permutations equalize diagonals). Positive common K is normalized by field redefinition; one reconstruction therefore supplies a common quadratic light cone even with differing mass matrices. This uses a common symmetry class, not Lorentz at microscopic input. It requires the scaling limit to retain full continuum rotations/reflection positivity and interactions to share that reconstruction. Separate anisotropic tensors cannot generally be isotropized by the same coordinate transformation unless proportional, so common scale or z=1 alone is insufficient.

## 5. Statistical axis symmetry control (96 disordered cell solves per gradient)

Periodic 4D cell problems with independent lognormal conductance mean 1, sigma_log=.5. Exact discrete minimization for four imposed gradients with 12 paired random samples per L; compare unbiased ensemble and same weights with axis 0 multiplied by 2. All 96 models (48 unbiased +48 biased) and uniform controls obey positive definiteness, symmetry, arithmetic/harmonic bounds; max solver relative residual 9.993e-11. No physical time coordinate at input.

| Side L | mean individual normalized anisotropy | SE | anisotropy of mean tensor | biased axis ratio ± SE |
|---:|---:|---:|---:|---:|
| 4 | .057288 | .005789 | .019618 | 1.89325 ± .02062 |
| 6 | .026591 | .002882 | .006750 | 1.93792 ± .01255 |
| 8 | .012201 | .000948 | .002620 | 1.92482 ± .00448 |
| 12 | .005129 | .000516 | .002091 | 1.92768 ± .00193 |

Unbiased sample anisotropy falls by factor 11.17 over range; biased direction remains. This supports a route through homogeneous/statistically axis-invariant effective principal part. It does NOT prove microscopic reflection positivity under quenched disorder, that individual samples are isotropic, that all particle sectors share the tensor, or that spacetime is a random conductance graph.

## 6. Interaction-driven cone synchronization: real one-loop flow, exact restricted graph result

Replicate Eq. (18) of [Anber and Donoghue, Phys Rev D 83, 105027 (2011)](https://doi.org/10.1103/PhysRevD.83.105027), massless scalar and fermion with unequal speeds and Yukawa coupling g. In their convention beta(c_f)=g²(c_f-c_b)/(6 pi² c_b(c_f+c_b)²), beta(c_b)=g²(c_b²-c_f²)/(8 pi² c_b c_f³), plus their running g beta. For s=ln(mu_UV/mu), derivatives are negative beta. Both speeds approach each other, coupling decreases; equality is an IR attractive line with common value not fixed, not a universal number. All integration tolerance comparisons <2.6e-11.

At 19 energy decades, initial c_f=1,c_b=1.1:

| g_UV | residual | artificial fixed-g residual |
|---:|---:|---:|
| .1 | .0987971 | .0987820 |
| .3 | .0905360 | .0895514 |
| 1 | .0542832 | .0291614 |

Starting mismatch .1, none reaches illustrative 1e-15. Other initial mismatches likewise fail, except trivially equal speeds. This specific weak/one-loop mechanism cannot be claimed sufficient. Near equal speeds at fixed c, beta(g)=5g³/(16pi² c³) and mismatch scales as [g²(mu)/g²(UV)]^(7/15). General toy power-law running needs exponent A>=14/19≈.736842 for .1→1e-15 across 19 decades; toy decreasing exponent with b=.1 needs A>=1.91683. These are sensitivity thresholds, not physical beta coefficients. Actual interacting fixed-point results for certain fermion-boson systems exist, including [Roy, Juricic, Herbut, JHEP 04 (2016) 018](https://doi.org/10.1007/JHEP04(2016)018); their terminal common speed is model dependent, not a derived universal absolute speed.

**Restricted graph theorem.** Specialize Anber-Donoghue Eq. (50) to real diagonal Yukawa couplings g_ia and linearized constant couplings near common speed 1 (no off-diagonal kinetic mixing). Define S_ai=g_ia², J=1/(24pi²)[[diag(S1),-S],[-6S^T,6diag(S^T1)]]. W=diag(6I_F,I_B) makes WJ symmetric, and x^T WJ x=6/(24pi²) sum_ai S_ai(x_a-x_i)² >=0. Thus the spectrum is nonnegative, the kernel consists exactly of values constant on each nonzero-coupling component, and one common velocity mode is the only null mode iff the bipartite graph is connected. The IR flow x'= -Jx preserves weighted mean. For cut A,B of weighted masses W_A,W_B, a piecewise constant mean-zero trial vector yields lambda2 <= (sum_cut 6 S_ai/(24pi²))(1/W_A+1/W_B). Weak interactions between groups prevent rapid convergence. This is an analytical consequence of the restricted published one-loop Jacobian, not an unrestricted new RG theorem.

3+3 fields, all coupling scale .3: complete graph weakest positive lambda .00113986, diagonal graph has 3 null modes, disconnected bridge 2. Link weights w=.01,.1,.3,1 give lambda2=4.88449e-8,4.82121e-6,3.90455e-5,1.68153e-4. Weak link scaling approximately w² and all cut bounds pass. Even complete case spread .1→.0951355 over 19 decades under constant-coupling linear approximation. A connected graph is necessary in this mechanism, insufficient for an observationally small mismatch without strong/extended dynamics. Thresholds, higher loops, gravity and full interactions remain open.

## 7. Graph selection fails: scale generator does not select four dimensions

Six degree-8 spectral laws at same beta, using a uniform multiplier (global spherical constraint; local unit-vector saddle only if its sitewise constraint is satisfied); identical mean Laplacian eigenvalue 8. Direct Fourier symbols/range, Kesten-McKay regular-tree bulk spectral law, connected K9-block chain and disconnected K9. At heat time t=30, effective spectral dimensions 1.00165,2.00573,4.01695,165.48 (tree exponential gap, not manifold dimension),1.04774,near 0, respectively. All positive-gap roots at beta=.05,.1,.14 reproduce with refined grids. At .14:

| Graph | m | saddle f |
|---|---:|---:|
| disconnected K9 | 1.378680 | .964331 |
| connected K9 chain | 1.331861 | .967769 |
| range-4 1D ring | 1.181326 | .978553 |
| range-2 2D torus | .886876 | .994262 |
| nearest 4D torus | .661285 | 1.001316 |
| 8-regular tree bulk | .491656 | 1.004231 |

Same ordering at all three beta. Max mass refinement change 1.24e-7 (tree), max f change 4.21e-9. A naive annealed graph selector minimizing this saddle contribution would prefer the disconnected clique graph, and even with connectedness enforced would prefer the block chain among candidates. This is a negative control of one objective, not a physical graph ensemble or proof of general topology preference. **Sitewise saddle correction:** the connected block chain is regular but not vertex transitive; its uniform gap does not exactly enforce each local constraint. A separately frozen addendum solved the two local multiplier classes. At beta=.14, the uniform sitewise residual .00382169 became 5.55e-17, mu_connector=1.545349, mu_interior=1.834374 and f_local=.967830845 (vs uniform .967769090), min eigenvalue 1.768513. All three beta cases have positive Q and sitewise residual below 4.1e-16; corrected ranking remains below the ring and 4D torus. The correction raises f as expected from concavity. Other vertex-transitive candidates use the uniform phase. The trace spectral control stands for the global constraint; the cospectral pair is vertex transitive and hence unaffected. Graph entropy/action, locality, topology and relational consistency are other inputs. Graph valency, scale and even spectral dimension cannot specify a Lorentzian cone.

**Stronger exact counterexample.** The 4x4 rook graph and Shrikhande Cayley graph both have 16 vertices, degree 6, A²=4I+2 all-ones, adjacency eigenvalues 6(1),2(6),-2(9). But rook graph has 8 four-cliques while Shrikhande has zero. Cartesian product with cycles C_n (n>=5) adds degree 2, yielding connected, degree-8 cospectral nonisomorphic graphs. Their Laplacian spectra are sums of factor spectra; every spectral scalar invariant including heat trace, saddle gap and f is identical, while four-cliques differ by 8n. For n=5,8,16, max numerical spectral diff 2.66e-14, max gap diff 1.34e-15, 40/64/128 vs zero four-cliques. This is exact in principle. A root bracket initially failed because numerical Laplacian null eigenvalue rounded slightly negative; corrected by enforcing exact single zero after verifying nullity and positivity of next eigenvalue; no change to grid or criteria. Full off-diagonal correlations, additional relational labels, connection holonomies and a specified graph action could distinguish such geometries; spectrum alone cannot.

### Local curvature and squares still do not select extended dimension

A more stringent geometry control uses non-lazy Ollivier curvature (minimum transport cost between degree-8 uniform neighbor measures), inspired by established graphity and cycle-based combinatorial geometry work ([Konopka, Markopoulou, Severini 2008](https://arxiv.org/abs/0801.0861), [Trugenberger JHEP 09 (2017) 045](https://doi.org/10.1007/JHEP09(2017)045)). The 8-regular tree has kappa=-1.5; complete bipartite K8,8 and four-axis product of cycles each give kappa=0. But K8,8 has seven square completions for every incident edge pair, whereas a cubical product with side lengths >=6 has 24 pairs with exactly one completion and four opposite pairs with none. Curvature alone is ambiguous; demanding unique squares plus opposite pairs narrows local geometry but effectively uses degree 8 to encode four local axes.

Compare products of four cycles, each side either 1024 (long) or 6 (compact). All four cases have identical radius-two induced balls (41 vertices and 64 edges), kappa=0 and the same square rule. Yet at t=100 exact product heat trace gives:

| Long axes | Compact axes | spectral dimension |
|---:|---:|---:|
| 4 | 0 | 4.0050252 |
| 3 | 1 | 3.0037689 |
| 2 | 2 | 2.0025126 |
| 1 | 3 | 1.0012563 |

Local rules cannot choose the extended dimension at larger scales. Compactification and topology selection need independent dynamical/global constraints. This is not a refutation of full graphity or combinatorial gravity models; only these specific local diagnostics are tested. The graph curvature is not automatically a Lorentzian spacetime Ricci scalar.

## 8. What a compensator and quantum transmutation actually solve

For positive chi, under g->Omega²g, chi->chi/Omega, invariant ĝ=(chi/chi_*)²g, volume (chi/chi_*)^d dV_g. Species mass m_i=y_i chi in natural units gives action -integral m_i ds_g=-y_i chi_* integral ds_ĝ. Ratios y_i/y_j are observable; common changes may be pure representation. If a proposed event density transforms as chi^d it leaves the Poisson intensity unchanged. This is a mathematical redundancy consistent with prior conformal-scale result, not a new scalar force, cone selector or physical clock on its own. Nontrivial dimensionless coupling variation or independently calibrated volume/clock data is needed. A single total volume or one-point calibration does not fix a general local varying conformal factor.

As another known route, the dimensionless one-loop beta law dg/d ln(mu)=-b g³ yields Lambda/mu=exp(-1/(2b g²)), not an absolute dimensional number. For illustrative b=1/(16pi²), g=1 gives log10 ratio=-34.2905; +1% g shifts it by +.67566 decades (factor 4.74), -1% by -.69624 decades (factor .201). At g=.5, +1% shifts by +2.7026 decades. These are sensitivity examples, not QCD coefficients or actual parameters. [Coleman-Weinberg, Phys Rev D 7, 1888 (1973)](https://doi.org/10.1103/PhysRevD.7.1888) gives related established radiative mass-scale generation. Neither scale nor compensator establishes Lorentz invariance independently.

## 9. Conditional observational screen, not an empirical test of the substrate

Massless nearest-neighbor Hamiltonian radial group velocity v/c=1-F(ka)^2/8+O(q^4), F=sum n_i^4 in [1/3,1]. Euclidean transfer band gives coefficient F+1 instead. Equate to quadratic subluminal convention v/c=1-3(E/E_QG,2)²/2. [LHAASO PRL 133, 071501 (2024)](https://doi.org/10.1103/PhysRevLett.133.071501) gives published E_QG,2>6e-8 E_Pl at 95% CL. In a hypothetical photon with identical dispersion and fixed propagation direction in the preferred frame, this implies upper a/l_Pl=sqrt(12/F)/(6e-8) (Hamiltonian), or sqrt(12/(F+1))/(6e-8) (transfer). With l_Pl=1.616255e-35 m:

| Direction | Hamiltonian a upper m | Euclidean transfer a upper m |
|---|---:|---:|
| axis | 9.33e-28 | 6.60e-28 |
| face | 1.32e-27 | 7.62e-28 |
| body | 1.62e-27 | 8.08e-28 |

Not a global anisotropic bound, not a limit on all spacetime discreteness, not an inference that such a lattice exists. Actual photon/gauge coupling, preferred-frame orientation, cosmological propagation and emission assumptions are required; improved spatial stencil does not match quadratic Hamiltonian coefficient. Exact small-q expansion check included. [GW170817/GRB 170817A, ApJL 848 L13 (2017)](https://arxiv.org/abs/1710.05834) compared gravity and EM speed at fractional -3e-15 to +7e-16 under source assumptions; motivates stringent targets, not a limit on our toy Yukawa sectors.

## 10. Decision and next study

| Route | status | missing |
|---|---|---|
| Cone + normalized volume | exact conditional theorem | cone and measure origin |
| Critical O(N) scale + isotropic Euclidean reconstruction | best constructive candidate, established model class | relational graph origin, reflection-positive interacting matter continuum, dynamical geometry |
| Ising criticality / oscillator lattice | exact/controlled emergence in bounded models | real substrate, common matter clocks, micro boosts |
| Statistical isotropy | numerical cell result, common quadratic tensor under symmetry | continuum and all-sector OS/gauge/evolution proof |
| Interaction-network synchronization | exact restricted linear graph theorem + one-loop replication | adequate rates, bottleneck/gravity and thresholds |
| Graph selector based on the gap/determinant | fails six-family control; exact cospectral ambiguity | independent dynamics sensitive to richer relational structure |
| Dimensional transmutation / compensator | known scale mechanism / representation control | independent couplings, not a cone selector |

Recommended next bounded study: **derive a relational substrate action that selects extended dimension and common axis/causal structure without fixing a lattice or target geometry**, hold out graph families including cospectral pairs, test scale generation and local direction tensor independently. A promising constraint family might involve full off-diagonal two-point functions, higher-order cycles, local commutation/holonomy or multi-field coupling; selecting d=4 by imposing it or fitting an action only to this table is circular. Require at least one held-out quantitative prediction, no preferred physical time at input, reflection/spectral positivity or another rigorous unitary reconstruction criterion, all-sector low-energy principal tensor, and an experimentally distinct residual. A weaker alternative is to derive actual interacting multi-velocity fixed point with gap thresholds from a specified action and compare to published sector-specific bounds. Do not equate any wave carrier phase with biological ageing, or claim a violation of current SR/GR without data.

## Reproduction and immutable protocol commits

All scripts in this directory, execute with OPENBLAS_NUM_THREADS=1 python SCRIPT.py > corresponding-results.json. Repeated twice in this environment, byte-identical:
| Script | Frozen protocol | results SHA256 |
|---|---|---|
| fundamental_scale.py | [P1–P6](fundamental-scale-protocol.md), 11b549d3a20c97abb4832c40527944c7b6eb88f3 | 4dda35c5416514f6be8a78ae7fb2ae5d77d1a7d3753ff99c9dbbad1999ab8dbb |
| critical_scale.py | [C1–C4](critical-scale-protocol.md), 6823c3ac95f55c45c30f3b9322533161fcbe49ec | 0aceef14116b8615753c72433f359ea6d6bfb12f0da1117ac17f42bacfca7aa3 |
| velocity_network.py | [V1–V3](velocity-network-protocol.md), 74f8e7ddc306d7a4332b929dc4f83c7d83f0b9a4 | 6f6ff5a5b8d0cec3d5d4d2675f735964e50ebc1692443f264a12ac429d97c299 |
| euclidean_scale.py | [E1–E3](euclidean-scale-protocol.md), 627847e57b3c90f5de72c82b9facc6a60f4420c0 | 32d6ccaec912f69c599e04774e5fab82a65fbb94b8ef3d6915cd6bff050e889d |
| graph_selection.py | [G1–G2](graph-selection-protocol.md), 904445c112150b298fc4a6a5b781ef955392e2fe | 7f3f6e3d8f55d93a1a9dfeb71566383e1084c9a81d531505c48e0a8a0c302589 |
| cospectral.py | [K1–K2](cospectral-protocol.md), abf280c7f64640793a2be60858389259813459c8 | 85f624982161a8ad2a49f036da61dcf6a807a3b0835df6db99879341557b908b |
| homogenization.py | [H1–H2](homogenization-protocol.md), 280e303bc76756a5049b28f6f4c5f767209003ce | ff50cba27cfcb67c97500231831eb27c100ff26819442299a5c1067fe629c966 |
| local_geometry.py | [Q1–Q3](local-geometry-protocol.md), 95b9aa4c20ae8c5b9e62b971e10907e3af0dfe1e | 22f702198eaf0317c770951ddd2752b9be4ace9156153ab94a1f729c0993b8ed |
| local_saddle.py | [L1](local-saddle-protocol.md), a034008e53728e79ec90d7f27c6730cb463c139c | c689aae1216635b1f5840cc47992567d29d117cbe4a500ae515b066ccdcf5da9 |
| dispersion_screen.py | [D1–D2](dispersion-screen-protocol.md), 191c2b8e6a67c49fbbb0b75bec2b27f3e60bf63b | 4d39ff053cc7abf530cb398fabc89d360adf6df9503fc682f4f7d9cbd9f4a838 |

Local regression tests: tests/test_fundamental_scale.py. Numerical values are synthetic or mathematical controls unless explicitly labeled published bounds. No new empirical observations, no theory release, no claims changed. Five-repository scope unchanged; source STO, general objectivity and HRCM knowledge issue directly relevant. Other allowed receiving repos need no new result duplicated merely because of thematic similarity.
