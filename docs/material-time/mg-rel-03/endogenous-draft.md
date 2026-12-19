# Endogenous D/T composition — draft next discriminator

**Status: OPEN, proposed experiment. No new geometry measurements are reported here.** Complete all outstanding MG-REL-03 A4 measurements and review the larger-window G1 gate before freezing or executing a successor protocol. This draft proposes a local rule without a supplied global D fraction. Its predictions and controls can be frozen before any successor runs.

## Motive and model ancestry

MG3-LINEAGE inherits the selected edge tag with probability q and otherwise samples Bernoulli(p). Its exact conditional composition drift restores p, so p remains an externally supplied equilibrium mean. The observed matched-composition benefits are encouraging for ordering, but do not identify a rule that generates its own composition. In particular q=.75 improved F64 at nominal p=.75 on the independent generation-7 histories (mean +.119527 after 10% perturbation), with benefit across cutoffs through 5% of the graph; the half-graph interval includes zero. A4 is the distinct full-spectrum/complete-projector stage. [Prior results](READOUT.md), [fixed-p drift](DERIVATION.md), [frozen protocol](PROTOCOL.md), [large-window stage](ADDENDUM-03.md).

The new candidate `MG4-NEIGHBOR` adds a topology-dependent, one-neighborhood tag-copy mechanism to MG3-LINEAGE (D3), hence D4. Its balanced-copy control is also a diagnostic variant at D4. The D/T grammar, asynchronous uniform edge selection, degree cap, all prior genealogy and D6 limit are retained. The previous MG2 Gibbs mechanism is a distinct source of matter-dependent preference, yielding no demonstrated geometry-improvement gate. [MG2 local probabilities](../mg-next/MG2-02/READOUT.md). [Model genealogy](../mg-next/MG2-00/model-genealogy.json).

## Proposed local rule

Each active edge e retains the binary D/T tag a_e from the gadget that created it. At a growth event:

1. Select an active edge e uniformly as in the source grammar. Its tag A = a_e is the local memory state.
2. With probability q, use B=A as the next replacement type.
3. Otherwise, with conditional probability ε, use B=1−A (symmetric mutation). With the remaining probability 1−ε choose f uniformly among active edges adjacent to e, excluding e itself. Adjacency means sharing an endpoint. Set B=a_f. If no such edge exists, retain A in the neighbor-copy branch.
4. Replace e by the existing D gadget if B=1, or T if B=0. Tag each of the six created edges by B. Keep all other tags unchanged.

No Bernoulli(p) refill, prescribed D/T composition, fitted trap score, distances, spectrum, global objective, or geometric accept/reject operation enters the rule. Changing the birth gadget still changes the graph topology, so this is not a label-swap automorphism of the whole graph. Conditional on the fixed current graph, the tag update is symmetric under global tag complementation. Topology-to-tag feedback arises through adjacency and its normalization.

Freeze four parameter pairs before measuring: primary (q,ε)=(.75,.10) (source lineage inheritance strength and untuned symmetric innovation), sensitivity (.75,.25), (.50,.25), (.25,.50) with increasing root forgetting. These are local copying and innovation probabilities; there is no D/T abundance parameter. Report the full grid of cheap results, including the fast-forgetting controls even when unfavorable. The root tag must be separately fixed D and T in paired histories, with neither root favored in the reporting. Use uniform sampling by index of a deterministic sorted local list of adjacent edges, independent RNG streams for edge choice, branch choice, neighbor choice, and diagnostic perturbations. Freeze stream namespaces and exact history IDs, retaining paired common random numbers when justified.

## Exact diagnostic control: balance the local copy kernel

The candidate draws the neighbor f with probability 1/k_e, where k_e counts edges adjacent to e. In the **balanced** alternative, draw the same proposal and accept with probability min(1,k_e/k_f), otherwise keep A. The local transition probabilities for e≠f are 1/max(k_e,k_f), so the kernel is symmetric and row/column stochastic, including rejection self-loops. On the root single-edge graph the kernel is identity. Computing k_f uses only incident-edge degrees. This control preserves local copy proposals while removing their degree-normalization bias; report its extra rejections because effective memory differs from the original kernel. A further label-only symmetric control uses identity for the copy branch with the same q and ε. It isolates inheritance and spontaneous flips without topology feedback.

No-innovation controls ε=0 from each pure root and q=1 are analytically absorbing pure-tag growth; they do not justify spontaneous mixed stability. A symmetric ε>0 and q<1 lets either type appear from a pure root in finite time, but does not guarantee concentration around an interior fraction or rapid erasure of initial-memory effects.

