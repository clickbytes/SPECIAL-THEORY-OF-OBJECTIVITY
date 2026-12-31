# Material time — universality of material time

Proposed work · 2026-12-17 · SPECIAL-THEORY-OF-OBJECTIVITY

## Question and baseline

Do processes with different internal mechanisms accumulate the same fraction of their rest-frame evolution along a shared trajectory? Begin with the [existing plan](plan.md) and [moving calorimeter](moving-calorimeter.md). This proposal adds no completed leaf, empirical anomaly or change of theory.

For an ideal local clock in flat spacetime, dτ/dt = sqrt(1 − v²/c²) in the named inertial lab. The speed is relative to that lab. No electron needs a sensor for absolute speed. Integrate along the measured path for varying speed. Model gravity, signal propagation, acceleration-induced disturbances and finite apparatus effects separately. Collision energy does not supply the subsequent speed of every produced particle.

## Two complementary tests

Use positive laboratory rates after instrument and transfer corrections. Convert mean exponential lifetimes to reciprocal rates. Keep partial rates distinct from total decay rates. Compare identical internal preparations across runs.

1. For A and B at settings 1 and 2, form K = (A₂/B₂)/(A₁/B₁). Under a shared time factor and stable local physics K = 1. In log order (A₁,B₁,A₂,B₂), use w = (−1,+1,+1,−1). Then log K = w·log R and its variance is wᵀΣw for the log-rate covariance Σ. Preserve shared systematics. Use a count likelihood where log-rate errors are poorly approximated.
2. Independently estimate the trajectory and rest rate. For constant speed compare γR_lab/R_rest with one. Document all Lorentz assumptions in the reconstruction. A shared speed-dependent factor cancels from K, so K alone cannot select the Lorentz law.

**Synthetic check.** Rates (10,20,8,16) give K = 1. Replacing 8 by 8.08 gives 1.01. Multiplying both second-setting rates by 0.9 leaves K unchanged. A missing cell makes this estimator unavailable.

## Work sequence and exit conditions

| Stage | Output required before advancing the claim |
| --- | --- |
| R00 | Inventory E6–E6d, E10, O6 and D1/D5 assumptions. Separate stationary isolation, boundary stresses and self-gravity. |
| R01 | One row per source, run, channel and setting. Capture locator, species, state, charge, observable, units, frame, path, boost method, exposure, raw/corrected flag, uncertainty, covariance group and exclusions. |
| R02 | Reconstruct pion and muon lifetime tests separately. Track independence of rest estimates. |
| R03 | Audit hydrogen-like Pm/Pr. D1-085 has one nominal boost. Leave K missing pending a second pair. |
| R04 | Derive the composite response or label it conditional. Distinguish total mass, binding, transition energy and stress. |
| R05–R06 | Recover blinded synthetic common and differential injections. Measure false positives, interval coverage and power with drift and correlated noise. |
| R07 | Screen electronic versus vibrational transitions, Sr/Sr₂ and HD⁺. Document trapping and velocity matching before treating any pair as eligible. |
| R08 | Hold mechanism fixed while varying isotope, then vary mechanism within one carrier. Test sensitivity to composition separately from size. |
| R09 | Review anomalies with correction history and independent replications. Preserve negative results. |
| R10 | Freeze sample, exclusions, equivalence margin, multiplicity rule and power target before unblinding. Require an independent reproduction. |
| R11 | Test thermal or chemical kinetics under controlled temperature, dose, pressure and transport. Biological age requires a validated endpoint and a separate environmental model. |
| R12 | Publish estimates, uncertainty, exclusions and missing cells. Distinguish equivalence within the frozen margin, insufficient precision and a replicated discrepancy. |

Run R04–R09 in parallel with data acquisition where independent. A failed data gate blocks empirical inference. It need not block synthetic controls. Do not infer universal agreement from a non-significant difference.

## Ownership — restricted scope (owner decision, 2026-12-18)

