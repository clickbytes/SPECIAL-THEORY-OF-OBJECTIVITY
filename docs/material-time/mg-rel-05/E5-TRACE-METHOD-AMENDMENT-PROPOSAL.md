# Proposed E5 trace-return method amendment

**Status: result-blind proposal only. No new real-data jobs are authorized or run by this document.** This proposal preserves every existing E5 output and does not change the frozen release, primary walk estimator, thresholds, or confirmatory criteria. Any future trace result must be an append-only auxiliary diagnostic with its own code/data hashes.

## Purpose and scope

The synthetic trace studies establish that sparse Rademacher probes can estimate source-uniform return and degree-stationary-weighted return with low error on several finite references. They do not establish the performance of this estimator on MG5 graphs, nor do they replace source-uniform MSD or volume. The trace method is proposed only as an auxiliary return diagnostic to assess estimator precision and finite-window sensitivity.

Two scopes must remain disjoint:

1. **Scratch calibration (synthetic only):** analytic cycles and tori, the exact binary-tree orbit reference, small irregular exact-diagonal controls, and a synthetic hierarchy spanning the release’s size range. These outputs live under a new `e5-trace-scratch-*` namespace. They must not be written into pilot row directories or merged into historical tables.
2. **Family50 auxiliary readout (conditional, not approved):** after explicit amendment approval, use only a frozen manifest of already verified family50 A/B training-rule graph snapshots. Exclude grammar C while it is protocol-blind, and exclude family51/52 entirely. Do not rerun growth, inspect unverified states, or replace the existing source-walk outputs. Write new sidecar analysis artifacts only.

The proposed family50 manifest is restricted to records already admitted by the frozen family50 release and exact E5 conditions designated training before the new analysis. The current metadata-only projection identifies 160 rows in the narrow core cell: TD/B, q=50, epsilon=25, candidate, uniform-edge/single-edge, base tag, histories 201–208, roots 0/1, and g3–g7. The task ledger’s `TD` label is the verified protocol-A alias (the generator is `m.TD`). A manifest hash and explicit task IDs must be frozen before reading any trace output. If that manifest cannot be created without exposing blind C or depending on incomplete rows, the family50 phase is blocked.

## Estimator and fixed numerical settings

For `S=D^-1/2 A D^-1/2`, estimate uniform-source return as `trace(S^t)/N` with Rademacher probes `zᵀS^t z/N`. Separately estimate stationary-weighted return as `zᵀdiag(pi)S^t z`, `pi_i=d_i/(2M)`. Use the same probe vectors for both quantities and retain both outputs; do not merge them into one curve.

- Primary count: **128 independent Rademacher probes per graph snapshot**.
- Sensitivity: report the nested first-32-probe estimate from those same vectors. Do not adapt the count after seeing a graph’s error or outcome.
- Probe stream: derive deterministically from the frozen canonical row key, an amendment-specific seed namespace, and a fixed stream index. Store the exact entropy words, generator, and probe-order hash.
- Time mask: use only the already fixed E5 spectral times and the corresponding protocol mask for each source measure. Do not expand windows to obtain four points. Uniform and stationary masks may differ; record each mask and point count.
- Return and curve uncertainty: bootstrap probe vectors within each fixed graph for conditional Monte Carlo intervals and relative curve RMSE. For `ds`, report both the conditional interval under the full-128 protocol mask and a mask-reselected interval that reapplies `t≥8` and `P≥10/N` in each probe bootstrap draw; count unresolved draws instead of dropping them silently. Separately bootstrap **whole histories** for any aggregate across growth histories, carrying both roots and paired rules together. Report these as nested uncertainty sources; probe resampling is not a substitute for history resampling.
- Record exact finite-window slope and continuum target separately. For cycles/torus validation, the fraction within 5% of the continuum dimension and the fraction within 5% of the exact finite-window slope must have distinct names. Do not call either fraction a calibrated exponent-equivalence test.

No graph-level criterion will be based on probe bootstrap alone. A curve with fewer than four valid points, an undefined slope, or no common transformed-x interval is `UNRESOLVED` and remains in its denominator.

## Independent validation gate

