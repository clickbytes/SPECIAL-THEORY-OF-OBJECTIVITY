# R01 / R05B · When two kinds of clock comparisons fix the energy

31 December 2026 · [Review plan](PHASE-REVIEW-PLAN.md) · [Model under review](PHASE.md) · [Vector and finite-error bounds](STABILITY.md)

**Decision.** The proposed counterexample survives every signed internal comparison at a common velocity. Two unequal rest energies already suffice to remove the ambiguity if their finite energy difference is independently known at each common momentum in an interval reaching zero. This identifies the individual dispersions on that interval. Energy addition gives a different test, whose success depends on which systems the experimental comparisons connect. These are conditional inverse results. No measurement or field theory is supplied.

## 1. Exact local result in one dimension

In one fixed lab let $P=pc$, $\beta=v/c$, $s(\beta)=\sqrt{1-\beta^2}$ and $S_u(P)=\sqrt{u^2+P^2}$. The labels $0<m<M$ are **independently specified rest energies** and $\Delta=M-m$. For $u=m,M$, take differentiable strictly convex branches on the whole real momentum axis, with derivative image exactly $(-1,1)$, and define

$$
F_u(\beta)=\min_P [E_u(P)-\beta P],\qquad F_u(0)=u.
$$

The minimizer $P_u(\beta)$ is unique and varies continuously with velocity. A positive pointwise lower bound on curvature is unnecessary. Allow the rest momentum to be unknown for now. Assume

1. $F_M(\beta)-F_m(\beta)=\Delta s(\beta)$ for every subluminal velocity.
2. $E_M(P)-E_m(P)=S_M(P)-S_m(P)$ on an interval I containing zero.

Then $E_u(P)=S_u(P)$ for both branches on I. The interval may be one-sided. Equality on the whole line requires a corresponding extension of the data or additional structure.

**First step.** For any P take $\beta=E'_M(P)$. Differentiation of the first identity gives $P=P_m(\beta)+\Delta\beta/s$. Consequently

$$
E_M(P)=\min_Q\{E_m(Q)+S_\Delta(P-Q)\}. \tag{1}
$$

Indeed each proposed split is at least $F_m(\beta)+\Delta s+\beta P=E_M(P)$ by the definitions of the two lag minima. Equality holds for $Q=P_m(\beta)$ since $S'_\Delta(P-Q)=\beta$. This is an auxiliary convex minimization. It assumes no freely propagating particle with rest energy Δ. For a restricted velocity scan the same argument works wherever the lag identity holds in an open neighbourhood of $E'_M(P)$. At limits use continuity. [The finite-error argument](STABILITY.md) instead compares function values at two maximizing velocities.

**The momentum origin is fixed by the exact data.** At P = 0 the second identity makes $Q=0$ optimal in (1). Its derivative condition gives $E'_m(0)=0$ and the equality condition gives $E'_M(0)=0$. Thus $E_m(0)=m$, $E_M(0)=M$. This also removes a possible common momentum translation. It would be unjustified to infer exact zero offsets from noisy equality.

**Second step.** Write $h=E_m-S_m$, which equals $E_M-S_M$ on I. Define

$$
c(P,Q)=S_m(Q)+S_\Delta(P-Q)-S_M(P).
$$

The triangle inequality for the vectors $(m,Q)$ and $(\Delta,P-Q)$ gives $c\ge0$, with equality at $Q=(m/M)P$. Equation (1) now says $h(P)=\min_Q[h(Q)+c(P,Q)]$ on I.

