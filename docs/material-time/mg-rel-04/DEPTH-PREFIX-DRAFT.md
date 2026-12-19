# MG4 exact-prefix depth continuation draft

**Status (2026-12-19): proposed numerical continuation, unvalidated on MG4.** Original `depth.py` remains the frozen numerical and scientific reference. This supplement requires separate depth funding and explicit coordinator adoption before execution. Static checks do not constitute scientific measurements or validation.

## Exact-prefix route and predeclared transfer validation

Reuse the accepted MG3 exact NumPy/SciPy FP64 recurrence from `../mg-rel-03/optimization/exact_prefix.py` and its nested driver. MG3 validated four archived graphs with zero differences in stored spectra ([evidence](../mg-rel-03/optimization/README.md)). MG4 changes the seed family and model words. The wrapper restores MG3 import-time globals, then invokes `successor.configure()` in the actual worker. An independent seed-word check uses `SeedSequence([20261221,8,121,stream,model])` for both roots, pure references, and the random-control namespace (local model +1000000). The original depth job retains all graph, snapshot, degree, zero-mode, random-control and atomic-write checks. No C shared library is loaded by the prefix candidate.

After all 204 cheap extension histories and audits complete, obtain the full native `depth.plan()`. Select the first eligible **local** g6 base spectrum in the funded scope, retaining the native relative order. In the full scope this is the first local g6 base spectrum of the full plan. This deterministic validation cell is predeclared regardless of any measured spectral outcome. If no local branch qualifies, the transfer validation remains unperformed. Compute both original and prefix spectra on the identical verified Laplacian and original RNG namespace. Require exact equality of the serialized numerical payload, including every stage, order, lower/higher and split estimates, all uncertainties, four masks, and plateau values. An existing reference result must also compare exactly. This is stronger than the MG3 1e-7 acceptance threshold. Persist the original depth result through the original job, with a separate validation artifact containing task, seed words, source hashes, graph and snapshot hashes, canonical numerical payload hashes, wall times and stage counts. Save both payloads if a mismatch occurs. A failed or missing validation leaves the original solver available. Any change in source hashes, the cheap summary, the independent extension audit or the original validation result invalidates adoption. The launcher checks complete extension audit provenance before validating or running.

```sh
ulimit -v 3145728
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python depth_prefix.py static
sha256sum -c SOURCE-MANIFEST.sha256
python depth_prefix.py plan
# Only after separately funded depth validation is authorized:
python depth_prefix.py validate
# Only after successful transfer validation and adoption:
python depth_prefix.py run --scope full --workers 3 --budget 540
```

All processing is single-thread CPU FP64, with at most three workers total and the inherited 3 GiB virtual-memory ceiling. The launcher retains admission budget semantics and does not interrupt an admitted cell. The full status uses `depth.summary` over all eligible tasks. Projector tasks use the original entry point.

## Separately funded joint diagnostic scope (proposed scheduling amendment)

Full depth remains separately budgeted. After the cheap extension, prioritize the first pair in frozen parameter order meeting all of the existing cheap screens simultaneously:

- Candidate and matched shuffle each have at least four of six cheap-passing histories in each root class.
- The complete paired 95% bootstrap intervals for both active and cumulative D-share differences between candidate roots at g7 lie within ±.10.
- In each root class the g7 10%-perturbed matched F64 benefit, shuffle minus candidate, has six paired histories, mean ≥+.10 and a positive lower 95% interval endpoint.

This amendment was designed after observing cheap results and is a transparent result-informed prioritization of the already predeclared diagnostic criteria. All four original pairs remain eligible for their full frozen depth plan. The joint rule selects no replacement seeds or thresholds. In a tie, frozen parameter order determines which eligible pair is funded first. If no pair meets the joint rule, the focused scope is empty.

The observed cheap summary SHA256 is `30a97421fbd723876acb015f76d0f29dffbac85816387a6edde02dbe11a1d3a7`. It selects only q=.50, ε=.25. The two higher-inheritance pairs fail the root-equivalence screen; q=.25, ε=.50 passes root-equivalence but fails the .10 F64 magnitude requirement in both roots. For q=.50, ε=.25 the matched mean F64 benefits are .127392 and .131020, with lower interval bounds .117985 and .125477 in roots T and D respectively. The candidate's active and cumulative root-gap intervals meet the frozen equivalence screen. These cheap diagnostics prioritize a deeper test without establishing G1 or ordering advantage.

The selected scope includes all 24 cheaply eligible candidate and shuffle branch histories (both roots, six histories each), both sizes, base/10%/degree-match spectra, base/10% projectors, all shared pure T references and eligible pure D references. Native relative ordering is retained. The plan has 324 pending cells out of 1,984 total eligible cells: 120 candidate, 120 shuffle, 24 pure T and 60 pure D. At each of g6 and g7 there are 96 spectra and 66 projector tasks. This leaves 1,660 other eligible cells pending. The first transfer-validation cell in this scope is q=.50 ε=.25 root T history 121 candidate g6 base spectrum.

The frozen representative cost estimate (g6 spectrum 20 s, g7 spectrum 209 s, g6 projector 3 s, g7 projector 30 s) implies 24,162 CPU seconds, about 2.24 hours on three workers, excluding additional setup, admission and validation overhead. Contextual exact-prefix costs (g6 spectra ~15 s; g7 baseline/perturbed ~171 s; g7 matched random ~95 s; original projector costs) indicate roughly 1.6–1.8 hours on three workers if MG4 validates and its per-cell spectrum costs resemble MG3. Actual nested-stage counts, pure reference costs and projector feasibility govern runtime. Record the full cost and count irrespective of scoped funding.

```sh
python depth_prefix.py plan --scope joint-focus
# After independent extension audit has passed and scope funding is approved:
python depth_prefix.py validate --scope joint-focus
# After successful exact-prefix transfer validation:
python depth_prefix.py run --scope joint-focus --workers 3 --budget 540
```

The `plan` command reads cheap rows and lists exact cells without spectral or projector calls. A separate full-scope transfer check would select the native first local g6 spectrum if full scheduling is later adopted. Existing checkpoints are preserved. The full denominator and original gates remain unchanged, and the unselected eligible measurements remain explicitly pending.
