# R3 full-probe executor and admission

21 December 2026. **Engineering validation**, separate from native release promotion and propagation universality. The R3 full route maps the 7,680 original shared E5/E6/E7 probe identifiers to separate output IDs, with native E5 seeds, exact source artifacts and an independently screened numerical E6 gap. R3 E7 uses seeded uniform and baseline-paired sources, probability mass, centered wave velocities, and explicit time-zero/right censoring. Its compatibility view retains legacy weighting on the selected corrected sources. This view cannot represent the original native E7 result when source selection differs.

## Admission and verification

The first actual R3 full probe used immutable native closed-window commit `9cdddebab1aafc25481d3100848998ae7608b92e`, receipt `pilot-1797808039884267402.json`. The native B candidate h201 r0 g3 base (n=174,m=216) was extracted from committed objects; all files matched live hashes on intake and after the probe. The corresponding original probe state was absent before and after the run. Its separate result was COMPUTED in 1.821 seconds, peak RSS 194,504 KiB, numerical gap 0.002077001979476738 with the two-order numerical inertia bracket. Its exact result SHA256 is `4637faaee69ec646ff9c8f00e525f6ad20e7594ac4c5b22170c135878bdde60f`. Source, code and manifest identities and pre/post audit are retained in [executor-evidence/native-g3](executor-evidence/native-g3/). Resume did zero actions and preserved the result hash.

## Reproduction and bounded execution

Run from this directory. The native source archive and output workspace must be outside the native repository and disjoint. Coordinator authorization and an audited scheduler partition (original probe writers absent) precede execution. The source archive command is selective and only accepts released family50 TD/B E5/E6/E7 probe IDs.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
ulimit -v 3145728
native_repo=/path/to/native-repository
archive=/path/to/new/closed-source
workspace=/path/to/new/r3-workspace
probe=probe:f50-h201-r0-q05000-a02500-b02500-B-candidate:g3:base
nice -n 10 python archive_source.py --repo "$native_repo" \
  --commit 9cdddebab1aafc25481d3100848998ae7608b92e \
  --destination "$archive" --probe-id "$probe" > "$archive.receipt.json"
nice -n 10 python executor.py plan --native-root "$archive" \
  --workspace "$workspace" --seed 3043235587 --probe-id "$probe"
nice -n 10 python executor.py validate --workspace "$workspace"
# Review the immutable manifest before running.
reviewed=$(cat "$workspace/manifest.sha256")
nice -n 10 python executor.py run --workspace "$workspace" \
  --expected-manifest-sha256 "$reviewed" --limit 1 --budget 600 --timeout 600
nice -n 10 python executor.py status --workspace "$workspace"
nice -n 10 python executor.py audit --workspace "$workspace"
nice -n 10 python executor.py resume --workspace "$workspace" \
  --expected-manifest-sha256 "$reviewed" --limit 1 --budget 600 --timeout 600