- Testing the split $Q=(m/M)P$ gives $h(P)\le h((m/M)P)$. Iterating toward zero gives $h(P)\le0$.
- At the true minimizing split $T(P)=P_m(E'_M(P))$, we have $h(P)\ge h(T(P))$. When P is nonzero both $T(P)$ and $P-T(P)$ have its sign. Hence $T(P)$ lies strictly between P and zero. The iterates remain in I, converge monotonically and can only converge to zero by continuity of T. Thus $h(P)\ge0$.

This proves the assertion. If the measured edge belongs to a larger connected transition graph, a fixed branch fixes the shared lag offset at velocities realized by that branch inside I. Other levels become determined over the corresponding velocity support. Their momentum intervals can differ.

## 2. Boundaries of the inference

- **Only the rest gap known.** Adding the same constant to both energy functions preserves both kinds of transition. Absolute energy normalization or an independently justified inertial calibration is needed to interpret the fitted m and M as the absolute rest energies. For a fixed gap Δ, the predicted finite-P curve also depends on the lower rest energy.
- **Equal rest energies.** Any identical pair passes the two zero-difference tests. The contraction by $m/M$ has disappeared.
- **Missing the origin.** On a compact momentum interval away from zero choose a smooth common lag offset equal to a small nonzero constant on a neighbourhood of both standard velocity ranges, vanishing near rest and near the speed limits. Strict concavity survives sufficiently small amplitude. On that interval the maximizing velocities are unchanged but both energies shift by the same constant. This defeats the proposed identification there.
- **Finite support.** Even an analytic example can pass a finite grid. Let W be the distinct positive values $P^2/(u^2+P^2)$ for both masses and all sampled momenta. Add the same term $\lambda B(\beta)$ to both conventional lags, with
$$
B(\beta)=\beta^4(1-\beta^2)^2\prod_{w\in W}(\beta^2-w)^2.
$$
  The value and first derivative vanish at every sampled conventional velocity, so both energies agree at every sampled P. The quartic zero preserves rest inertia. The second derivative is bounded, so choose $|\lambda|\sup|B''|<m$. The lags remain strictly concave, with the original divergent endpoint slopes, and the dispersion changes elsewhere. The seven momenta in [phase.json](phase.json) admit this construction at degree 32. For a bounded interval of covered momenta, a smooth bump outside the observed velocity ranges similarly leaves all covered energies untouched. Analytic continuation from an open interval would be a separate regularity assumption.
- **Other branches.** A periodic lattice band need not be globally convex or have one stationary momentum per speed. Phase wrapping can obscure signed lags. A nonconvex branch may have several stationary values, and taking a global minimum can discard parts of it. A massless cusp also fails the smooth positive-rest-energy assumptions. In these cases use a justified branch and support analysis before applying (1).

## 3. What adding energies does and does not settle

For two noninteracting systems with additive energies and momenta, the threshold at total P is the minimum over momentum splits. In this strictly convex setting both velocities agree at the minimum. Taking the lag minimum over P as well separates the two variables and gives $F_{AB}=F_A+F_B$ and $m_{AB}=m_A+m_B$. If all signed internal edges have the stipulated law, write the lag on component r as $m_i s+A_r(\beta)$.

Each validated threshold composition therefore gives the homogeneous row

$$
A_{r(AB)}-A_{r(A)}-A_{r(B)}=0. \tag{2}
$$

For a finite set of components assemble the rows into a matrix D, retaining multiplicities. **With only these equations and the stated transition laws, the shared offsets vanish exactly when D has full column rank.** Full rank fixes them pointwise. Conversely take any nonzero vector q in its kernel and choose

$$
A_r(\beta)=\lambda q_r\,\beta^4(1-\beta^2)^2.
$$

For finitely many positive rest energies a sufficiently small nonzero λ makes every lag strictly concave, preserves rest inertia and leaves the endpoint slopes unbounded. Both signs of q are allowed. The endpoint lag is zero and the maximizing velocity for finite momentum is interior, so $E_i(P)>|P|$. Equation (2) holds for all velocities. Dual inversion gives the required threshold composition, and some branch differs from its conventional shell. This proves necessity within this class, including conventional zero-speed inertia.

| Tested constraint | Consequence |
| --- | --- |
| A, B and their comoving threshold in the same connected component | The shared function equals twice itself and vanishes. |
| Separate A, B and AB components with only their composition imposed | Two free component functions remain. A conserved additive count can weight a common function. |
| One constituent and the threshold joined by an additional calibrated edge | The other constituent's offset vanishes. The common remaining offset need not. |
| No independent relation between the observed bound state and the free threshold | Free energy addition alone supplies no equation for the bound state. |

For a bound state C with rest binding $B=m_A+m_B-m_C$, the additional measured law $F_{AB}-F_C=B s$ would justify the analogous row. Rest binding alone does not. Recoil, binding dynamics, spectator systems and the definition of the continuum threshold all matter. Equation (2) is a test of imposed relations, not a derivation of the couplings of an interacting theory.

**An explicit extensive composition.** In [the example](PHASE.md) take rest energies 3 and 4, both with ε = 1/4. At β = 3/5 their momenta are 87/40 and 117/40. The threshold at P = 5.1 has energy 8.68 with the additive offset coefficient 1/2. Using the original 1/4 for the pair predicts approximately 8.67021424. The extra universal-coefficient assumption fails for this example. Allowing an additive coefficient preserves it.

## 4. Fixed momentum pitfalls

**A derivative does not give a finite gap by simple multiplication.** For the example in PHASE, holding ε fixed along a continuous interpolation in rest energy u gives $\partial E_u(P)/\partial u=s(\beta_u(P))$. This follows by stationarity. At positive speed the example's momentum is smaller than $u\beta/s$ by $2\varepsilon\beta(1/s-1)$. Thus at fixed nonzero P its speed magnitude is larger and the derivative is smaller than $u/S_u(P)$. Integration from m to M proves the strict gap inequality at every nonzero P. The interpolation is a property of that model. Two arbitrary measured levels alone supply no mass derivative.

**Common P generally gives different group velocities**, so a finite energy difference at fixed P is not an internal beat accumulated on one worldline. Momentum transfer, recoil and packet overlap enter an implementation. Inferring P from a measured speed via the very shell under test is circular. In external fields a canonical momentum label can differ from kinetic momentum. Fix the phase convention and calibrate the actual translation generator.

**Fixed total P is different from fixed lab momentum splitting.** Consider two standard particles of rest energy m at $P/2\pm q$. Their rest energy at total momentum zero is $2S_m(q)$. If one holds this same lab q at nonzero P, set $L=m^2+P^2/4+q^2$. Direct squaring gives

$$
[S_m(P/2+q)+S_m(P/2-q)]^2-P^2-4(m^2+q^2)
=2[\sqrt{L^2-P^2 q^2}-L].
$$

For nonzero P and q this is negative even under special relativity. A fixed internal state in its own rest frame generally requires a changing lab splitting. This control prevents a false anomaly from the choice of kinematic variables.

## 5. Checks and provenance

[Review code](phase_review.py) · [Output](phase_review.out) · [Stability audit](stability_review.py) · [Output](stability_review.out). Run from this directory using Python 3.12 and SymPy 1.14.

~~~sh
python -B phase_review.py
python -B stability_review.py
~~~

The review used direct maximization of the lag plus momentum term with 85 decimal digits, without the derivative formula in phase.py. All seven shared-P rows and three rational rows agree. The conventional control, optimum split and extensive composition pass. A first harness incorrectly treated the text "0" as a nonzero ε. Converting that input before the comparison fixed the failed zero-offset control.

The additional post-plan review of [STABILITY](STABILITY.md) reproduced the twelve integer minima by explicit iteration. An initial comparison to decimal renderings at relative tolerance $10^{-16}$ failed at the upper bound for Δ = 0.001 by a relative difference of about $1.31\times10^{-16}$. All integer indices and correctly rounded binary64 values agree. Eliminating the x velocity analytically leaves a scalar maximization with effective mass $\sqrt{u^2+P_x^2}$, reproducing all twelve anisotropic pairs. The curvature-free lower bound uses the convex combination of the two cost bounds, which requires the weight to stay in [0,1]. It does. The exact zero-momentum argument above should not be substituted for an independently calibrated minimum in the finite-error estimates.

### Related work checked

- [Time Matters D1-074](https://github.com/clickbytes/time-matters/blob/4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1/proofs/D1-074.md) studies a differentiable family with a common infinitesimal rate and straight characteristics. The present question uses a finite edge and two separate constraints.
- [Borwein, Burachik and Yao, Corollary 4.5](https://www.carmamaths.org/resources/jon/gap.pdf#page=27) treats the classical convex duality behind (1). [Baccetti, Tate and Visser](https://arxiv.org/abs/1111.6340) discuss common outgoing velocity at a kinematic threshold in much greater generality.
- [Smith and Ahmadi, Eq. 31 and following text](https://arxiv.org/pdf/1904.12390#page=8) use a composite mass including internal clock energy. [Roura, differential recoil](https://doi.org/10.1103/PhysRevX.10.021014) discusses how a momentum kick separates states of different mass.

This was a targeted check of those sections and related abstracts. No priority claim or experimental bound follows.