Before a family50 manifest can be analyzed, a second implementation/validator, not importing the estimator’s trace routine, must check:

- Exact diagonal transition references for small regular and irregular graphs.
- Analytic or independent exact references for a cycle and square torus at the production time mask.
- Orbit-weighted exact return for a branching-tree control.
- Both uniform and stationary-weighted formulas on the irregular control.
- Unbiasedness across independent seed streams and the 32-probe subset versus 128-probe primary output.
- Fixed-window ds and curve RMSE, with short-window and saturation failures retained.

Pass criteria are to be frozen before scratch execution: finite values; correct source weighting; maximum absolute return bias below the declared scratch tolerance on the exact mask; and a stated upper limit on the 95% probe-bootstrap interval width. Failure means the trace estimator remains an unresolved auxiliary method. These are calibration tolerances, not revised E5 scientific margins.

## 5% exponent and 10% curve margins

Existing synthetic work shows that the 10% curve boundary can straddle the bootstrap interval under modest noise, and the 5% exponent boundary can be biased by finite-window fitting. Therefore:

- Keep 5% exponent and 10% curve thresholds unchanged.
- A confidence interval wholly inside the relevant equivalence band may be labeled descriptively within margin only when common-window and estimator validation gates pass.
- A confidence interval wholly outside the band may be labeled descriptively outside margin.
- Any interval crossing a boundary, short fixed window, no-overlap case, unresolved exponent, or model ambiguity is **INCONCLUSIVE**. Do not raise probe count, change beta grid, widen margins, or alter windows after seeing these outcomes.
- Report exact finite-window and continuum-target comparisons separately. Trace-derived ds supplements, but does not silently replace, the original estimator’s ds or the independent history-level uncertainty.
- No equivalence/pass claim follows from a point estimate alone or from a large number of probe resamples on the same small set of histories.

## Proposed budget and stop rule

One snapshot at 128 probes and maximum time 512 requires at most `128 × 512 = 65,536` sparse matvec steps, plus construction of one sparse operator. Memory should remain `O(N+M+P×T)`; dense `N×N` matrices are prohibited outside the tiny exact validation controls.

Before any real run, enumerate the eligible manifest without reading trace outcomes and calculate:

`matvec_budget = eligible_snapshot_count × 65,536`

Proposed real-phase caps: **160 snapshots**, **10,485,760 sparse matvec steps**, one BLAS thread, and **4 CPU-hours total** under a **3 GiB worker memory cap**. This cap matches the current frozen narrow core scope exactly. Use one primary seed stream per snapshot and the nested 32-probe sensitivity; no second real-data seed is budgeted. If the frozen manifest differs from 160 rows or a measured scratch calibration projects more than four CPU-hours, do not truncate selectively or continue automatically; issue a budget amendment for approval. Scratch graphs have a separate cap: 12 fixtures, 128 probes each, one primary plus one independent validation stream; all scratch time is charged separately and never counted as family50 work.

The earlier 192-row projection through g8 is superseded by the 160-row g3–g7 scope below. No g8/g9 expectation is frozen.

## Frozen-scope clarification and worker requirements

The exact proposed family50 row selection is the historical core cell: `family=50`, `q=50`, `epsilon=25`, `kernel=candidate`, `schedule=uniform_edge`, `initial_graph=single_edge`, `tag=base`, protocol grammars A/B (ledger labels TD/B, with TD=A verified), histories 201–208, roots 0/1, generations 3–7. This yields exactly `2 × 8 × 2 × 5 = 160` expected rows. The earlier 192-row projection through g8 is superseded; no g8/g9 expectation is frozen. A real manifest must enumerate all 160 from the frozen source, hash each native snapshot and source row, and fail closed on missing, duplicate, wrong-stratum, or unverified entries. It is an auxiliary method check for this core cell only and cannot generalize to other schedules or initial graphs. The other five released schedule×initial cells are outside this proposal.

Seed derivation must be domain separated. Derive a Rademacher stream from a versioned literal domain plus canonical task/generation/tag key; record seed entropy words, row-major probe order, SHA-256 of all 128 ordered vectors, and SHA-256 of the nested first-32 prefix. Derive the paired probe-bootstrap stream from a distinct domain literal. The first-32 result must be byte-identical to the 128-probe prefix, not a separately generated stream.

