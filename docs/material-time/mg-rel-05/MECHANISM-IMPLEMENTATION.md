# E1–E3 implementation and exact local controls

This note documents the code interfaces and analytical controls provided for the MG-REL-05 campaign. It uses the original [MG4 grammar](../relational_growth_grammar.py), [historical runner](../mg-rel-04/successor.py), [mechanism review](../mg-rel-04/MECHANISM-REVIEW.md) and [native A4 gate](../mg-rel-04/depth.py). Pilot, confirmation and final task selection and power criteria are frozen separately by the campaign protocol. At implementation checkpoint no fresh scientific graphs or diagnostic solves were launched.

## E1 replicated rule and task interface

`mechanisms.Task` accepts a JSON object such as the E1 candidate below. For E2, `a` and `b` can be 12.5 and 37.5. Input probabilities are percentages recorded exactly at basis-point resolution. The canonical ID encodes five-digit basis-point integers, enabling stable paths for fractional settings. All seed words are integers.

```json
{"family":50,"history":201,"root":0,"q":50,"a":25,"b":25,"kernel":"candidate","match_kernel":null,"grammar":"TD"}
```

- Families 50/51/52 use master entropy 20261222 and reserved history IDs 201–208/301–399/401–499. The pilot, confirmation and final planned subsets are selected by the protocol.
- Kernel names `candidate`, `balanced`, `identity`, `plus`, `minus`, `zero`, `pure_t`, `pure_d`, `shuffle`, `age_shuffle`. The latter two name their stochastic origin using `match_kernel`. Pure references use their corresponding root tag. The same symmetric parameter baseline can be shared across E1/E2 comparisons and does not constitute a second independent history.
- Growth streams use SeedSequence([20261222,family,history,stream]). Stream 0 selects edge index, 1 supplies two branch draws, 2 the neighbor draw, 3 the acceptance draw, 4 ordinary shuffle, and 5 age-conditioned shuffle. These draws are common within a paired history by design. Diagnostic seeds append the integer parameter/root model word `10000000 + 2*((10001*q_bp+a_bp)*10001+b_bp)+root` and grammar word (TD=0, A/B/C=1/2/3). Perturbations use stream 10+g, native geometry routines their existing stream IDs, and random graph matching stream 400+g. Random spectral diagnostics use the extra model offset 10^13, outside the regular model range.
- The source edge list retains its oriented insertion order and swap-last deletion. The candidate/balanced/identity draws and choices agree pathwise with MG4 at a=b=.25 for identical RNG streams in tiny checks. The new implementation tracks exact reciprocal-degree flux units using the common denominator 12.

Python entry points are `runner.run_task(task,gmax=7,metrics="cheap",grammar=mechanisms.TD)`, `runner.complete(task,gmax,metrics)`, `runner.task_folder(task)`. The equivalent single-task CLI is

```sh
ulimit -v 3145728
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python runner.py --task-json TASK.json --gmax 7 --metrics cheap
python runner.py --task-json TASK.json --gmax 7 --metrics cheap --status
```

`growth` metrics write deterministic growth rows, exact sequence manifests at each checkpoint, composition, local flux, age and drift records. `cheap` additionally writes native A1 geometry, 2% then 10% degree-preserving disturbance, source snapshot hashes and g6/g7 bridge audits. Source checkpoints are reconstructed and verified on resume. Matched branches require their origin sequence manifest at the requested gmax. Growth-only outputs can subsequently supply cheap diagnostics from exact reconstructed state. All task scheduling is external so the three-process campaign cap can include legacy work and independent audit.

