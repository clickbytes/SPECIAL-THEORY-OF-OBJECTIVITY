# E4–E7 synthetic g7 benchmark recipe independent review

**Scope.** Result-blind review of the recipe in `E4-E7-RESOURCE-ENVELOPE.md` and the relevant `runner.run_task`, `scaling.job`, and `Task` implementations. I did not launch the benchmark, verify the fixture key against ledgers, or read any scratch output.

## Diagnostic coverage

The recipe is structurally representative for **one current `scaling.job` base probe on a synthetic g7 graph**. It first calls `runner.run_task(..., gmax=7, metrics='cheap')`, which creates the consecutive g3–g7 growth rows, cheap base/10 snapshots, and base metadata in `runner.DATA`. The recipe then redirects `runner.DATA` to the fresh scratch directory. `scaling.result_path` and graph/snapshot readers resolve through `runner.task_folder`, so the subsequent `scaling.job(task, 7, 'base')` should read and write under that scratch root.

The inspected `scaling.job` path executes source-uniform and degree-stationary walks, volume/MSD/return fits, matching and ancestry coarse-graining, E6 tag/transport/relaxation diagnostics, heat/wave propagation and dt-halving diagnostics, and the cross-generation growth probe. The generated complete metadata lets those diagnostics exercise the verified metadata path. Its event-level dynamics field is still explicitly `BLOCKED_COST_NOT_RELEASED`; this recipe cannot establish event-level E7 solver time or memory. It also exercises one `TD` synthetic grammar/key and one base tag, not a representative range of real family50 variants.

`/usr/bin/time -v` wraps both generation and probe in the same process, so it supplies a valid whole-job peak-RSS upper bound. The script separately times growth and `scaling.job`; it does not separate probe-only peak RSS. The returned `record` is a compact summary with a result path. The full scratch JSON contains `source_graph_sha256`, `snapshot_sha256`, `software_sha256`, metadata status, and event-level status, but the recipe does not read or print these fields. Add a scratch-only readback of that JSON and preserve those hashes/statuses with the benchmark record.

## RNG and path isolation

The seed domain `0xE705A11` differs from the current registered runtime namespace (`20261222`). The recipe overrides the visible growth mechanisms RNG (`m.rng`), MG4 core RNG, scaling walk/source RNG, and tag-correlation RNG. With one fixture, these produce deterministic scratch streams separate from the task-derived family/history streams. `runner.DATA=scratch` redirects task and probe artifacts. The task key is deliberately family50-shaped, though; safety depends on the stated exact key absence check before launch.

One RNG entry point remains outside that wrapper: `scaling._ancestry_summary` directly creates `np.random.default_rng(seed)` and `scaling.job` invokes it with its default seed `0` when verified event-parent metadata is present. This fixed seed is deterministic and is not the registered family/history stream, but the recipe’s claim to override every RNG is too strong. Wrap this entry point with a separate explicit scratch domain (including the fixture-key digest), or document and test the fixed independent seed as a separate domain. The current scaling code does not use a task-derived seed for that call.

Before launch, turn the manual key check into a fail-closed preflight that asserts the exact `task.key` is absent from both ledgers and records their hashes. Also assert that resolved `runner.DATA`, the `scaling.job` result path, and every runner output path lie beneath the unique scratch directory. `m.mg4.trap_audit.HERE` is deliberately set to the repository source root; verify its use remains read-only during this fixture or redirect any side effect.

## Changes needed before using the benchmark result

1. Add the executable absent-key preflight and scratch-root path assertions; do not rely on a manual check.
2. Isolate/document the `scaling._ancestry_summary` RNG domain and record exact task key and per-entry seed derivation.
3. Read back the generated probe JSON under scratch and preserve graph/snapshot/software hashes, metadata status, and explicit `event_level_dynamics.status`.
4. Describe the measurement as full current `scaling.job` diagnostics, not full E7 event-level dynamics. If event-level costs are needed, that requires its own separate synthetic benchmark path.
5. Keep wall timings separate as written and label `/usr/bin/time` RSS as combined generation-plus-probe process peak.

No benchmark was run and no live scratch result was opened.

## Reviewed source hashes

- Resource envelope recipe: `e39234d61601c2a6f414abe8b0f7820aa9b08cd7b3e41dfa53de4b12306e4f77`
- `scaling.py`: `aacf161eb1c44f1cf2a88f0f2799c82d5bbb2e6850b1130f4d95203ebae12020`
- `runner.py`: `dc64e76097a226a1e396a1f84413b798c307fb5f98522f60d7573ae60a99898e`
- `mechanisms.py`: `9bb077bbb9914af26d0d7cc372b7bb3cd8db42775244d7ee2ac8833849222c96`
