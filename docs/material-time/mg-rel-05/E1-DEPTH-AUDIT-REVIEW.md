# E1 Depth Audit Reproduction and Semantics Review

**Status:** independent stored-artifact audit reproduced at the drained snapshot. This is diagnostic validation only; it is not an E1 depth result or G1 conclusion.

## Reproduction

Ran the existing `audit_e1_depth.py` audit logic with `campaign.atomic` redirected to a temporary output file. This preserved `e1-depth-audit.json` and all state/output artifacts. The temporary result is byte-for-byte JSON-equivalent after parsing to the coordinator's stored audit.

| Audit count | Reproduced |
| --- | ---: |
| Planned depth rows | 752 |
| Checked computed rows | 12 |
| Spectra | 8 |
| Nested spectral stages | 14 |
| Mode records | 4 |
| Verified projector ranks | 8 |
| Pending rows | 740 |

The 12 checked rows comprise the completed early pure-T and pure-D reference cells only. There are no checked candidate, balanced, identity, or shuffle depth cells at this snapshot. `PENDING` is preserved as unperformed work, not a negative result.

## Provenance and checker semantics

`campaign.validate_release` passed. The release's frozen runtime hash and the audit result's runtime hash are both `a7109966eada4f2e544ecac801783fce8d08d19c5f6997e65f84529851aa3766`. Each computed row passes `campaign.state`, which checks its campaign identity, code revision, and current output manifest. The audit then checks the result's source cheap-row hash, source snapshot SHA, canonical graph hash, and, for degree-matched random snapshots, exact degree-vector preservation and the recorded attempt cap.

The audit imports `raw_hash`, `check_spectrum`, and `check_modes` from the pinned MG3 checker at `docs/material-time/mg-rel-03/a4_review.py` (SHA-256 `fb245546aa3d828ce73c138b3f6ad9427f302f721699f962ed1222bc998fe441`; pinned in the MG5 release source list). Its spectrum checker recomputes the stored nominal, robust, nested, and split masks from recorded arrays, verifies the fixed 256/512 then 512/1024 stage order, verifies whether a second stage was warranted by the first-stage mask results, and recomputes the reported best contiguous plateau. Its mode checker validates two starts, 40 sorted eigenvalues and residuals per start, rank inference, residual ≤1e-8, and reported projector overlap/PR/trap-share bounds.

These are suitable stored-record checks for the unchanged MG4/A4 diagnostics used by MG5. They do **not** themselves require a plateau of at least two octaves, enforce cross-state 20% changes, compare against T/random controls, or decide a branch/root gate. Those are downstream scientific-gate calculations defined by the MG5 protocol and inherited MG4 protocol. Therefore the reproduced audit validates data integrity and diagnostic internals only; the 740 pending rows preclude a depth claim.

The checker also retains a legacy optional `numeric_continuation` provenance branch that checks MG3 exact-prefix file hashes. None of the 8 checked spectra has such a continuation field, so this branch was not used and did not affect this reproduction.

## Reproduction commands

To avoid rewriting the coordinator audit JSON, the audit was imported and its `campaign.atomic` output sink redirected:

```sh
cd docs/material-time/mg-rel-05
python - <<'PY'
import json
from pathlib import Path
import audit_e1_depth, campaign
saved = campaign.atomic
capture = {}
def atomic(path, value):
    capture['value'] = value
    Path('/tmp/mgrel05-depth-audit-reproduction.json').write_text(
        json.dumps(value, indent=2, sort_keys=True) + '\n')
campaign.atomic = atomic
try:
    audit_e1_depth.main()
finally:
    campaign.atomic = saved
PY
```

The audit script SHA-256 is `aaad4446916c64b33f5be0cf2945517d4e6bb18403746da587efbba2bd46c26f`. The existing coordinator audit JSON SHA-256 is `29347819b27529d6917da8e960dfc83c69e3a32af3ae3afd655dc87b2051a8ab`. The temporary reproduction JSON SHA-256 is `da80cb8123e5a333fe605a830aaa4748cfd7b35082d7d6622bf3738203f965e4` (formatting differs, parsed JSON objects are equal).

## Synthetic exact-prefix benchmark review

The synthetic benchmark driver `benchmark_mg5_prefix.py` is present, but no benchmark result artifact was available at review time. Static review found that it constructs g6 fixtures under `TemporaryDirectory`, uses the reserved synthetic RNG namespace `991122`, evaluates native and prefix methods in separate child processes with single-thread BLAS, and compares serialized payloads and seed-probe hashes. It excludes `numeric_continuation` metadata from the scientific payload equality comparison, which is appropriate because that field describes implementation provenance. It currently tests three kernels at one history/root subset and one synthetic namespace; even a PASS establishes parity only for those cases, not all kernels, roots, generations, or models. Numerical results and resource claims remain pending the actual synthetic output.