- [SPECIAL-THEORY-OF-OBJECTIVITY](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY) owns the source evidence, protocols, null hypotheses and adjudication.
- [objectivity](https://github.com/clickbytes/objectivity/blob/main/docs/material-time.md) owns finite intervals and proper time.
- [time-matters](https://github.com/clickbytes/time-matters/blob/main/docs/material-time.md) owns the two-speed ion and multi-clock audit.
- [time-matters-paradox-studies](https://github.com/clickbytes/time-matters-paradox-studies/blob/main/docs/material-time.md) owns the anomaly review.
- [mass-confusion](https://github.com/clickbytes/mass-confusion/blob/main/docs/material-time.md) owns composition and binding controls.

These five repositories are the exhaustive write allowlist. Other projects may be cited as read-only sources but must not receive Material Time updates without explicit owner approval. Prior broad distribution was withdrawn; see [scope correction and register](material-time-maintenance.md) and [next work plan](material-time-next.md).

## Starting points

- [D1-085 and original ion tables](https://github.com/clickbytes/time-matters/blob/main/directions/d1-duration/stored-ion-rates/README.md) and [D1-092](https://github.com/clickbytes/time-matters/blob/main/directions/d1-duration/stored-ion-rates/pion-muon.md).
- [Sr₂ clock characterization](https://arxiv.org/abs/2209.10864) motivates a molecular channel. Its uncertainty alone cannot establish a two-speed bound.
- [Frequency ratios and boost tests](https://arxiv.org/abs/1306.1571) and [Lorentz violation tables](https://arxiv.org/abs/0801.0287) provide comparison targets. Translate conventions and coefficients before comparing limits.

## 2026-12-17 exploratory research checkpoint

The following artifacts are research results with frozen toy protocols, not promoted evidence or accepted claims.

- [Primary-source and data-availability screen](material-time/evidence-screen.md) — nuclear, molecular, electronic, macroscopic apparatus and anomaly candidates.
- [Differential rate protocol](material-time/pilot-protocol.md), [results](material-time/pilot-results.md), [script](material-time/pilot.py), [JSON](material-time/results.json) — 40/40 synthetic checks, drift identifiability and covariance.
- [Branching protocol](material-time/branching-protocol.md), [results](material-time/branching-results.md), [script](material-time/branching.py), [JSON](material-time/branching-results.json) — same-parent contrast and selection counterexample.
- [Collider protocol and procurement gate](material-time/collider-protocol.md), [results](material-time/collider-results.md), [script](material-time/collider.py), [JSON](material-time/collider-results.json) — LHCb open-data route and truncated flight length demonstration.
- [Mechanism, scale and clock design](material-time/scale-and-clock-design.md) — quantum preparation, finite extent, same-ion interleaving, SEED sensitivity and thermal feasibility.

Priority next steps: acquire matched boost/channel data; establish event-level collider selection and control samples; independently reproduce simulations; contact nuclear/optical clock laboratories about matched-trajectory ratios. The data gate remains closed for a new empirical universality bound. No claim has been promoted.

### Follow-up: kaon literature tension and NA62 thesis

[Source screen and scale analysis](material-time/kaon-anomaly-screen.md), [deterministic code](material-time/kaon_acceptance.py), [JSON](material-time/kaon-acceptance.json). An exploratory 2024 thesis fit using CERN NA62 data returned a candidate lifetime lower than stopped kaons in one selected window; it is not a completed collaboration lifetime measurement. The fit-window instability and a small hypothetical residual efficiency slope motivate a specific acceptance-validation agenda. This is now a priority data procurement lead alongside LHCb.

### Additional particle data and local-agent work packet

[Particle-scale data and archival DELPHI path](material-time/particle-scale-data.md) screens tau, neutral kaon, hyperon and neutron lifetime comparisons. It identifies recorded LEP1/LEP2 DST datasets and an official reproducible software environment, and specifies T01–T05 local work before any boost-inference claim. No binary data have been acquired.

### Molecular beam extension

[Molecular internal lifetimes](material-time/molecular-beams.md) records independent OH⁻ rotational population experiments at 10 and 60 keV, quantifies their insufficient boost leverage, and specifies a same-ring multi-energy design. No new empirical bound.

## Cross-repository checkpoint MT-2026-12-18

[Cross-repository maintenance and verified receipts](material-time-maintenance.md) · [machine-readable register](material-time-register.json). Local updates and scope decisions are tracked separately from evidence. The active register now contains only the four permitted receiving repositories; earlier broad distribution is historical and withdrawn. This is not a new experiment or change to the proof tree.

## 2026-12-18 continuation: laboratory data acquired and reanalysed

[Summary and reproducibility instructions](material-time/hour-data-audit/readout.md): Xe-124 RDDS summary-table reproduction (one upstream decay length, not two velocities independently measured), Th-229 solid-state clock figure-source data (actual download, frequency fits reproduced and lifetime sensitivity retained), and CERN LHCb D0 educational ROOT sample (actual download, checksum, schema and fixed selection diagnostic). All three outputs reproduced identically in one environment. The LHCb file has 91,583 candidate entries despite metadata 53,948; only four populated branches. No new empirical universality claim; full collider boost/selection gate remains closed.

### R09/R10 geometry and prospective design — 2026-12-18

[Follow-up readout](material-time/hour-data-audit/followup.md): ALICE educational V0 corpus (287 event directories, 346 records; repeated records and absent primary vertices) allows reconstruction proxies but not an unbiased transport exponent. Synthetic independent two-speed Xe-124 RDDS design establishes the calibration/counting gate. Molecular Sr2 clock and quantum proper-time literature are prospective bridges, not detected anomalies. No accepted claim promoted.

### R11/R12: quantum-clock baseline and differential molecular/nuclear/electronic transport design

[Bridge readout](material-time/hour-data-audit/bridge-clock-readout.md): free composite mass-energy dispersion generates the leading SR internal phase without absolute-speed sensing; a two-momentum superposition demonstrates coherence versus mean phase. Weak-field east/west transport arithmetic and nuisance-rank checks provide conditional feasibility targets, not a flight-ready clock or new empirical bound. Updated 2026 nuclear/molecular and multispecies clock literature included.

### Distribution checkpoint MT-2026-12-18-R2

[Updated maintenance register](material-time-maintenance.md) and [machine-readable register](material-time-register.json): Historical R2 distribution record (superseded by the restricted scope; excess handoffs withdrawn). Historical evidence and prior R1 retained.


### MT-2026-12-18-R3 — geometry, acceptance and independently measured velocity

[Extended empirical audit R13–R21](material-time/hour-data-audit/geometry-extended-readout.md): 5,250 educational LHCb events (175 files), acceptance-model sensitivity and synthetic false-rejection tests, independent ion-ring speed metrology, competing risks and covariant alternative parameterization. No new accepted departure from special relativity. Educational data are not calibrated precision samples.


## MT-2026-12-18-R4 — R22 inventory and next-work gates

[Evidence matrix](material-time/evidence-matrix.csv) · [dictionary and eligibility](material-time/evidence-matrix.md) · [prospective two-speed acquisition protocol](material-time/two-speed-acquisition-r23-r27.md). 28 source-linked retrospective rows; no complete independently calibrated matched two-channel/two-speed pair established. R23–R29 remain planned, not completed experimental iterations. Five-repository scope unchanged.


## MIDDLEGROUND — order, scale and clock identifiability (2026-12-18)

[Research checkpoint](material-time/relational-clock-readout.md) · [Frozen protocol](material-time/relational-clock-protocol.md) · [Numerical results](material-time/relational-clock-results.json) · [Dimension, boost and quantum controls](material-time/relational-controls-results.json). Positive conformal transformations preserve order; with inverse-volume adjustment of the event density the entire Poisson law is unchanged. Calibrated volume reconstructs known 1+1 geometry in simulations; endpoint chain length estimates geodesic distance, not arbitrary trajectory duration. Two million independently sampled pairs calibrate the known dimension estimator; disconnected chains match one dimension statistic without establishing manifold geometry. The quantum and rate-design controls distinguish classical correlations and cycle comparisons from identifiable dynamics. Both scripts reproduce byte-identically locally. An independent mathematical review checked the exact conformal/path result. No new empirical universality bound, biological exemption, or promoted theorem; the data gate and five-repository scope remain unchanged. The next frontier is a generative causal dynamics with independently fixed volume scale, dimension and clock response.

[Metric-free generative negative control](material-time/relational-generative-readout.md) · [Frozen initial protocol](material-time/relational-generative-protocol.md) · [Separate refinement protocol](material-time/relational-generative-refinement-protocol.md). A simple fixed-p forward-edge graph with transitive closure is calibrated only on its comparable-pair fraction at n=256. Refined p=.044 matched this fraction but failed the three-chain and height metrics. Eleven of 12 held-out cells failed the frozen tolerances across n=128–1024. This excludes only the tested candidate and scale range, not causal growth models in general. No metric, gravity or clock mechanism emerged. Both experiments and their negative results are preserved.

[Scale-dependent causal order and graph locality follow-up](material-time/relational-scale-readout.md). Three size-dependent edge-probability rules, calibrated only from the earlier fixed-p experiment, all fail the frozen 12-cell tests at n=128–2048. Expected path-count bounds exclude inverse-size and the tested logarithmic coefficient as pair-fraction asymptotics; an additional three-hop bound excludes the square-root scaling. Known causal-sprinkling link valency grows logarithmically with volume, numerically checked at five scales. Finite graph adjacency is distinct from spatially local dynamics. Prior source [PR #33](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/pull/33), scoped local [Objectivity PR #14](https://github.com/clickbytes/objectivity/pull/14), [HRCM issue #56](https://github.com/clickbytes/time-matters/issues/56). No empirical claim, changed proof status, accepted release or expanded scope.

[Static vacuum-shell boundary control](material-time/relational-gravity-shell.md): even a flat, stress-free vacuum interior with no proper acceleration has a comparison redshift relative to infinity fixed by shell compactness and asymptotic normalization. This exact GR check further excludes any purely local pressure/density/curvature-only rule for a remotely referenced clock rate. No change to SIRA or the accepted thesis.


## MIDDLEGROUND — fundamental scale and emergent Lorentz symmetry (2026-12-18)

[Full research checkpoint](material-time/fundamental-scale-readout.md) · [Initial frozen protocol](material-time/fundamental-scale-protocol.md) · [Quantum-critical scale](material-time/critical-scale-protocol.md) · [Euclidean scale and reconstruction](material-time/euclidean-scale-protocol.md) · [Velocity-network flow](material-time/velocity-network-protocol.md) · [Graph-selection control](material-time/graph-selection-protocol.md) · [Cospectral counterexample](material-time/cospectral-protocol.md) · [Statistical symmetry](material-time/homogenization-protocol.md) · [Conditional photon screen](material-time/dispersion-screen-protocol.md) · [Sitewise correction](material-time/local-saddle-protocol.md) · [Local curvature and compactified dimensions](material-time/local-geometry-protocol.md).

A dynamically generated gap in a constrained large-N isotropic Euclidean substrate and reflection-positive transfer reconstruction is the strongest conditional candidate tested. It generates dimensionless scales and a common continuum principal tensor without input Lorentz boosts, but presupposes graph, symmetry class and coupling. Direct Ising diagonalization, independent heat-kernel/Fourier integrations, 96 disordered cell models, restricted Yukawa velocity-network theorem and actual one-loop replication are reported. Finite-lattice exact invariance fails; weak coupling is insufficient for the illustrative velocity target; equal-degree graph selection fails and cospectral nonisomorphic graphs have identical spectral gaps/determinant weights. Sitewise multipliers correct the uniform regular-block assumption without rescuing the graph selector. No new empirical result or promoted claim; source and 16 new controls retained; only relevant scoped siblings to receive handoff. Further curvature and square controls distinguish local graph structure but fail to choose extended dimension: identical radius-two balls, zero curvature and local square rule give spectral dimensions 4,3,2,1 at longer scales.


## MIDDLEGROUND — fundamental relational organization (2026-12-18)

[Research checkpoint](material-time/relational-organization-readout.md) · [Graph dynamics](material-time/relational-organization-protocol.md) · [Event order](material-time/relational-events-protocol.md) · [Scale persistence](material-time/relational-multiscale-protocol.md) · [Local switches](material-time/relational-local-rewrite-protocol.md) · [Exact ensemble](material-time/relational-exact-protocol.md) · [Local degree relaxation](material-time/relational-degree-protocol.md) · [Exact detailed balance](material-time/relational-mh-protocol.md). Seven replayed synthetic studies, 180 trajectories and 4,838,400 proposed rewrites. A genuinely bounded-support path swap/slide preserves connectedness without nonlocal veto; slide has exactly verified MH reversibility in 9,060 connected small graph states. Local event partial order yields invariant reversible register operator over all linear extensions, but actual influence differs by gate/graph, and tick counts are not physical duration. Local square merit, global persistence and short annealing fail geometry selection; zero of 120 held-out cells pass all predeclared gates. Exact ensembles distinguish objective and optimization limits. No emergent metric, critical phase, all-sector common cone or physical clock derived. Existing scale and Lorentz conditional results remain. No promoted claims or expanded scope.


## MIDDLEGROUND — jointly dynamical relations and a protected common cone (2026-12-18)

[Main checkpoint](material-time/joint-dynamics-readout.md) · [Graph-intrinsic symmetry follow-up](material-time/graph-symmetry-readout.md) · [Joint protocol](material-time/joint-dynamics-protocol.md) · [Multi-mode cone protocol](material-time/projected-cone-protocol.md) · [Matter topology protocol](material-time/matter-topology-protocol.md) · [Intrinsic symmetry protocol](material-time/graph-symmetry-protocol.md).

Exact 579,840 graph-spin states, 5,722,112 spin states over 17 fixed regular topology controls, 21 reversible-lift spectral solves, 48 six-field projected-cone calculations, 38 isomorphism classes (9,060 labeled graphs). Seven outputs replayed byte-identically in the same environment. Graph/matter feedback changes motif organization but can select bottlenecks and compact dense structures. Detailed balance permits a positive configuration-space Hamiltonian, but the same equilibrium can have different gaps; no physical scale. Known Glauber/TFIM controls yield z≈2/1, respectively. Canonical quadratic multi-mode projection can protect common low-energy limiting speed by an imposed irreducible symmetry, but breaking it splits speeds; geometry, mass matrix and kinetic term remain stipulated. Exact spatial graph automorphism can preserve multiplet degeneracy but density-dependent preferences do not select extended geometry. No physical universal cone, Lorentz derivation, temporal calibration, empirical finding, postulate or evidence-grade change. Seven new regression controls, downstream handoff limited to directly related theory/clock projects.

## MIDDLEGROUND — mechanisms, entropy and alternative growth (2026-12-19)

**Local research checkpoint, DERIVED / CONDITIONAL / COMPUTED / REPRODUCED as scoped below.** The previous 0/120 geometry-gate result survives independent reproduction. No accepted thesis or empirical claim changes. [MG01 reproduction and solver multiplicities](material-time/mg-reproduction-2026-12-19.md) (14 replays, 212 tests passed, 2 skipped) · [MG03 source and entropy review](material-time/mg-literature-2026-12-19.md).

- **Entropy constraints:** [hyperfinite-geometry finite-temperature obstruction](material-time/hyperfinite-entropy-bound.md) and [initial-state, reversible evolution and entropy-export bounds](material-time/relational-state-entropy-bound.md). Both independently reviewed within stated graph-sector, counting and entropy assumptions. They exclude positive asymptotic geometric occupation in the specified high-entropy/intensive finite-temperature and reversible-preparation classes. Restricted graph histories, ground states and entropy-export mechanisms remain distinct alternatives.
- **Fixed-size mechanisms:** [exact joint coherent selection](material-time/coherent-selection-readout.md), [graph-only size extension through n=14](material-time/coherent-size-readout.md), [bounded-component cut profiles](material-time/decomposition-profile-readout.md), [real-time equal-diagonal controls](material-time/coherent-evolution-readout.md), [signed coherent dynamics](material-time/signed-coherent-readout.md), [nonreversible local drive](material-time/driven-geometry-readout.md). Strong redistribution can occur with no validated extended geometry; sign changes can select different permutation symmetry sectors, and a finite distance advantage disappears at n=14. None of these numerical gaps or update counts is calibrated physical time.
- **Matter and supplied graph controls:** [free-fermion geometry screen](material-time/fermion-geometry-readout.md) fails its 84/120 direction gate, followed by [thermodynamic limit comparison](material-time/fermion-thermodynamic-readout.md) resolving a low-temperature reversal near β=6.5 between the specific extended and block families. Fixed-family energy comparison does not account for the full graph entropy.
- **Causal growth:** [CSG experiment](material-time/causal-csg-readout.md) and [analytic Gaussian-family limit](material-time/causal-csg-logarithmic-limit.md). Fixed Gaussian couplings give invariant r-chain fractions tending in probability to exp[−γr(r−1)/2] under the reviewed assumptions, excluding simultaneous pair and triple limits of the 1+1 diamond for all γ>0. The best numerical candidate passes 6/15 cells; causal order is input.
- **Restricted growth alternative:** [edge grammar screen](material-time/relational-growth-grammar-readout.md) and [asynchronous schedule bounds](material-time/relational-growth-grammar-bounds.md). Synchronized and uniform single-edge replacement have provably different geometric exponents for branching gadgets; asynchronous held-out spectral diagnostics are the next test. Growth grammar imposes accessible histories, no target lattice dimension, and does not determine physical time.
- **Calibration:** [clock/volume tomography](material-time/clock-volume-tomography-readout.md). Exact local rank and nonlinear nulls show the need for independent path and absolute calibration; no real acquisition supplied.

The full geometry gate remains OPEN. Retain the graph entropy, compact/bottleneck, sign/sector, same-diagonal state, causal-chain and clock-calibration limitations in future protocols.

### Larger restricted-geometry holdouts

[Stochastic spectral trace study](material-time/grammar-spectral-readout.md) gives independently seeded asynchronous D/T graphs at 1,038, 6,222 and 37,326 vertices. Two D histories retain 9.125 validated octaves, two dangling-trap T histories retain 7.25, with numerical convergence/seed-split controls. Other histories are explicitly gated. This establishes finite spectral persistence under the restricted grammar; the presence of bridges and the trap control prevent manifold interpretation. [Conditional transport screen](material-time/grammar-transport-readout.md) with separately seeded graph families supplies the harmonic wave operator as an assumption: asynchronous D gives mean z≈1.52 and T ≈2.11 in the finite fit (path control ≈1). This prevents identifying the spectral plateau with relativistic transport. The actual field evolution, common cone and physical time remain OPEN. [Diagnostic figure](material-time/mg-iteration-diagnostics.png) compares the causal-chain constraint, fixed-family fermion competition and verified plateaux.

[Higher-order same-history quadrature check](material-time/grammar-spectral-order-readout.md) retains all prior validated plateau points and extends D to 11.125/12.5 octaves and T to 10.375/10.375 octaves at n=37,326. At the final validated endpoints the stopping conditions reflect probe uncertainty or finite return rather than the tested nested quadrature discrepancy. These are convergence checks of the same four histories and streams; independent geometry and physical propagation conclusions remain restricted as above.

### Approved cross-project documentation intake

[Evidence snapshot manifest](material-time/mg-evidence-manifest-2026-12-19.json) identifies 64 source artifacts and the related Time Matters reviews by content hash. It supports authorized scoped documentation transfer to Objectivity, Time Matters, SEED-G, PRISM, FRACTALS and the lab coordinator. Source conclusions remain scoped; recipient pilot and release gates are separate.

## MIDDLEGROUND II — MG-REL-02

[Source and protocol checkpoint](material-time/mg-next/MG2-00/READOUT.md) · [Initial inventory](material-time/mg-next/MG2-00/results.json)

The geometry, matter and coherent dynamics campaign is in progress. Frozen protocols specify the independent histories, controls and thresholds. No new physical gate has yet been established.

- [MG2-02 local matter coupling](material-time/mg-next/MG2-02/READOUT.md). All 96 local parameter/terminal combinations and Gaussian alternative controls pass. Independent scalar verification of 192 partition functions agrees within 6.2e-16 relative error. The geometry effects of this rule remain under investigation in MG2-03.
- [MG2-08 time and identifiability](material-time/mg-next/MG2-08/READOUT.md). The native calibration-transfer archive is reproduced using its locked numerical versions. The system numerical environment changes six seed-30 grid memberships but preserves the aggregate 67/100 comparison. The physical calibration gate remains open without independent measured clock/path/scale data.
- [MG2-04 local coherent dynamics](material-time/mg-next/MG2-04/READOUT.md). Twenty full labelled 6,144-dimensional cells show preparation-dependent graph probabilities, with a maximum pure/mixed D probability difference of 0.268853. Exact small block and signed-cycle controls pass. Initial energy differs across preparations, and no extended geometry is established.
- [MG2-09 Lorentz gate](material-time/mg-next/MG2-09/READOUT.md). Physical space-time calibration and propagation preconditions are still open. Lorentz-specific experiments remain blocked.
- [MG2-06 field/reservoir controls](material-time/mg-next/MG2-06/READOUT.md). Thirty-two six-vertex cells satisfy finite-difference and local reversible energy-jump checks. The fixed-graph integration screen fails at the main steps .02 and .01 and passes at .005. Larger topology evolution is gated.
- [MG2-07 conditional two-sector harmonic control](material-time/mg-next/MG2-07/READOUT.md). At 174 vertices on fixed D/T and path graphs, the prescribed bare sector frequency ratio of 2 survives independent excitation and matrix-exponential comparisons. No large-scale dynamical exponent or common cone has been established.
- [MG2-03 matter-coupled growth and robustness](material-time/mg-next/MG2-03/READOUT.md). All 560 growth cells are present. The predeclared F64 improvement of 0.10 relative to the composition-matched shuffled control fails across all eight histories, both during growth and following 10% net perturbations. At 37,326 nodes the mean difference favoring C1 is -0.003402 at baseline, -0.004374 after uniform switches and -0.004692 after energy-weighted switches. The full geometric diagnostics continue.
- [MG2-05 conditional criticality](material-time/mg-next/MG2-05/READOUT.md). All 216 specified conditional fixed-graph cells have results, with 23 passing the frozen chain convergence tests, all at beta=0.1. The other 193 remain underdetermined after the one permitted budget doubling. The critical scaling mechanism remains open.
- [MG2-01 geometry gate](material-time/mg-next/MG2-01/G1.md). **G1 passes the scoped stability screen in 4/6 histories.** Histories 31, 33, 35 and 36 satisfy the positive distance power prediction, volume/exit scaling, long plateau, projector and 10% perturbation criteria. Histories 32 and 34 lack a qualifying g5 volume window. At the largest size, D plateaux span 11.375–12.375 octaves before/after perturbation, T spans 6–10.375, and matched random graphs retain one octave. D low-mode trap shares are much smaller than T. Some random low-mode projector controls and supplementary cells remain unavailable or in progress. This is a finite restricted-growth stability result.

MG2-03 unperturbed full geometry now includes all 160 main cells, with costly spectra on the preregistered four histories. At the largest size, the composition-matched dH difference C1−C2 is +0.0662 (95% whole-history interval [0.0248, 0.1075]). The power-before-log held-out prediction passes 6/8 C1 versus 8/8 C2. These finite differences refine the beyond-composition comparison while G2 remains negative.

[MG-REL-02 complete session review](material-time/mg-next/MG2-10/READOUT.md) · [Cross-project source manifest](material-time/mg-next/session-01-intake.json). The first 30-minute checkpoint is STO `2cbeb2c`. All 1,755 source artifacts, 11 protocols, 66 prior sources and maximum mutation depth D6 were structurally audited. Remaining diagnostics are explicitly resumable (six geometry cells, twelve random projectors and 230 expensive robustness cells).

**Publication-stage follow-up.** The full Time Matters suite has since completed successfully (813 collected, optional skips, exit code 0) using NumPy 2.5.5 and SciPy 1.18.1 from its lock. Its build check passed. The earlier packet checkpoint retains its historical test status, and the follow-up is documented in Time Matters `reviews/middleground-mg2-08-2026-12-19.md`.

[Permanent findings register](../FINDINGS.md) indexes the dated research findings, evidence status, immutable source checkpoints, limitations and outstanding questions.

### Selected next direction

[Stability of mixed D/T relational growth](material-time/mg-mixed-geometry-direction.md) will investigate whether the G1 result extends to an interior region of mixed substitution, followed conditionally by a matched-composition local-correlation discriminator. The design is OPEN and must be frozen before new calculations. The current scientific gate results and pending diagnostics remain recorded.

## MIDDLEGROUND — MG-REL-03 mixed composition and local memory

[First-iteration evidence and resume commands](material-time/mg-rel-03/READOUT.md) · [Frozen initial protocol](material-time/mg-rel-03/PROTOCOL.md) · [Review and scope](material-time/mg-rel-03/REVIEW.md) · [Exact lineage drift derivation](material-time/mg-rel-03/DERIVATION.md).

The new independent pure-D G1 screen passes 5/6 histories. At 223,950 vertices, fresh matched p=.75 local-memory histories reduce F64 after 10% perturbation by mean .119527 in all six pairs above the .10 screen. The benefit extends through a cutoff of 5% of the graph; half-graph effects remain unresolved. The q sensitivity control is consistent with zero effect at q=0. Full larger-window spectral/projector coverage remains a separate requirement. See the [complete findings register](../FINDINGS.md).

### Spectral continuation and endogenous memory

[Continuation protocol](material-time/mg-rel-03/CONTINUATION.md) · [Validated exact-prefix numerical continuation](material-time/mg-rel-03/NUMERICAL-CONTINUATION.md) · [MG-REL-04 local-memory protocol](material-time/mg-rel-04/PROTOCOL.md) · [Successor flow](material-time/mg-rel-04/FLOW.md). The author requested completion of the 60 outstanding g7 diagnostics before the next experiment. The new local rule inherits or copies an adjacent tag with symmetric innovations and no supplied D/T proportion. Both initial tags, balanced-copy and identity controls, matched chronological shuffles and four fixed local-parameter pairs are specified before measurement.

[30-minute spectral continuation checkpoint](material-time/mg-rel-03/CONTINUATION-READOUT.md) records 123/144 tasks complete, all 100 stored projector ranks verified, and four of six complete joint passing histories in each of lineage and matched shuffle. Twenty-one cells remain pending and the successor experiments await their completion review.

**A4 complete.** All 144 diagnostics and 120 stored projector ranks verified. Both lineage and matched shuffle pass full g6/g7 G1 in 6/6 histories; the matched perturbation F64 benefit is .119527 and rank-16 low-mode trap-share reduction .117467 [.109262,.126024]. [Complete continuation review](material-time/mg-rel-03/CONTINUATION-READOUT.md). The geometry evidence is for a specified mixed composition, with the endogenous-memory experiment now released for the separately frozen initial breadth and extension.

## MIDDLEGROUND — MG-REL-04 endogenous local memory

[Experiment protocol](material-time/mg-rel-04/PROTOCOL.md) · [Complete cheap-stage readout](material-time/mg-rel-04/READOUT.md) · [Iteration flow](material-time/mg-rel-04/FLOW.md). All 2,040 cheap observations at g3–g7 are computed; q=.50 and ε=.25 pass the predeclared common finite-window composition and matched F64 screens in both root classes, with active D root means .49432 and .51279 and after-disturbance matched benefits .127392 and .131020. Balanced and identity controls indicate that symmetric innovation and local memory account for much of the observed effect. Full G1 remains a separate conditional test; the unique jointly qualifying parameter pair is the focus of the next depth allocation.

**Focused full geometry complete.** At q=.50, ε=.25 all 324 focused tasks and 264 projector ranks verify. Candidate and matched shuffle each pass full G1 6/6 from each root class, together with the predeclared common-composition and matched F64 criteria. The low-mode trap-share reduction after disturbance is .110016 (T-root) and .124231 (D-root), with PR benefit unresolved. [Full outcome](material-time/mg-rel-04/DEPTH-FOCUS.md), [structure and limits of local topology bias](material-time/mg-rel-04/MECHANISM-REVIEW.md), [focused depth evidence manifest](material-time/mg-rel-04/depth-manifest.json). The 1,660 other eligible depth cells, independent fresh histories and full symmetric controls remain open.

## MIDDLEGROUND — MG-REL-05 universality campaign

[Status and full documentation map](material-time/mg-rel-05/STATUS.md) · [Draft pilot protocol](material-time/mg-rel-05/PROTOCOL.md) · [Historical recreation audit](material-time/mg-rel-05/audit00/README.md) · [Exact resume instructions](material-time/mg-rel-05/NEXT_RUN.md). MG4 historical full-depth continuation has 391/1,984 measured, including 67 previously outstanding cells, 1,593 pending. The new universality campaign has enumerated three symmetric local motifs, prepared E1–E3 implementation and a 10,640-task pilot ledger, and has not opened new pilot results. Wider scaling, propagation, criticality and physical-scale claims remain open.

Stage00 completed: independently regenerated 112 cheap/sequence/perturbation artifacts and eight random snapshots byte-identically, and all 40/40 historical depth scientific payloads exactly. U0 supported within tested range. The [current decision register](material-time/mg-rel-05/DECISIONS.md) records H1–H7 and U0–U4 without promoting unperformed experiments. The author requested a status handoff at this stable checkpoint, prior to new pilot release.

[MG5 staged allocation](material-time/mg-rel-05/EXECUTION-PLAN.md) and [timing budget](material-time/mg-rel-05/execution-budget.json) separate the historical continuation, eight-history pilot, independent confirmation and blind transfer. Current estimate from measured MG4 solver strata is 21.46 CPU-hours for the historical remainder and 10.14 CPU-hours for E1 pilot depth. Larger new campaign costs require actual benchmarks; no new scientific pilot result is included in this allocation.

[Five-agent Luna High flow](material-time/mg-rel-05/AGENT-FLOW.md), [validated machine-readable DAG](material-time/mg-rel-05/AGENT-FLOW.json) and [role briefs](material-time/mg-rel-05/AGENT-BRIEFS.md) allocate historical completion, mechanisms, geometry, propagation and independent review, with explicit release gates and numerical worker limits. Five logical roles rotate within the current session's three available child slots.

Five Luna High roles completed an initial iteration with 562/1,984 historical depth cells computed and 204/204 deterministic archive replays. The new pilot remains unopened pending end-to-end estimator and scheduler integration. [Iteration review and next priorities](material-time/mg-rel-05/ITERATION-REVIEW.md) records the current evidence and explicit limitations.

[Three-agent coordination](material-time/mg-rel-05/THREE-AGENT-COORDINATION.md) now defines the concurrent growth/history, geometry/propagation and independent integrity/statistics lanes. The validated expanded dependency graph retains the existing pilot, confirmatory and blind prerequisites.

An analysis of all 204 deterministic archive replays finds decreasing net interface imbalance while normalized absolute interface mass remains approximately stable across g3–g7. The matched shuffle control shows stronger cancellation than candidate, so the descriptive compensation result does not isolate a causal topology-copying effect. [Stratified analysis](material-time/mg-rel-05/historical-replay-analysis.json) and [decision register](material-time/mg-rel-05/DECISIONS.md).

At the first three-agent execution checkpoint, historical depth coverage is 601/1,984, with native q=.75 ε=.10 candidate and balanced G1 passing 6/6 in each root. The remaining 1,383 historical cells and independently seeded pilot remain open.

Second three-agent historical checkpoint: 634/1,984 computed; 1,350 pending. The independent audit verifies all 310 measurements added after the original focused baseline.

The three-agent integration has passed the final synthetic readiness checks (58 tests) and frozen the 17,680-task pilot union, retaining the original task ledger. [Pilot readiness review](material-time/mg-rel-05/PILOT-READINESS.md). The first production admission begins with E1 growth; independent confirmation and blind validation remain unreleased.

The first independent MG5 pilot admission completed four E1 growth tasks through g7, with all artifact checks passing. [Pilot status](material-time/mg-rel-05/campaign-status.json). No complete history block has yet been evaluated for new replication.

Third three-agent historical checkpoint: 672/1,984 computed, 1,312 pending; independent stored audit of 348 post-focus cells passes. The fresh pilot queue is running separately.

Second scientific pilot checkpoint: 47 E1 growth tasks completed and artifact-audited, 17,633 remaining pilot tasks. Independent replication conclusions await complete growth/depth history blocks.

Fourth historical checkpoint: 702/1,984 computed, 1,282 pending; 378 historical-extension cells independently audited, including 300 projector ranks.

All 80 independently seeded E1 growth tasks completed and passed artifact audit. The 752 full E1 depth cells and other pilot scopes are pending; the coordinator adopted a reviewed cached scheduling wrapper preserving the frozen scientific worker and ledger. [Operational amendment](material-time/mg-rel-05/OPERATIONAL-ADDENDUM-02.md).

Fifth historical checkpoint: 734/1,984 computed, 1,250 pending. Audit passes 410 extension cells and 328 projector ranks. At q=.75 ε=.10 T-root shuffle has 5/6 native G1 successes; D-root coverage remains pending.

Fresh independent E1 pilot growth reproduces the historical cheap-effect direction and magnitude on eight whole-history blocks: disturbed F64 benefit .12497 [.12082,.12912] and .13230 [.12418,.14043] (T and D roots, simultaneous 95% intervals); active/cumulative root-gap intervals fit within ±.10. [Exploratory growth readout](material-time/mg-rel-05/E1-GROWTH-READOUT.md). Full G1 and independent confirmation remain necessary before promoting H1/H2/U1.

First native E1 depth window completed 12/752 cells and independently verified eight spectra and eight projector ranks. Actual g7 native solver times are substantially larger than earlier prefix-optimized historical results; exact-prefix transfer requires separate validation.

Sixth historical checkpoint: 752/1,984 computed, 1,232 pending; independent stored audit of 428 extension records passes, including 340 projector ranks.

Pilot depth progressed to 30/752 cells, all independently audited, while historical coverage reached 772/1,984. Exact prefix parity transferred to one verified g7 pilot spectrum, but its runtime was slower on the concurrent host; the native solver remains selected. [Operational trial](material-time/mg-rel-05/OPERATIONAL-ADDENDUM-03.md).

Lower-contention trial: historical 791/1,984 and pilot 121/17,680 (41/752 E1 depth), all audited. [Operational trial](material-time/mg-rel-05/OPERATIONAL-ADDENDUM-03.md) retains two workers per queue with longer admissions. [Independent universality literature review](material-time/mg-rel-05/UNIVERSALITY-LITERATURE-REVIEW.md) records related hierarchical, voter and wave models without asserting priority.

An independent reviewer reproduced all 83 fresh exploratory E1 growth contrasts and their paired bootstrap exactly, verifying 832 source artifact hashes. [Independent readout verification](material-time/mg-rel-05/E1-GROWTH-READOUT-INDEPENDENT-VERIFY.md). Future confirmation and blind plan framework remains result-blind and unreleased.

Paired archive contrasts differentiate gross interface mass from cancellation: candidate has lower normalized gross interface mass in 40/40 strata but weaker relative cancellation than exact shuffle in 39/40. [Exploratory archive report](material-time/mg-rel-05/ARCHIVE-COMPENSATION-EXPLORATORY.md). This motivates prospective mechanism contrasts without identifying their causality.

Historical q=.75 ε=.10 branch/root G1 coverage is complete; candidate, balanced and identity 6/6 in both roots, shuffle T 5/6 D 6/6. Historical total 821/1,984, pilot 141/17,680 (61/752 E1 depth). [Mixed admission](material-time/mg-rel-05/OPERATIONAL-ADDENDUM-04.md) preserves the frozen solver and runs independent E2/E3→E4 growth alongside E1 depth.

First partial E1 full G1 readout records candidate PASS in both roots for history 201 and balanced/identity/shuffle T-root PASS. All other required history/arm gates remain pending. [Partial checkpoint](material-time/mg-rel-05/e1-growth-readout/E1-CHECKPOINT-20261220.md).

[Exact identity root-memory prediction](material-time/mg-rel-05/E2-IDENTITY-ROOT-MEMORY.md) derives the root-gap decay exponent `(6/5)(1−q)(a+b)`. The g7 expected gap is .03233 at q=.50 symmetric ε=.25 and .50882 at q=.75 symmetric ε=.10, providing a simple analytic explanation to test against local-copy effects. The first is descriptively close to the published fresh candidate pilot gap .03244. Asymmetry changes the expectation's fixed point without changing the gap factor at fixed a+b. No equivalence or causal geometry conclusion follows.

First mixed pilot admission added 20 E1 depth and 68 independent E2/E3 growth cells. Total 229/17,680, native depth 81/752, all computed state and depth checks pass. The primary confirmation power-family definition and E2/E3 readout were refined in analysis-only code; no scientific runtime or tolerance change.

Tenth historical checkpoint: 851/1,984 completed, 1,133 pending; independently verified 527 extension cells and 420 ranks.

Second mixed pilot checkpoint: 310/17,680, 104/752 E1 depth; history 201 complete with all eight G1 rows passing, seven histories pending. Historical 881/1,984. Independent [E5 synthetic resolution calibration](material-time/mg-rel-05/E5-STOCHASTIC-RESOLUTION.md) identifies inadequate ds and return-curve precision at the fixed 32×32 walker budget. Preserve tolerances and investigate a separate calibrated estimator.

Third mixed checkpoint: 386/17,680 pilot, 125/752 E1 depth; historical 911/1,984. [E5 trace calibration](material-time/mg-rel-05/E5-IRREGULAR-TRACE-EXTENSION.md), [independent trace audit](material-time/mg-rel-05/E5-TRACE-ESTIMATOR-INDEPENDENT-REVIEW.md), [E6 scale fixtures](material-time/mg-rel-05/E6-SCALE-CANDIDATE-SYNTHETIC-REVIEW.md) and [E7 diagnostics](material-time/mg-rel-05/E7-SYNTHETIC-DIAGNOSTIC-ADDENDUM.md) record synthetic method checks while frozen pilot work continues.

Fourth mixed pilot checkpoint: 466/17,680, 145/752 E1 depth; historical 941/1,984. The [E2/E3 checked bundle](material-time/mg-rel-05/e2-e3-readout/partial-checkpoint-466.json) has 305 computed growth tasks, with pending and not-planned generations explicit. [Optional four-worker operational trial](material-time/mg-rel-05/OPERATIONAL-ADDENDUM-05.md) will measure throughput under unchanged runtime and tolerances.

[Partial E2/E3 checkpoint 466](material-time/mg-rel-05/e2-e3-readout/PARTIAL-CHECKPOINT-466-REVIEW.md) independently records exact identity expectation checks and 3/8 complete paired H3 histories. Evolving active-share K+−K− differences are small in these partial blocks; full data and confirmation remain pending.

Four-worker mixed trial: 585/17,680 pilot, 165/752 E1 depth; historical 971/1,984. Trial added 119 cells (99 growth, 20 depth) in 1041.031 s. [Synthetic margin calibration](material-time/mg-rel-05/E5-FSS-MARGIN-CALIBRATION-REVIEW.md) shows finite-size and noise limit exact tolerance decisions. [E6 grouped adapter](material-time/mg-rel-05/E6-GROUPED-SYNTHETIC-ADAPTER-REVIEW.md) and [E7 event-growth fixture](material-time/mg-rel-05/E7-EVENT-GROWTH-SYNTHETIC-REVIEW.md) extend synthetic method checks; campaign verdicts remain open.

[Partial E2/E3 checkpoint 585](material-time/mg-rel-05/e2-e3-readout/PARTIAL-CHECKPOINT-585-REVIEW.md) increases primary H3 complete paired histories from three to four, preserving small descriptive evolving active-share differences and missingness. Exact identity expectation checks match for all 340 observed history slots.

Second four-worker mixed checkpoint: 706/17,680 pilot, 185/752 E1 depth; historical 994/1,984. Independent [scratch g7 full probe benchmark](material-time/mg-rel-05/scratch-probe-benchmark/manifest.json) completed in 717.438 s with 663,024 KiB peak RSS, verified metadata, and blocked event-level E7. [Resource envelope](material-time/mg-rel-05/E4-E7-RESOURCE-ENVELOPE.md) records assumptions and exact evidence.

[Partial E2/E3 checkpoint 706](material-time/mg-rel-05/e2-e3-readout/PARTIAL-CHECKPOINT-706-REVIEW.md) increases primary H3 complete paired histories to six, with small descriptive active-share differences, simultaneous interval and missingness retained. Exact identity expectation checks match for all 416 observed slots.

[MG5 analytical iteration summary](material-time/mg-rel-05/ITERATION-ANALYSIS-20261220.md) consolidates the latest numerical and analytic evidence, current H/U decisions and next critical path. [g7-size synthetic cache parity](material-time/mg-rel-05/SCALING-EXACT-G7-SCRATCH-REVIEW.md) improved timed BFS bundle from 191.817 to 81.065 s with exact measured-array/RNG parity. Full native scratch parity and reliable process RSS are still required before activation.

Final paused analytical checkpoint: 839/17,680 pilot (209/752 E1 depth), 1,021/1,984 historical. E2/E3 growth union 614/656. Both queues drained and audited; [analytical report](material-time/mg-rel-05/ITERATION-ANALYSIS-20261220.md), [restart](material-time/mg-rel-05/NEXT_RUN.md).

[MG5 performance checkpoint](material-time/mg-rel-05/OPERATIONAL-ADDENDUM-06.md) records incremental dispatch, audit parity and a sparse distance prototype on the preserved TD g7 fixture. The real queue remains paused at 839 completed pilot tasks. End-to-end probe profiling is the next optimization priority.

[Full TD scratch profile](material-time/mg-rel-05/OPERATIONAL-ADDENDUM-07.md) found failed relaxation inside a completed g7 probe. The experimental solver passed two shifts at g5–g7. The g7 job ran 11.32× faster with 18% higher peak RSS on one history. Production and scientific decisions remain unchanged.

[Remaining MG-REL work](material-time/mg-rel-05/REMAINING-FLOW-839.md) maps 963 historical and 16,841 distinct pilot IDs to three agents, then separate confirmation and blind gates. [Printable graph](material-time/mg-rel-05/MG-REL-flow-839.pdf).

[MG5-WINDOW-pilot-1797774191110722468](material-time/mg-rel-05/window-evidence/pilot-1797774191110722468.json) pilot drained audit at 2026-12-20T13:43:53Z, 16,787 pending. Next stage mixed.

[Resumed MG5](material-time/mg-rel-05/WINDOWS-839.md) passed its first recovery audit at 893 completed states. [Independent checks](material-time/mg-rel-05/e5-trace-scratch-d839/REVIEW.md) show that the frozen E6 solver can return a higher eigenvalue as the gap. All relaxation inferences remain withheld. The [E4 method decision](material-time/mg-rel-05/E4-R01-FREEZE.md) fixes both adjacency directions before real ranking.

[All 656 E2/E3 pilot tasks](material-time/mg-rel-05/e2-e3-readout/COMPLETE-PILOT-656-REVIEW.md)
passed the replay checks. Reversing copying on frozen graphs worked as
designed. A persistent effect during growth remains inconclusive across
eight histories. The published 896-state subset is independently audited.

[MG5-WINDOW-history-1797774771843217561](material-time/mg-rel-05/window-evidence/history-1797774771843217561.json) history drained audit at 2026-12-20T13:53:16Z, 933 pending. Next stage history.

[Audited publication at 1,069 pilot tasks](material-time/mg-rel-05/campaign-status.json)
includes 295/8,000 E4 growth IDs. MG4 is at 1,051/1,984. Both local
[supervisors](material-time/mg-rel-05/WINDOWS-839.md) resumed after audit.

[MG5-WINDOW-pilot-1797775209192528202](material-time/mg-rel-05/window-evidence/pilot-1797775209192528202.json) pilot drained audit at 2026-12-20T14:00:55Z, 16,487 pending. Next stage mixed.

[MG5-WINDOW-history-1797775895749535145](material-time/mg-rel-05/window-evidence/history-1797775895749535145.json) history drained audit at 2026-12-20T14:12:00Z, 903 pending. Next stage history.

[MG5-WINDOW-pilot-1797776250947160232](material-time/mg-rel-05/window-evidence/pilot-1797776250947160232.json) pilot drained audit at 2026-12-20T14:18:27Z, 16,145 pending. Next stage mixed.

[MG5-WINDOW-history-1797776982566085091](material-time/mg-rel-05/window-evidence/history-1797776982566085091.json) history drained audit at 2026-12-20T14:30:09Z, 873 pending. Next stage history.

[MG5-WINDOW-pilot-1797777294376426297](material-time/mg-rel-05/window-evidence/pilot-1797777294376426297.json) pilot drained audit at 2026-12-20T14:36:03Z, 15,805 pending. Next stage mixed.

[MG5-WINDOW-history-1797778103705398251](material-time/mg-rel-05/window-evidence/history-1797778103705398251.json) history drained audit at 2026-12-20T14:48:49Z, 843 pending. Next stage history.

[MG5-WINDOW-pilot-1797778521739934107](material-time/mg-rel-05/window-evidence/pilot-1797778521739934107.json) pilot drained audit at 2026-12-20T14:56:34Z, 15,455 pending. Next stage mixed.

[MG5-WINDOW-history-1797779182502559025](material-time/mg-rel-05/window-evidence/history-1797779182502559025.json) history drained audit at 2026-12-20T15:06:47Z, 813 pending. Next stage history.

[MG5-WINDOW-pilot-1797779633119495964](material-time/mg-rel-05/window-evidence/pilot-1797779633119495964.json) pilot drained audit at 2026-12-20T15:15:09Z, 15,129 pending. Next stage mixed.

[Audited snapshot at 2,551 pilot tasks](material-time/mg-rel-05/STATUS.md)
includes 1,684 E4 growth IDs. Historical coverage reached 1,171 of 1,984.

[MG5-WINDOW-history-1797780379145910412](material-time/mg-rel-05/window-evidence/history-1797780379145910412.json) history drained audit at 2026-12-20T15:26:46Z, 783 pending. Next stage history.

[Recovery experiments and engine verification](material-time/mg-rel-05/RECOVERY-REPORT.md)
found no active repair signal through g5. Pairing choices changed trajectory
divergence. In separate histories, a rewiring shock changed the spectral gap
and a tag permutation changed F64. Inherited shortcuts remain a simpler
explanation for the gap shift. The latest published historical count is
1,201/1,984. The accelerated engine remains experimental.

[Engine 08 large-graph cross-check](material-time/mg-rel-05/engine08/g7/REVIEW.md)
matched four g7 gaps by generalized block iteration. The production worker
and its interpretation restrictions remain unchanged.

[MG5-WINDOW-pilot-1797780772673064518](material-time/mg-rel-05/window-evidence/pilot-1797780772673064518.json) pilot drained audit at 2026-12-20T15:34:21Z, 14,871 pending. Next stage mixed.

[MG5-WINDOW-history-1797781513079387829](material-time/mg-rel-05/window-evidence/history-1797781513079387829.json) history drained audit at 2026-12-20T15:45:41Z, 753 pending. Next stage history.

[MG5-WINDOW-pilot-1797781866280833303](material-time/mg-rel-05/window-evidence/pilot-1797781866280833303.json) pilot drained audit at 2026-12-20T15:52:42Z, 14,534 pending. Next stage mixed.

[MG5-WINDOW-history-1797782635771417729](material-time/mg-rel-05/window-evidence/history-1797782635771417729.json) history drained audit at 2026-12-20T16:04:22Z, 723 pending. Next stage history.

[MG5-WINDOW-pilot-1797783137414031288](material-time/mg-rel-05/window-evidence/pilot-1797783137414031288.json) pilot drained audit at 2026-12-20T16:14:08Z, 14,191 pending. Next stage mixed.

[MG5-WINDOW-history-1797783625969492254](material-time/mg-rel-05/window-evidence/history-1797783625969492254.json) history drained audit at 2026-12-20T16:20:56Z, 693 pending. Next stage history.

[MG5-WINDOW-pilot-1797784197649417116](material-time/mg-rel-05/window-evidence/pilot-1797784197649417116.json) pilot drained audit at 2026-12-20T16:31:55Z, 13,849 pending. Next stage mixed.

[MG5-WINDOW-history-1797784636175104837](material-time/mg-rel-05/window-evidence/history-1797784636175104837.json) history drained audit at 2026-12-20T16:37:46Z, 663 pending. Next stage history.

[MG5-WINDOW-pilot-1797785276849847040](material-time/mg-rel-05/window-evidence/pilot-1797785276849847040.json) pilot drained audit at 2026-12-20T16:50:01Z, 13,506 pending. Next stage mixed.

[MG5-WINDOW-history-1797785677982522565](material-time/mg-rel-05/window-evidence/history-1797785677982522565.json) history drained audit at 2026-12-20T16:55:08Z, 633 pending. Next stage history.

[MG5-WINDOW-pilot-1797786383510126315](material-time/mg-rel-05/window-evidence/pilot-1797786383510126315.json) pilot drained audit at 2026-12-20T17:08:32Z, 13,167 pending. Next stage mixed.

[MG5-WINDOW-history-1797786698920148965](material-time/mg-rel-05/window-evidence/history-1797786698920148965.json) history drained audit at 2026-12-20T17:12:11Z, 603 pending. Next stage history.

### 2026-12-20 · Matched shortcut challenge

[REC04 and REC05](material-time/mg-rel-05/SHORTCUTS-REPORT.md) found larger g5 normalized gaps with long links even when both branches replaced the same original edges. Passive growth replay preserved the contrast. The role of intermediate distances, cycles and bottlenecks remains open. The checkpoint covers 4,513 MG5 pilot tasks and 1,381 MG4 depth tasks. Universal geometry and physical calibration remain unresolved.

The [three-agent graph](material-time/mg-rel-05/SHORTCUTS-FLOW.md) assigns the next feasibility, independent calibration and queue audit steps after PR 93. The proposed intermediate-distance challenge remains unrun.

[MG5-WINDOW-pilot-1797787508671953811](material-time/mg-rel-05/window-evidence/pilot-1797787508671953811.json) pilot drained audit at 2026-12-20T17:27:29Z, 12,843 pending. Next stage mixed.

[MG5-WINDOW-history-1797787762960736783](material-time/mg-rel-05/window-evidence/history-1797787762960736783.json) history drained audit at 2026-12-20T17:29:53Z, 573 pending. Next stage history.

[MG5-WINDOW-history-1797788875321540388](material-time/mg-rel-05/window-evidence/history-1797788875321540388.json) history drained audit at 2026-12-20T17:48:24Z, 543 pending. Next stage history.

[MG5-WINDOW-pilot-1797788814682466442](material-time/mg-rel-05/window-evidence/pilot-1797788814682466442.json) pilot drained audit at 2026-12-20T17:49:16Z, 12,498 pending. Next stage mixed.

[MG5-WINDOW-history-1797790011082279053](material-time/mg-rel-05/window-evidence/history-1797790011082279053.json) history drained audit at 2026-12-20T18:07:20Z, 513 pending. Next stage history.

### 2026-12-20 · MG-REL retrospective

The [evidence review and decision table](material-time/mg-rel-05/RETROSPECTIVE-5182.md) separates reproducible shortcut effects from unresolved active repair and universal geometry. It records the coupling sensitivity, two corrections, engineering limits and 17:49 UTC audit snapshot. The [next test](material-time/mg-rel-05/SHORTCUTS-FLOW.md) remains at design stage.

[MG5-WINDOW-pilot-1797789997722984883](material-time/mg-rel-05/window-evidence/pilot-1797789997722984883.json) pilot drained audit at 2026-12-20T18:09:07Z, 12,171 pending. Next stage mixed.

### 2026-12-20 · Local composition and global transport

The [MG-REL deduction report](material-time/mg-rel-05/deduction/README.md) gives positive g7 expected root contrasts inside the practical margin, separate terminal growth rates for pure T and D, and an exact recurrence for degree-weighted bridge cuts. [Matched passive replay](material-time/mg-rel-05/deduction/transport/RESULTS.md) shows that the average number of unavoidable bridges falls by 48.5% with long links at g5. An exact spectral counterexample excludes a deterministic improvement rule. Cross-grammar transfer and physical calibration remain open.

[MG5-WINDOW-history-1797791153684611249](material-time/mg-rel-05/window-evidence/history-1797791153684611249.json) history drained audit at 2026-12-20T18:26:29Z, 483 pending. Next stage history.

[MG5-WINDOW-pilot-1797791206846172413](material-time/mg-rel-05/window-evidence/pilot-1797791206846172413.json) pilot drained audit at 2026-12-20T18:29:33Z, 11,879 pending. Next stage mixed.

[MG5-WINDOW-history-1797792170023306742](material-time/mg-rel-05/window-evidence/history-1797792170023306742.json) history drained audit at 2026-12-20T18:43:24Z, 453 pending. Next stage history.

[MG5-WINDOW-pilot-1797792355395131456](material-time/mg-rel-05/window-evidence/pilot-1797792355395131456.json) pilot drained audit at 2026-12-20T18:48:49Z, 11,542 pending. Next stage mixed.

[MG5-WINDOW-history-1797793147973037372](material-time/mg-rel-05/window-evidence/history-1797793147973037372.json) history drained audit at 2026-12-20T18:59:41Z, 423 pending. Next stage history.

### 2026-12-20 · Three coordinated investigations after PR 96

[The NEXT-96 guide](material-time/mg-rel-05/flow-next/README.md) gives geometry, memory and dynamics separate starting tasks, files and stopping conditions. The [full dependency graph](material-time/mg-rel-05/flow-next/all.md) connects their reviews to a conditional transfer test. [The coordinator](material-time/mg-rel-05/flow-next/Q.md) checks current windows and resource availability first. No additional study is released by this plan.

[MG5-WINDOW-pilot-1797793575258823334](material-time/mg-rel-05/window-evidence/pilot-1797793575258823334.json) pilot drained audit at 2026-12-20T19:09:21Z, 11,208 pending. Next stage mixed.

[MG5-WINDOW-history-1797794258337967606](material-time/mg-rel-05/window-evidence/history-1797794258337967606.json) history drained audit at 2026-12-20T19:18:19Z, 391 pending. Next stage history.

### 2026-12-20 · NEXT-96 first results

[Integrated execution checkpoint](material-time/mg-rel-05/runs/NEXT-96/hour1/CHECKPOINT-01.md) records independent geometry diagnostics, conditional validation of the bridge recurrence, exact short-return locality and the negative g3 shared-clock prediction. Original three-band admission remains held after the failed feasibility check. New continuation and feasibility work uses separately frozen designs.

[MG5-WINDOW-pilot-1797795092299552541](material-time/mg-rel-05/window-evidence/pilot-1797795092299552541.json) pilot drained audit at 2026-12-20T19:34:46Z, 10,977 pending. Next stage mixed.

[MG5-WINDOW-history-1797795353341151118](material-time/mg-rel-05/window-evidence/history-1797795353341151118.json) history drained audit at 2026-12-20T19:36:34Z, 363 pending. Next stage history.

### 2026-12-20 · NEXT-96 intermediate checkpoint

[Checkpoint 2](material-time/mg-rel-05/runs/NEXT-96/hour1/CHECKPOINT-02.md) adds the matched three-band pilot, exact urn variance, prospective old-cohort transport and mode-dependent relaxation. The cut-crossing search fails to match complete paired histories under its original exact-length condition. A compressed gap solver remains scratch after adverse near-pole checks. Larger conditional g8 and fresh distance replications continue separately.

### 2026-12-20 · NEXT-96 independent distance and g8 memory results

[Checkpoint 3](material-time/mg-rel-05/runs/NEXT-96/hour1/CHECKPOINT-03.md) records independent 128-history graded normalized-gap results across g5/g6, including exact scalar bridge matching sensitivity, and successful conditional g8 predictions. Guarded spectral reduction and new cut-intervention designs remain research prototypes. The frozen blind evaluation has not opened.

[MG5-WINDOW-history-1797796443758418432](material-time/mg-rel-05/window-evidence/history-1797796443758418432.json) history drained audit at 2026-12-20T19:54:44Z, 343 pending. Next stage history.

[MG5-WINDOW-pilot-1797796523114811547](material-time/mg-rel-05/window-evidence/pilot-1797796523114811547.json) pilot drained audit at 2026-12-20T19:58:34Z, 10,789 pending. Next stage mixed.

### 2026-12-20 · NEXT-96 final hour review

[Integrated evaluation](material-time/mg-rel-05/runs/NEXT-96/hour1/FINAL.md) records independent distance ordering at g6, conditional memory predictions verified through g9, a new exact genealogy reduction, and a controlled fixed-cut counterexample. The distinct short-return and low-mode tests fail to establish a shared nontrivial clock. The [final raw queue checkpoint](material-time/mg-rel-05/runs/NEXT-96/hour1/QUEUE.md) preserves the remaining H1–H7 work. No blind grammar or physical claim promotion.

[MG5-WINDOW-history-1797797437295720560](material-time/mg-rel-05/window-evidence/history-1797797437295720560.json) history drained audit at 2026-12-20T20:11:15Z, 313 pending. Next stage history.

[MG5-WINDOW-pilot-1797797737187734880](material-time/mg-rel-05/window-evidence/pilot-1797797737187734880.json) pilot drained audit at 2026-12-20T20:18:58Z, 10,510 pending. Next stage mixed.

[MG5-WINDOW-history-1797798434918000476](material-time/mg-rel-05/window-evidence/history-1797798434918000476.json) history drained audit at 2026-12-20T20:27:53Z, 283 pending. Next stage history.

## NEXT-96 cross-programme handoff (2026-12-20)

[Coordinator evidence and routing](https://github.com/clickbytes/clickbytes/blob/92f674c7be9fea52a368b2acd6425d1c0e6a8433/physics/MIDDLEGROUND_NEXT96_HANDOFF.md) links the native intake records, verification, limitations and next proposed discriminating tests. [Machine-readable evidence receipt](https://github.com/clickbytes/clickbytes/blob/92f674c7be9fea52a368b2acd6425d1c0e6a8433/physics/MIDDLEGROUND_NEXT96_SOURCE.json) pins the source files.

### 2026-12-20 · Which histories retain the distance ordering?

[MG5-NEXT96-SIZE-TRANSFER](material-time/mg-rel-05/deduction/size-transfer/README.md) matches the 128 published paired histories across g5 and g6. Ten change strict-order status. A prospective predictor now has a same-history persistence benchmark and a separate adverse-case diagnostic. This reanalysis uses the existing A4r2 evidence.

[MG5-WINDOW-pilot-1797798998803157709](material-time/mg-rel-05/window-evidence/pilot-1797798998803157709.json) pilot drained audit at 2026-12-20T20:39:55Z, 10,211 pending. Next stage mixed.

### NEXT-96 decision experiments (20 December 2026)

- [G — untreated geometry forecasts](material-time/mg-rel-05/deduction/next-decision-G/README.md). Negative result for the cut library on adverse g6 edits, independently checked on the archived small graphs.
- [M — passive structural memory transfer](material-time/mg-rel-05/deduction/next-decision-M/README.md). New matched starts at g9 and fixed archived-start g10–12 checks. Nineteen of 24 simultaneous intervals meet the planned precision margin.
- [Q — adverse-event occurrence planning](material-time/mg-rel-05/deduction/next-decision-Q/README.md). Sample-coverage requirements for a future adverse-edit forecast; continuous prediction error and occurrence uncertainty remain separate.
- [M-active — exact forced mean law and coupling counterexamples](material-time/mg-rel-05/deduction/next-decision-M-active/README.md). Active topology contributes a weighted mean source, with an analytic zero-mean control for symmetric doubly stochastic copying.
- [Q — concurrent queue observation](material-time/mg-rel-05/deduction/next-decision-Q/OPERATIONAL.md). Closed-window summaries during the coordinated experiments.
- [N01/D01/D02 — gap audit, propagation measurements and source stratification](material-time/mg-rel-05/deduction/next-decision-N/README.md). Independent grounded gap reference on small controls, reproduced omitted-mode/index failures, identified probability-radius and wave synchronization issues, and quantified conditional source-stratification variance gains.
- [G-prefix — passive inherited cut invariant and later untouched volume](material-time/mg-rel-05/deduction/next-decision-G-prefix/README.md). Later untouched degree masses partly improve the competing-cut forecasts, but do not recover the observed reversals.
- [D01-R1 — corrected propagation and matched timing prototype](material-time/mg-rel-05/deduction/next-decision-N-correction/README.md). Exact controls, legacy parity, measured subroutine acceleration and a versioned E7 supplement design.
- [Coordinated NEXT-96 decision readout](material-time/mg-rel-05/deduction/next-decision-Q/READOUT.md). Summary of completed branches, native verification and independent next decisions.

[MG5-WINDOW-history-1797799473824219115](material-time/mg-rel-05/window-evidence/history-1797799473824219115.json) history drained audit at 2026-12-20T20:45:13Z, 251 pending. Next stage history.

[MG5-WINDOW-history-1797800498520460167](material-time/mg-rel-05/window-evidence/history-1797800498520460167.json) history drained audit at 2026-12-20T21:02:13Z, 223 pending. Next stage history.

[MG5-WINDOW-pilot-1797800387504463003](material-time/mg-rel-05/window-evidence/pilot-1797800387504463003.json) pilot drained audit at 2026-12-20T21:03:13Z, 9,889 pending. Next stage mixed.

[MG5-WINDOW-history-1797801666319111061](material-time/mg-rel-05/window-evidence/history-1797801666319111061.json) history drained audit at 2026-12-20T21:21:40Z, 193 pending. Next stage history.

[MG5-WINDOW-pilot-1797801687347921628](material-time/mg-rel-05/window-evidence/pilot-1797801687347921628.json) pilot drained audit at 2026-12-20T21:25:09Z, 9,581 pending. Next stage mixed.

### NEXT-96 second coordinated hour (20 December 2026)

- [Full E1 gate power feasibility](material-time/mg-rel-05/deduction/next-decision-Q-power/README.md). Result-blind synthetic margins expose the missing H2 sample-mean condition and namespace-sensitive power requirements.
- [Exact-path verified archival staging](material-time/mg-rel-05/deduction/next-decision-Q-archive/README.md). Native drained windows, checked indexed blobs and staging recovery.
- [Active-source pilot](material-time/mg-rel-05/deduction/next-decision-M-active-pilot/README.md). Explicit fresh g4/g5 trajectories, martingale residuals, source decomposition and unresolved precision.

[MG5-WINDOW-history-1797802741905048925](material-time/mg-rel-05/window-evidence/history-1797802741905048925.json) history drained audit at 2026-12-20T21:39:49Z, 163 pending. Next stage history.

[MG5-WINDOW-pilot-1797803049290626296](material-time/mg-rel-05/window-evidence/pilot-1797803049290626296.json) pilot drained audit at 2026-12-20T21:47:56Z, 9,412 pending. Next stage mixed.
- [Full nested empirical E1 power simulator](material-time/mg-rel-05/deduction/next-decision-Q-empirical-power/README.md). Whole-block resamples, actual H2 mean and confidence floor, H1 containment and G1 exact marginal gates.
- [Exact composition fluctuation null and interval calibration](material-time/mg-rel-05/deduction/next-decision-Q-urn/README.md). Symmetric-copy second-moment law, generalized urn threshold, paired-root complementarity and synthetic undercoverage checks.
- [One-pass audit/report benchmark](material-time/mg-rel-05/deduction/next-decision-Q-audit/README.md). Exact report parity and scoped read-only timing.
- [G-modes](material-time/mg-rel-05/deduction/next-decision-G-modes/README.md), [G-pole](material-time/mg-rel-05/deduction/next-decision-G-pole/README.md) and [fresh chronological forecasts](material-time/mg-rel-05/deduction/next-decision-G-fresh/README.md). Passive descendant reduction, near-pole failure controls and later untreated-prefix transfer.
- [M-active ordinary source transfer](material-time/mg-rel-05/deduction/next-decision-M-active-transfer/README.md), [targeted pilot](material-time/mg-rel-05/deduction/next-decision-M-active-intervention/README.md), [independent targeted boundary](material-time/mg-rel-05/deduction/next-decision-M-active-boundary/README.md), [coupling theorem](material-time/mg-rel-05/deduction/next-decision-M-active-bound/README.md) and [mismatch telemetry](material-time/mg-rel-05/deduction/next-decision-M-active-mismatch/README.md). Conditional source equivalence has a controlled B/M counterclass while realized geometry is separately unresolved.
- [Verified supplemental E7 CLI](material-time/mg-rel-05/deduction/next-decision-N-supplement/SUPPLEMENT.md), [native benchmark](material-time/mg-rel-05/deduction/next-decision-N-supplement/BENCHMARK.md), [independent numerical gaps](material-time/mg-rel-05/deduction/next-decision-N-supplement/GAP-READOUT.md), [exact selected certificates](material-time/mg-rel-05/deduction/next-decision-N-supplement/CERT-READOUT.md) and [eight actual corrected native observations](material-time/mg-rel-05/deduction/next-decision-N-supplement/CANDIDATE-READOUT.md). Separate provenance and state namespace.

[MG5-WINDOW-history-1797803834861109653](material-time/mg-rel-05/window-evidence/history-1797803834861109653.json) history drained audit at 2026-12-20T21:58:03Z, 133 pending. Next stage history.

[MG5-WINDOW-pilot-1797804450815119753](material-time/mg-rel-05/window-evidence/pilot-1797804450815119753.json) pilot drained audit at 2026-12-20T22:11:13Z, 9,223 pending. Next stage mixed.
- [G-cost](material-time/mg-rel-05/deduction/next-decision-G-cost/README.md). Matched timing and explicit same-size interval-width and sign abstention rules.
- [Fresh g6 targeted active source calibration](material-time/mg-rel-05/deduction/next-decision-M-active-g6/README.md). Positive signed early-source transport through g6, late contribution unresolved.
- [N03-R2 exact index certificates](material-time/mg-rel-05/deduction/next-decision-N-supplement/CERT-R2-READOUT.md). Complete eight-fixture finite dyadic bracket verification.
- [Extended interval calibration and known-model identity rank test](material-time/mg-rel-05/deduction/next-decision-Q-urn/README.md). Independent regime-transfer limits and calibrated model-null diagnostic.
- [Whole-window archived audit parity](material-time/mg-rel-05/deduction/next-decision-Q-audit/README.md). Full verified 8,268-task native snapshot and later archive receipt.

[MG5-WINDOW-history-1797804940734722300](material-time/mg-rel-05/window-evidence/history-1797804940734722300.json) history drained audit at 2026-12-20T22:16:25Z, 103 pending. Next stage history.
- [Second-hour consolidated decision readout](material-time/mg-rel-05/deduction/next-decision-Q-hour2/READOUT.md) · [next run](material-time/mg-rel-05/deduction/next-decision-Q-hour2/NEXT_RUN.md). Source evidence, H1–H7/U0–U4 scope, latest audited native coverage and verified replay receipts.

[MG5-WINDOW-pilot-1797805628747127882](material-time/mg-rel-05/window-evidence/pilot-1797805628747127882.json) pilot drained audit at 2026-12-20T22:31:12Z, 8,838 pending. Next stage mixed.

[MG5-WINDOW-history-1797805945651931762](material-time/mg-rel-05/window-evidence/history-1797805945651931762.json) history drained audit at 2026-12-20T22:33:03Z, 63 pending. Next stage history.

- [Complete E1 pilot and conditional power](material-time/mg-rel-05/deduction/next-decision-Q-e1/README.md) · 20 December 2026. All 832 tasks audited. Matched ordering lowers disturbed F64 by 12.50 and 13.23 percentage points. Shuffle T falls short of the G1 confidence requirement. Priority goes to separating inheritance from neighbour copying. U1 remains inconclusive.

[MG5-WINDOW-history-1797806924285438944](material-time/mg-rel-05/window-evidence/history-1797806924285438944.json) history drained audit at 2026-12-20T22:49:22Z, 18 pending. Next stage history.

[MG5-WINDOW-pilot-1797806814149798629](material-time/mg-rel-05/window-evidence/pilot-1797806814149798629.json) pilot drained audit at 2026-12-20T22:51:00Z, 8,384 pending. Next stage growth.

- [E1 power sensitivity and E4 coverage](material-time/mg-rel-05/deduction/next-decision-Q-design-sensitivity/README.md), 20 December 2026. Nonzero root gaps and uncertain rates substantially change the needed sample size. All 8000 E4 tasks now covered; history 1966/1984. Complete pilot readout follows.

[MG5-WINDOW-history-1797807493741654744](material-time/mg-rel-05/window-evidence/history-1797807493741654744.json) history drained audit at 2026-12-20T22:58:51Z, 0 pending. Next stage done.

- [Completed native MG4 historical campaign](material-time/mg-rel-05/deduction/next-decision-Q-history/README.md), 21 December 2026. All 1,984 depth tasks complete. All branches and four parameter pairs adjudicated, including conditional depth omissions. Original .50/.25 remains the unique three-screen historical candidate. Source evidence and replay preserved.

- [Shared ordering mechanism on 32 fresh histories](material-time/mg-rel-05/deduction/next-decision-M-shuffle/README.md) · [genealogy audit](material-time/mg-rel-05/deduction/next-decision-M-shuffle-ancestry/README.md) · [exact identity null](material-time/mg-rel-05/deduction/next-decision-M-identity-ancestry-null/README.md). Identity, balanced and candidate have equivalent own-shuffle F64 benefits at g6 under the frozen ±.02 margin, including age-matched controls. Further sign and scale transfer open.
- [Complete E4 map and joint finite identity null](material-time/mg-rel-05/deduction/next-decision-E4-joint-null/FULL-READOUT.md). All 125 cells. Positive and negative ordering effects separate by parameter regime, with selected endpoints requiring independent confirmation. Exact joint model fidelity verified; no geometric-criticality promotion.

- [Exploratory E4 flip-rate collapse](material-time/mg-rel-05/deduction/next-decision-Q-rate/README.md). Effective flip rate explains much of the finite F64 pattern; 89 same-rate pairs with maximum mean difference .013724, two descriptive residual contrasts. Independent equal-rate transfer remains prospective.

- [First full grammar B corrected probe](material-time/mg-rel-05/deduction/next-dynamics-full-g7/FIRST-READOUT.md) · [cache and certified gap](material-time/mg-rel-05/deduction/next-dynamics-full-g7/CACHE-GAP-READOUT.md). g7 original failed-gap workload 400s, corrected 106s, bounded-cache 33s. Exact legacy compatible core/summary fields on one fresh fixture. Broader release mapping and benchmark underway.

[MG5-WINDOW-pilot-1797808039884267402](material-time/mg-rel-05/window-evidence/pilot-1797808039884267402.json) pilot drained audit at 2026-12-20T23:11:00Z, 8,348 pending. Next stage growth.

- [Verified native growth manager handoff](material-time/mg-rel-05/deduction/next-decision-Q-manager/README.md) · 9332 checked and four byte-identical report objects, three growth workers, held before legacy probes pending corrected release.
- [Independent E4 sign-reversal transfer](material-time/mg-rel-05/deduction/next-decision-E4-sign-transfer/README.md). 32 new g6 pairs and fixed first-eight g7 transfer, both selected extrema and reference retain direction. General always-positive ordering effect contradicted in tested range.

[MG5-WINDOW-pilot-1797808529513432316](material-time/mg-rel-05/window-evidence/pilot-1797808529513432316.json) pilot drained audit at 2026-12-20T23:17:30Z, 8,348 pending. Next stage growth.

- [Independent equal-flip-rate mechanism transfer](material-time/mg-rel-05/deduction/next-decision-Q-equal-flip/README.md). Two selected same-rate pairs, 32/32 fresh g6 blocks, all exact/age root and pooled contrasts within ±.02 (within ±.01 descriptively). This supports an approximate f-only ordering-benefit description in the tested ordinary range.

- [E5 chronological local A/B transfer](material-time/mg-rel-05/deduction/next-decision-E5-impulse/README.md) and [exact synchronous global counterexample](material-time/mg-rel-05/deduction/next-decision-E5-synchronous/README.md). Local ds/dw finite transfer promising, dH unresolved. Exact distinct global exponents in matched synchronous type words.
- [Nested size ordering validation and spectral projector checks](material-time/mg-rel-05/deduction/next-decision-M-shuffle/README.md). Fixed g7 first eight and g6 rank first four retain ordinary mechanism pattern.
- [R3 actual full-probe executor](material-time/mg-rel-05/deduction/next-dynamics-full-g7/EXECUTOR-READOUT.md) and [variant growth recovery](material-time/mg-rel-05/deduction/next-decision-Q-variant-growth/README.md). Actual 16 corrected native inputs verified and next 384 disjoint tasks running. Variant graph source completion bug independently repaired in copies before live recovery.

- [Actual variant recovery checkpoint](material-time/mg-rel-05/deduction/next-decision-Q-variant-growth/README.md). 44 original failed and 605 dependency blocked states archived at closed fault; first three native tasks repaired, real trap measurements added and all prior graph artifact hashes unchanged.

- [Independent identity exchangeability and persistence/parity sign calibration](material-time/mg-rel-05/deduction/next-decision-M-identity-ancestry-null/TARGET-RESULTS.md). 32 fresh paired histories all complete. At flip probability .5 F64 own-shuffle differences satisfy the registered null margin, at f=1 parity gives a negative benefit and f=.07 persistent inheritance gives a positive benefit. Tiny sign counterexamples and scope retained.

- [Independent variant verifier review](material-time/mg-rel-05/deduction/next-decision-Q-variant-review/README.md). 9,118 exact tiny states, original actual triangle failure replay and retained all prior data; both corrections versioned.
- [Rare-case prospective analysis](material-time/mg-rel-05/deduction/next-decision-G-rare/README.md). 128 prospective predictions, 17 targeted pairs, continuous g5 quadratic improvement; sign classification poor precision and wide sensitivity uncertainty.
- [400 actual corrected native probes](material-time/mg-rel-05/deduction/next-dynamics-full-g7/NATIVE-400-READOUT.md). All g3/g4 numerical index brackets and corrected E7 computed, 200 paired source sets, no duplicates or original state changes. Further g5/g6 and large-domain qualification underway.

- [Corrected g5/g6 safety sample](material-time/mg-rel-05/deduction/next-dynamics-full-g7/EXECUTOR-READOUT.md): 32/32 independently audited numerical gap and corrected dynamics outputs, 16 paired source contexts, original native probe state unchanged.

- [First recovery drain and second validator handoff](material-time/mg-rel-05/deduction/next-decision-Q-variant-growth/README.md). Original 44/44 failed tasks recovered with all prior artifact hashes unchanged; three separately diagnosed triangle shuffles and 30 dependent states captured and second wrapper started.

[21 December 2026 · Recovery and R4 checkpoint](material-time/mg-rel-05/deduction/DRAIN-R4.md) records 9,450 completed pilot tasks, all 47 failures recovered, 832 separate corrected probes and a 24-case numerical calibration. Local geometric universality remains unresolved. The proposed next test checks the faster gap calculation on a different history.

[31 December 2026 · MG5 offline pilot review](material-time/mg-rel-05/deduction/h202-gap-review/README.md) found the four registered volume radii in 0/64 g6 and 64/64 g7 candidate snapshots across h201–208 by counting every source. The native sample disagreed in 3/128 cases. On h202 all eight g7 fast and reference numerical gap brackets overlapped. H4 remains unresolved. Native tasks, production routes and withheld pools are unchanged.

## MIDDLEGROUND III · 31 December 2026

[Which measurements can separate the models?](material-time/mg3-20261231/README.md) A common phase correction can pass every internal comparison at shared velocity while changing momentum. [Two independently matched gaps](material-time/mg3-20261231/STABILITY.md) fix the individual dispersion curves under calibrated convexity and coverage assumptions. [Finite nets](material-time/mg3-20261231/GRADIENT.md) leave a quantifiable ambiguity. The [muon count audit](material-time/mg3-20261231/SURVIVAL.md) separates a shared gain from site-specific transfer. [Correlated readout](material-time/mg3-20261231/TRANSFER.md) shows why repeats cannot identify a bias with the signal's exact signature. A [local spatial rule](material-time/mg3-20261231/WALK.md) yields equal limiting speeds under explicit symmetry assumptions. No physical deviation or general derivation of Lorentz invariance was established.