`diagnostics.planned_cells(tasks)` enumerates the fixed E1 full-stage cells independent of observed cheap pass. `diagnostics.run_depth_cell(task,g,tag,kind)` executes one g6/g7 A4 cell and checkpoints it. `diagnostics.cheap_gate(task)`, `diagnostics.full_gate(task,pure_t=None)` reproduce the native cheap/full gate. The source pure T comparator shares the same family/history/grammar. The plan includes two states and degree-matched random spectrum, complete rank-8/16 projectors and pure T baseline. The status distinguishes pending, blocked source, computed and unverified ranks. E1's eight-history pilot has 80 branch histories and 752 fixed depth cells, including 32 pure T cells. Commands for individual cells and gate review are

```sh
python diagnostics.py --task-json TASK.json --generation 7 --tag base --kind spectrum
python diagnostics.py --task-json TASK.json --gate
```

Alternative grammar definitions use an explicit JSON object with `name`, `zero`, `one` edge arrays and `--grammar-json path`. IDs A/B/C are reserved. Each patch is validated as a connected six-edge graph with degree-one terminals, two degree-two and two degree-three internal vertices, and degree-three terminal neighbors. This preserves the algebra below. An alternate edge selection generator can be injected into `runner.growth`; the standardized production task uses uniform asynchronous selection and a single root edge. Alternate initial states and production schedules require a separately defined runner. Dynamic growth-only targets extend to g8/g9 via N=2+4(6^g−1)/5. Their feasibility under the inherited 3 GiB cap must be established through the campaign's benchmark gate before execution. Cheap/full diagnostics currently use g3–g7 and g6/g7 respectively.

## E2 exact asymmetric conditional drift

Let A be the tag on the selected parent edge, B the birth tag, x=M⁻¹Σ_e a_e, q the inheritance probability, a the conditional T→D flip probability and b the conditional D→T probability. Reject inheritance, flip according to A, otherwise copy by the selected kernel K. Define

\[
U=M^{-1}\sum_{a_e=0}(Ka)_e,\qquad V=M^{-1}\sum_{a_e=1}[1-(Ka)_e].
\]

The expected innovation term is I=a(1−x)−bx. Copy drift is parent-dependent because the probability of reaching the copy branch itself depends on A.

\[
C=(1-a)U-(1-b)V
=\left(1-\frac{a+b}{2}\right)(U-V)+\frac{b-a}{2}(U+V).
\]

Each event removes one tag A and creates six tags B, giving the exact conditional mean

\[
\mathbb E[\Delta x\mid G,a_e]=\frac{6(1-q)}{M+5}\big[I+C\big].
\]

For candidate, U−V is the unbalanced graph-dependent δ. For balanced and K0, U=V by symmetry. Asymmetric flip gating still contributes (b−a)U to their copy drift. For identity U=V=0. Thus the balanced kernel's symmetric-flip composition null does not extend unchanged to unequal a,b. The exact identity recurrence has fixed point x*=a/(a+b) when a+b>0 and expectation

\[
\mathbb E[x_t]-x_*=(x_0-x_*)\prod_{j=0}^{t-1}\left(1-\frac{6(1-q)(a+b)}{6+5j}\right).
\]

The identity limit is determined by the externally configured mutation ratio, with algebraic root forgetting for q<1. At a+b=0 the pure-root histories in all copy rules remain absorbing. When a=0, T-root is absorbing; when b=0, D-root is absorbing. Opposite roots can move away from their initial pure state. The conditional drift records separately store innovation, normalized copy and asymmetric copy gating, with the realized-minus-conditional expectation residual retained. The imposed flip ratio provides an attraction mechanism and must remain distinct from independently demonstrated graph-driven composition selection.

## E3 replay, sign reversal and age-conditioned shuffling

`replay.archive_jobs()` returns the 204 immutable earlier MG4 branch histories. `replay.replay_archive_task(name)` reads the source sequence and exact historical edge RNG family, reconstructs the graph and verifies the graph hash, D counts, δ and original cumulative candidate interface drift for all five sizes. It writes one atomic JSON at `historical-replay/NAME.json`. The source is commit `0e597aaafa02b561f5b089a44cd11fc94134200a`, [artifact manifest](../mg-rel-04/artifact-manifest.json) SHA256 `51779f123f9ffb015e9769ad4f303a6e2d63a99c47dd8b0205a8ed93b799b4b9`. Individual archive row and sequence hashes are checked against it. No new stochastic replacement choice occurs. The CLI `python replay.py --list` enumerates jobs, `python replay.py --archive NAME` runs one replay and `python replay.py --status` reports completion.