nice -n 10 python executor.py report --workspace "$workspace"
```

Source archive is verified again during the job, and the original source probe state must remain absent. Retain the source receipt and audit against the live tree with `routing_audit.py --source-receipt "$archive.receipt.json"`. The archive alone is immutable source evidence, so it cannot detect native scheduler activity happening elsewhere. The coordinator must keep a global routing ledger, enforce original-probe writer exclusion, and repeat the live routing audit after each bounded window. The executor checks the given source root independently before and after each job. For multiple disjoint manifests, pass each prior workspace in repeated `--prior-manifest` arguments during planning and run `routing_audit.py --manifest <workspace> ...` across all admitted manifests before and after dispatch. The separate audit verifies manifest digests, code identity, coverage denominators and unique original native ID routing. Never start overlapping manifests. This is a coordinator-level partition; the lock is workspace-local.

One child worker per executor uses one BLAS thread, 3 GiB VM, nice >=10, CPU reserve >=4 logical cores, MemAvailable >=7 GiB, and disk reserve 15 GiB. Keep a combined scheduler reserve of >=5 GiB by requiring additional available memory when multiple executors are simultaneously active. This run uses one worker per manifest and bounded serial windows; concurrency beyond the reviewed window is unmeasured.

Pending source states retain null final IDs. Existing native original states are held for another reuse route. A valid separate result without its terminal state is recovered without recomputation. Failed, corrupt and interrupted attempts are archived; held observables preserve all other independent measurements and are terminal until a separately versioned retry is admitted. N03 exact certificates remain separate from the numerical gap label used by the executor. The old eight corrected E7 candidate outputs are separate engineering evidence and do not count as full R3 results. No native original probe state is written.

Frozen code hashes in the manifest bind the current implementation and runtime versions. A later source or code revision requires a separately reviewed manifest, with prior routing checked. The plan and source receipt paths are recorded in evidence, but an independent reproduction can materialize the same files from the closed commit at another path and compare per-task IDs, source hashes and numerical results. The manifest hash includes its source root, so relocation can change the manifest digest without changing a task identity.

## Tests

`python -m pytest -q test_executor.py test_coverage.py` (4 passed) covers mapping completeness, missing and changed source hashes, stable final IDs, result checksum/hold states, corruption archival, interrupted state recovery, corrected source override, and native state collision. Independent actual pre/post validation and zero-duplicate resume are separately retained. A complete family50 distribution, held-rate estimates, large native-variant source intake and physical interpretation remain open.

## First paired native tranche

The second immutable manifest `ea1be92d66c64acad58df85de7a989dc0baaf486f8bcd4f116a79c7096c9c8d6` requested 16 TD/B candidate probes (h201, root 0/1, g3/g4, base/10). It excluded the first probe as PRIOR_FULL_RELEASE and executed the remaining 15. All 16 distinct full routes now returned COMPUTED with numerical gap brackets; no gap certificate is inferred from this label. Both manifests are disjoint by original probe ID and each of the 8 base/10 pairs has identical corrected source IDs. All heat-arrival censuses account for every vertex. Across the 16, maximum heat mass relative error was 6.66e-16, centered wave relative energy error 1.073%, and legacy half-step error 10.325%. Total child wall time 30.55s, maximum RSS 194,924 KiB. These are engineering measurements on one history with two roots, not independent samples for scientific inference. Resume executed zero actions and the post-audit independently verified 245 closed and live source hashes with 16 original probe states still absent. The full source receipt, routing audit, manifest, state and compressed outputs are in [executor-evidence/native-g34](executor-evidence/native-g34/).

## Operational ramp

Use bounded low-generation tranches first, maintaining a single coordinator-controlled global route registry across manifests. Review every source receipt against a completed native growth window. For a fixed number k of simultaneously authorized R3 workers, require MemAvailable >= 5 GiB + 3 GiB × k at the dispatch barrier, CPU reserve >=4 logical cores above existing load and all dispatched workers, and at least 15 GiB persistent disk reserve. Prioritize g3/g4 before a matched g5/g6 tranche and then single-edge g7. Use no greater than one worker per immutable output namespace, and preserve the original scheduler's resource reserve independently. Variant path_2/triangle native growth remains held until its separate reviewed source qualification and audited growth states. Frozen synthetic variant benchmarks calibrate engineering costs, never authorize live variant intake. Any absent artifact or unsuccessful numerical gap is an explicit hold. Size/schedule runtime differences and the actual held rates govern subsequent ramp decisions. The arithmetic workstation workload scenario is documented in [WORKLOAD-READOUT.md](WORKLOAD-READOUT.md); it is not a forecast of the unmeasured TD/B distribution.

The closed low-size tranche planning extension selected 100 single-edge growth inputs from the audited source commit. All 400 original g3/g4 IDs are mapped across the 16 prior full routes and three disjoint manifests of 128 new full routes each. The independent audit matched 5,525 source files in the closed archive and the live tree, and found all 400 original probe states absent. The exact plan and source receipt are retained under [executor-evidence/native-400-plan](executor-evidence/native-400-plan/). This is an admission census, not a result count. The coordinator approved the three separate bounded workers. Their computed/pending/held census is tracked separately.

The actual isolated no-growth plan reports one BLOCKED_GROWTH, zero ready IDs, zero actions, and no generated result ([pending receipt](executor-evidence/pending/run.json)). The complete engineering test suite then passed 14 controls ([test receipt](executor-evidence/test-receipt.txt)); prior evidence manifests all verified.