## Exact finite drift identity

Write t for number of substitutions, M=1+5t for active edges, x=M⁻¹ Σ_e a_e for active D share. Let K be the current line-graph transition kernel for the copy branch. For the unbalanced candidate K_ef=1/k_e if f is adjacent, and identity for isolated edges. Let

δ(G,a) = (1/M) Σ_e [(Ka)_e−a_e].

Given graph/tags, E[A]=x and E[B−A]=(1−q)[(1−ε)δ+ε(1−2x)]. Each replacement removes A and creates six tags B, hence the exact conditional drift is

\[
\mathbb E[x_{t+1}-x_t\mid G_t,a_t]
=\frac{6(1-q)}{M_t+5}\big[(1-\epsilon)\delta(G_t,a_t)+\epsilon(1-2x_t)\big].
\]

For the unbalanced kernel, regroup adjacent unordered edge pairs:

\[
\delta(G,a)=\frac1M\sum_{\{e,f\}:e\sim f}
(a_f-a_e)\left(\frac1{k_e}-\frac1{k_f}\right).
\]

Thus only unequal local incidence counts on D/T interfaces contribute to the mean shift. For example, a D-tagged neighbor of higher line-graph degree than its T-tagged source contributes a positive term. Even without explicit fitness, unequal line-graph degrees allow graph-dependent drift if correlated with the tags. For tags with uniform conditional marginal mean given the graph, the expectation of δ vanishes by linearity. Therefore δ requires correlation, and the graph-generating replacements can create that correlation. The sign is measurable. With bounded vertex degree 3, k_e≤4. At any frozen snapshot, independently compute both expressions for δ and check agreement, conditional probabilities and actual event increments. The two gadget graphs have different internal edge-degree arrangements despite equal added vertex/edge counts and identical interior degree histogram. The sign of any evolving graph/tag covariance remains a numerical question.

For the balanced and identity controls δ=0 exactly. Their conditional drift tends toward x=.5; the mean remains .5 for fair-root ensembles, but each root class has a finite initial-condition offset. For fixed root a₀ the exact control mean is

\[
\mathbb E[x_t]-\tfrac12=(a_0-\tfrac12)
\prod_{j=0}^{t-1}\left(1-\frac{12(1-q)\epsilon}{6+5j}\right).
\]

For the balanced null, the difference between the D-root and T-root ensemble means is exactly that product. Writing α=12(1−q)ε/5 and using log(1−z)≤−z and the integral lower bound on the decreasing harmonic sum gives the root-memory upper bound

\[
0 \le \mathbb E[x_t\mid a_0=1]-\mathbb E[x_t\mid a_0=0]
\le \left(\frac{6}{6+5t}\right)^\alpha.
\]

The product decays algebraically with exponent α. For the four frozen pairs in order the exponents are .06, .15, .30, .90. At slow innovation root forgetting can be slow even at generation 7, and symmetry of the ensemble mean does not guarantee concentrated history composition. Measure the root-class gap and compare it with the exact finite-event null product. Persistent distinct root-conditioned fractions or geometries provide evidence of lineage retention at the measured size; they cannot establish a common spontaneously selected state. For the candidate, a hypothetical zero-drift interior fraction x* must satisfy δ*=ε(2x*−1)/(1−ε), contingent on the joint graph/tag state. At x*=.75 this requires δ*=.05555… in the proposed primary. This is a feasibility discriminator, not a predicted fixed point. At pure tags δ=0: ε>0 and q<1 give inward mean drift. There are no interior fixed fractions derived from this identity, since δ is not generally a function of x alone. No physical time interpretation attaches to event t.

## Predeclared test design (before successor calculation)

Use six independent paired histories for each initial root tag, new disjoint seed family, preserving both root classes and all failures. Start from the same single edge, retain nested sizes g3–g7 (174, 1038, 6222, 37326, 223950 vertices), same growth operations, same 2% then 10% degree-preserving switches and source diagnostics. No graph-shape-dependent parameter fitting. Candidate, balanced and identity controls share chronological edge-index and branch RNG; use separate acceptance stream so branch changes do not desynchronize edge selection. Each candidate history additionally supplies its exact D/T replacement sequence for independent blockwise shuffling between identical size checkpoints. Reconstruct the shuffle with the same edge-index stream and assert exact equal realized block composition; the shuffle tests ordering at fixed composition rather than endogenous type selection. Preserve pure D, pure T and degree-matched random reference controls.