The tracked graph accumulates directional interface masses exactly in integer units. At checkpoints an independent star-based enumeration reconstructs unlike-tag and qualifying degree-asymmetric pair counts and verifies the vertex birth-tag formula, interior positive P, negative magnitude Q and signed degree-one boundary contribution. It reports (P+Q)/M, |P−Q|/(P+Q) with `null` for undefined denominator, degree and log-age class counts/signed masses, degree-weighted tag totals and δ=(P−Q+boundary)/M. Cumulative exposure integrates each normalized structural term with weight 6/(M+5) before each growth event. For original symmetric candidate history, multiplication by (1−q)(1−ε) gives its original recorded copy drift. These measures distinguish small qualifying interface mass from cancellation between opposite-sign masses.

With off-diagonal K+_ef=c/k_e, K−_ef=c/k_f, K0 midpoint and c=.25, row self-loops fill the remaining mass. Uniform selection of adjacent edge followed by acceptance c, c k_e/k_f, or c(1+k_e/k_f)/2 implements the kernels. The degree cap k_e≤4 makes each acceptance valid. K+ and K− exchange directional cross-interface masses up to factor c; K0 makes them identical. Hence their copy-kernel conditional δ values are +cδ, −cδ and 0, and their mean off-diagonal transition rates on the same connected nontrivial graph are exactly c. The per-edge move probabilities can still differ. The frozen-graph intervention record reports U,V,δ and full conditional mean drift for each kernel given the current labels. The evolving branch comparisons use fresh matched histories and can develop different graphs.

Ordinary sequence controls permute within the existing chronological size blocks. Age-conditioned controls further partition each block by floor(log2(parent edge age)) and preserve the exact D/T event counts in every stratum. Parent age is the selected event index minus the edge's birth event, with age≥1. Because the uniform index selection, swap-last removal and six-child insertion schedule are type-independent, the entire age sequence can be computed without graph assembly. Independent stream 5 permutes strata in increasing numeric age-bin order, and stream 4 permutes ordinary blocks. Provenance records the origin sequence SHA256, each stratum's exact count, D count and number of changed events. A weakly permutable age stratum remains part of the denominator and is visible in those displacement counts.

## Small-case checks and expected cost

`test_mechanisms.py` exhaustively evaluates 49,282 binary label configurations across the root, both one-step gadgets and all 24 two-step edge/type choices. It checks all six kernels and eight asymmetric-flip settings, totaling 2,365,536 conditional drift cases, row stochasticity, symmetry, sign reversal and equal global off-diagonal probability. Additional tiny check cases establish exact MG4 microscopic path compatibility, absorbing control behavior, identity root complement, stage/age-matched sequences, fractional parameters, seed namespaces, alternative grammar invariants and degree-weighted accounting. `test_diagnostics.py` verifies the 752 fixed E1 pilot cells and compares the gate outputs to archived native A4 records using a read-only adapter. These tests run without new scientific measurements.

Prior MG4 g7 cheap branches cost about 16–17 CPU seconds per worker at three-worker concurrency, with a higher expected cost here for exact flux and age tracking. An initial E1 pilot estimate is 8–12 minutes on three workers for cheap histories, followed by roughly five to six hours if every fixed native depth cell is completed at observed A4 timing. E2/E3 growth-only and deterministic replay costs remain estimates until actual frozen pilot benchmarks are obtained. No claim is made that Python object-heavy g8/g9 growth fits the cap. The campaign scheduler owns workload release, checkpoint cadence, resumption and shared worker limits.