For scratch exact-reference gates, require at every common fixed-mask time a source-weighted mean return relative error no greater than 5%; require finite-window `ds` point-estimate relative bias no greater than 5% and full 95% probe-bootstrap interval width no greater than 10% of the exact finite-window slope. Apply those checks independently to uniform and stationary weighting. These are method-gate limits, not scientific equivalence margins. If either source measure fails, or fewer than four fixed points remain, stop and mark the estimator unresolved; do not increase the count. Also report continuum target fractions separately, without substituting continuum values for finite-window references.

Every graph’s uniform/stationary bootstrap uses the same resampled probe indices and reports the paired `ds_stationary - ds_uniform` interval. The worker reports within-graph probe uncertainty only. Any aggregate family50 interval must separately resample whole history blocks, carrying both roots and paired A/B rows together; it must not treat probe vectors or graph snapshots as independent histories.

The manifest pins Python, NumPy/SciPy versions, NumPy build-configuration hash, and BLAS/OpenMP thread environment. The synthetic worker revalidates the manifest checksum, row checksum, snapshot file hash, ordered-edge hash, canonical undirected graph hash, fixed mask/times, seed words, numerical environment, and worker-code hash on retry. It reports both fixed-mask conditional `ds` intervals and per-bootstrap mask-reselected intervals, retaining unresolved draws. It refuses incomplete manifests outside explicit synthetic-test mode. Outputs are single-file atomic replacements with payload checksums; a corrupt existing output or provenance mismatch blocks retry rather than being overwritten. Each row preflight records `128 × max_time` sparse matvecs, estimated edge visits, and raw curve bytes before work begins. This synthetic worker does not validate native task release/state/metadata provenance, so it cannot produce or run the real manifest.

## Approval and freeze requirements

No real family50 trace analysis starts until the following are reviewed and frozen in a numbered amendment:

1. The explicit family50 task/snapshot manifest hash, source release ID, native graph and metadata hashes, and blind-family exclusion check.
2. The exact estimator code hash and independent validator hash.
3. Probe count, seed derivation, stream ordering, fixed masks, aggregation, bootstrap unit, and failure labels described above.
4. Scratch results, numerical bias/resolution report, measured time/RSS, independent validation sign-off, and the row-by-row budget.
5. A separately implemented release/state/metadata adapter and independent validator, plus measured row-level cost and resource-wrapper enforcement for the exact 160-row manifest.
6. The rule that trace artifacts are auxiliary, append-only, and cannot alter existing pilot outputs or confirmatory criteria.

Approval must precede the family50 trace computation. It does not authorize family51/52, C unblinding, new growth jobs, confirmation, or changes to the frozen release. This draft itself is not approval.

## Remaining E5 analysis blockers before confirmatory design

- The transformed FSS method is calibrated only on synthetic power curves; finite saturation/noise checks show the 10% boundary can be inconclusive and expose a low-noise null `ds` bias.
- The fixed beta-grid correction and common-versus-separate exponent model need independent result-blind checks on misspecified and small-world cases with familywise error behavior, not only point RMSE.
- Whole-history bootstrap with training refits is computationally feasible after optimization, but the synthetic eight-history block count does not establish confirmatory precision. A power design must include model selection, missing windows, roots/rules pairing, and simultaneous intervals.
- Per-record transformed-x support counts and unresolved status reporting must be carried into the real adapter; no single-reference case should become a pass.
- The metadata-only ledger count is 160 for the narrow core cell, but actual native states, graph/metadata hashes, completion status, size/domain overlap, and total verified-row resource cost have not been audited for this proposal.
- The trace estimator’s independent irregular-graph validation and actual-window resolution remain necessary. Probe uncertainty and between-history uncertainty must be separated.
- Grammar C is blind by protocol; no E5 result comparison involving C may be performed until its prediction and unblinding gate are frozen.
- No confirmatory design should be finalized from these synthetic checks alone. The prospective design must set familywise error/power, sample size, model candidate set, and unresolved handling before any confirmation or blind outcomes are opened.