First complete cheap rows for all four pairs, both root classes and all histories. At each size report active D share x, cumulative D substitution fraction, each local branch count, δ and innovation versus interface terms, root difference and history-level uncertainty. Measure F16/F64, bridge unions through both fixed and proportional A2 cutoffs and half-graph uncertainty, distance scaling train g4–g6 and hold g7, four-radius volume/exit windows at g6 and g7, actual disturbance, hashes and all failed/undefined measurements. Apply the existing A1 cheap gate unchanged at g6/g7 (reached perturbations, positive alpha and favorable held-out power against log prediction before/after, available positive dH and available dw, and the inherited 20% changes). Only a parameter pair with ≥4/6 cheap-qualified histories in each root class is eligible for a separately budgeted full G1 stage. Keep root classes separate; use paired whole-history bootstrap within each class (10,000 resamples) for candidate-balanced and candidate-shuffled differences, and paired root-label sensitivity. The balanced kernel isolates the contribution of the line-graph degree normalization to D/T selection; the shuffled sequence disrupts local ordering while fixing the actual counts at every checkpoint, testing geometry beyond composition. Neither comparison by itself establishes useful geometrical change. Record any composition drift, endpoint collapse, or positive tag covariance even when the geometric screen fails. Estimate the integrated drift contribution from each mechanism over events and verify expectation against actual increments; no correlation coefficient or proxy may replace the geometry screen.

Predeclare two distinct outcomes:

* **Endogenous geometry candidate**: at least four of six complete G1 histories in each root class at g6/g7 using the existing A4 plateau/projector/perturbation/distinction criteria. All failed and unavailable rows remain denominators; preserve low-mode localization and T/random controls. If the geometry passes only from one root class, the result is initialization-dependent. Report endpoint-dominated histories separately (proposed near-pure cutoff 5% minority share by cumulative substitution count at g7, fixed before running), and require at least four passing histories per class with both types above this cutoff to claim an interior mixed outcome. The cutoff is a declared diagnostic boundary, not a dynamical parameter.
* **Common composition candidate**: report a stronger, separate finite-window equivalence test. Propose a root-class tolerance of ±.10 for the paired mean active D fraction difference and cumulative substitution fraction difference at g7, requiring the whole 95% bootstrap intervals inside the tolerance for both observables. Also record whether the g6–g7 differences contract. Passing both root classes' geometry gate can coexist with differing compositions; such a result would establish finite-window geometry robustness across root classes without identifying a common spontaneously selected D/T fraction. Failure to resolve equivalence at six histories preserves the uncertainty. The tolerance fixes an inference boundary before execution and has no role in the local dynamics.
* **Ordering advantage beyond composition**: same candidate group against its matched shuffles, measure paired F64(shuffle)−F64(candidate), baseline and post-10%. Report the already specified benefit threshold +.10 and whole-history interval as separate criteria alongside full G1. The advantage claim requires the full geometry gate in both root classes and robust matched F64 benefit; do not infer order effects from candidate vs balanced differences alone, because their realized counts can differ. The exact drift/δ discriminator asks whether topology feedback changes tag composition beyond the symmetric control, not whether that difference alone creates useful geometry.

Freeze the final cheap/full budgets before execution; if spectral costs gate full rows, keep them pending/unverified without changing numerical orders, probes or tolerance. A positive cheap result is evidence only for finite-range geometry diagnostics. If the candidate passes but balanced does too, report that topology-normalization bias was not necessary in this design. If both remain near their respective root compositions, report root-conditioned growth rather than common spontaneous selection. If candidate F64 improves but spectrum/projectors or larger cuts fail, report the matched observable benefit without overall geometric stabilization.

## Alternative local mechanism, if the neutral test fails

A local cycle-motif selection could choose gadget type using a Boltzmann weight from a newly proposed local Hamiltonian depending on the edge-neighborhood cycle structure and inherited tag. This introduces an explicit geometric preference and needs its own energy, reversibility/selection interpretation and D4/D5 genealogy. It is less discriminating here because one could directly reward D-like motifs, thereby obtaining composition selectivity by construction. A further matter-coupled competition would introduce an additional state and must retain MG2 ancestry and scope. No such variants are authorized by this draft.

The neutral topology-normalized copy test with symmetric innovation is the proposed first discriminator. It can expose endogenous composition selection from local graph/tag correlations, or demonstrate that lineage memory alone needs another selection mechanism. Neither outcome makes physical time, criticality or Lorentz-specific claims.