## Exact-prefix benchmark and adapter review

D's completed synthetic g6 comparison reported exact canonical payload parity and matching probe-stream hashes for the three synthetic tasks. The scoped evidence is limited to one synthetic seed namespace, three kernels, generation g6, and no mode/projector optimization. Its observed per-case speedups are descriptive performance measurements, not precision estimates for a broader task population.

The production adapter then compared the prefix result against only the already verified E1 h201 pure-T g7 base spectrum. The canonical payloads matched exactly (SHA-256 `9969a78941fc58c9f74cd3abdc7041e015b9e69e49d35c8a25771d1ab0fc88d8` on both), the native RNG stream hash matched, and the stationary residual was `2.03e-16`. The prefix used less peak RSS (218,188 KiB vs 268,260 KiB) and took longer (494.210 s vs 386.535 s) on the concurrent host. This establishes exact transfer for this one case, with no demonstrated g7 speed gain and no basis for E1-wide activation.

I reviewed the adapter after D added release-manifest validation, runtime/release revision agreement, exact row identity and generation/base path, source cheap-row hash, snapshot hash, and graph hash checks. I independently confirmed the native row remained `COMPUTED` and its current output hash still matched the state output manifest after the read-only comparison. The adapter writes its prefix result under a temporary directory and does not change native task/state/output artifacts. No remaining provenance blocker was found for this one-case comparison. The work remains an implementation parity check, not an E1 scientific gate or conclusion.

Detailed source/result evidence is in [PREFIX-OPT-REVIEW.md](PREFIX-OPT-REVIEW.md), SHA-256 `8f4435a6e3d3d0cfa1ad7d39cf2cb93a42dc452d296b198c36363288f30dc08b`; final adapter/benchmark source SHA-256 is `e41b92bc5a3b36578e86af3561b75fa5c2036b0d465a87e9ddb1fa8eeac38063`.

## Cached scheduler wrapper review

I reviewed D's `campaign_cached.py` against the native scheduler and its 11 synthetic tests. The wrapper is outside `campaign.RUNTIME_FILES`; the frozen campaign/runtime hash still validates to `a7109966eada4f2e544ecac801783fce8d08d19c5f6997e65f84529851aa3766`. It dispatches the unchanged `campaign.run_one` and uses the same `campaign.scheduler.lock` with nonblocking exclusive `flock`, so it cannot co-write with the native scheduler.

The wrapper validates the release before scheduling, performs a full state audit at startup and after draining, rechecks each candidate row and direct prerequisites immediately before submission, and recovers only dependency-blocked children after a successful prerequisite retry while archiving the prior BLOCKED record. Completed/blocked/unverified rows are excluded; failed/corrupt/stale states remain retryable. The resource gate is recalculated before each dispatch wave and caps submissions by requested workers, task-kind ceiling, RAM reserve, CPU reserve, and already active jobs. Lower headroom reduces or pauses dispatch; it cannot increase above the explicit request. Existing in-flight work is drained after admission closes.

The 11 wrapper tests passed. They cover lock contention/CLI routing, cached-vs-native eligibility, startup/drained audits, dependency retry recovery, stale pre-dispatch state, the 17,680-row union eligibility adapter, and resource caps. For the requested two-worker depth trial, a contemporaneous read-only host snapshot was 16 logical CPUs, load1 6.31, and 17,378,418,688 bytes `MemAvailable`; `resource_worker_limit(2, 'depth', snapshot)` returned 2. This only assesses current admission headroom. It does not activate a larger worker count, and the wrapper continues to cap depth jobs at the request of 2 for that trial.

No blocker found for the coordinator's authorized two-worker guarded trial. I recommend retaining the wrapper as an operational guard for this trial, with the frozen scientific worker and runtime hash unchanged. Wrapper source SHA-256: `617fa18b280078c3a71ce4ea6b788c9a4feb2b8028a81a44de1691356687d3e5`; wrapper tests SHA-256: `8cddc2faee0783e64ac1ff5b6433d054ebfea53ab35a463ee068141172577805`; frozen native `campaign.py` SHA-256: `5d2149b02e721215bd60bbf8a32d876d111f7e635e56197d17b226bf527d74aa`.
