# Next bounded runs

21 December 2026. Preserve the native and R3 state namespaces and completed work.

## Corrected native low-generation tranche

The three 128-task disjoint manifests and routes are preserved at [executor-evidence/native-400-plan](executor-evidence/native-400-plan/). The 16 earlier R3 full outputs are in their own manifests. A separate set of eight E7-only candidate outputs remains separate. Resume only a reviewed, exclusive, disjoint workspace from its actual state directory. Review the immutable manifest SHA256 and original native route audit after each window. See [EXECUTOR-READOUT.md](EXECUTOR-READOUT.md) for reproduction and resource gates.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
ulimit -v 3145728
workspace=/home/ppotepa/git/labs/physics/output/r3-native-400-1797809324/batch-1
nice -n 10 python executor.py resume --workspace "$workspace" \
  --expected-manifest-sha256 db1f651688a4362d271c1c8ed63f0830fec7508c74cc2feba53acef6f67a95dd \
  --limit 128 --budget 1200 --timeout 60
nice -n 10 python executor.py audit --workspace "$workspace"
```

The exact SHA256 for batch-2 and batch-3 are respectively `9407b0e573d194a22eb5d30c698ea5412e8f80900de86ad8b1a6f119232391ea` and `1853d5e7d3642269e50072510cfc66b721dcd291e0b117db0efb78abe3bd759d`. Do not resume a workspace while its existing worker is active. Review available resources and route collision checks first. Other original native growth sources and variants remain a separate qualification/dispatch decision, including larger g5–g7 probes. Exact N03 certificates are separate queued measurements.

## Fresh B engineering fixtures

The current external root holds the exact verified generator inputs and artifact manifests from the fixed fresh B engineering benchmark. Use its retained root if available; independently regenerate using `fixture.py` from the exact code/seed protocol if it has been removed. The recovered single-edge 10% batches have complete g3–g7 graphs with post-generation verification. Keep original failed attempts and original result files. Write any repeated attempt to a new evidence directory and compare only with the same previously verified graph and seed identities.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
ulimit -v 3145728
root=/home/ppotepa/git/labs/physics/output/d01-r3-full-g7.RPqgWS
# A bounded repeat for the two recovered perturbation fixtures.
nice -n 10 python matrix.py --root "$root" --output evidence-perturb-rerun \
  --minutes 15 --start-index 2 --max-fixtures 4 --candidate-mode cached --reference-mode gap_only
# Larger triangle baseline cells: fresh output namespace preserves prior attempts.
nice -n 10 python matrix.py --root "$root" --output evidence-triangle-rerun \
  --minutes 25 --start-index 6 --max-fixtures 8 --candidate-mode cached --reference-mode gap_only
```

Do not treat the gap-only references as unmodified original outcomes. The triangle jobs have a 600s individual attempt cap and might require a separate numerical-gap budget; hold failures unless a new protocol is reviewed. Preserve the exact source identities and reference timing if only one member of a pair completed. After any rerun, retain raw observations, compare full invariant and legacy fields, record gap/energy holds, regenerate an evidence manifest, and update the research register.

### Triangle guarded recovery after documented resource failure

The earlier triangle matrix attempt produced a uniform gap-only reference `SUPERLU_MALLOC` failure and a cached timeout at the overall matrix admission deadline. The [guarded recovery protocol](TRIANGLE-GUARD-ADDENDUM.md) supersedes a repeat of that failing reference-gap path. It preserves the same fresh graph and original per-task limit, adds separate identities and catches solver errors in cached mode, while preholding the reference gap. In the earlier commands, use this specific triangle recovery sequence instead of rerunning the failing reference-gap mode:

```bash
# Generate missing synchronous triangle fixture only if its root does not exist.
nice -n 10 python fixture.py generate --root "$root" --case 5
# Run one process at a time; each has the original 600s individual cap.
timeout 600 nice -n 10 python triangle_guarded.py --root "$root" --case 4 --mode cached --output evidence/triangle-guarded
timeout 600 nice -n 10 python triangle_guarded.py --root "$root" --case 4 --mode gap_only --output evidence/triangle-guarded
timeout 600 nice -n 10 python triangle_guarded.py --root "$root" --case 5 --mode cached --output evidence/triangle-guarded
timeout 600 nice -n 10 python triangle_guarded.py --root "$root" --case 5 --mode gap_only --output evidence/triangle-guarded
```

A timeout must receive an explicit attempt receipt in a new namespace if the worker has not produced one. Recheck source hashes, compare all unaffected/legacy fields, and retain the numerical candidate gap status separately. Never interpret a preheld reference as a measured gap failure for the synchronous graph.
