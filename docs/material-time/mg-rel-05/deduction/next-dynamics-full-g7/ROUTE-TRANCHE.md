# General closed-archive R3 tranche routing

21 December 2026. Operational extension of `prepare_tranche.py` and the existing narrow 100-source continuation planner. All 7,680 shared family50 E5/E6/E7 native probes are projected exactly once, across 768 growth contexts, g3–g7 and paired base/10. The route planner reads only an explicitly named immutable Git commit and its closed zero-error campaign audit. It does not execute or admit new probes or modify native runtime, native state, frozen release, existing manifests, or family51/52. Candidate materialization delegates to the original archive extractor, numerical executor planner and routing auditor.

## Routing decisions and safeguards

- Every native probe has one explicit metadata status. Prior and reserved routes come from a supplied complete registry of existing manifests, checked including manifest/task/coverage hashes, identity uniqueness, native release and paired-source seed. The caller supplies the expected total count and all approved/reserved workspaces, including planned but not yet started tranches. A prior route coexisting with an original native probe state fails closed.
- Eligibility comes from committed growth states matching the frozen ledger identity, runtime code hash, COMPUTED status, required path presence and parent metadata. The closed receipt binds the release, summary hashes, full state count and zero-error audit. This is metadata eligibility; the original planner verifies all actual file bytes and snapshot/graph/source bindings before any candidate receives READY.
- Default approved domains are TD and B, uniform_edge, single_edge, g3–g6. `--domain` repeated with exact `grammar/schedule/initial_graph/generation` values replaces that filter for a separate, bounded variant safety sample or later approved domain expansion. For example `--domain TD/uniform_edge/path_2/g3 --domain TD/uniform_edge/path_2/g4 --batches 1 --cap 8`. This is a reviewable explicit route parameter, independent of the frozen native task projection. Variant domains are not implicitly approved by the presence of committed growth.
- g3–g6 take priority. Within candidates, stable generation then growth-ID order packs complete base/10 pairs into up to three manifests, at most 128 probes each by default (explicit larger even cap supported). Pair members stay together; a partial prior/blocked pair is explicitly deferred rather than silently split. No eligible g7 is selected while approved lower-generation metadata candidates remain. Other growth contexts remain visible in the denominator.
- g7 requires both exact `--domain` values and a separately reviewed `--g7-allowlist` JSON, bound to the exact source commit/release and containing both tags of every allowed probe. Every grammar/schedule/initial-graph domain appearing in the allowlist must have a validation evidence reference. Example schema below. Approval and validation evidence must come from the coordinator; the planner does not create that authorization. Existing reserved g7 sample32 is excluded as prior. The initial variant g7 safety sample needs its own review.
- Materialization requires the expected SHA256 of the entire metadata census, rechecks prior registry stability before, during and after extraction, and applies the existing 3 GiB VM, nice 10, one-BLAS-thread resource guard. Free disk must exceed 15 GiB plus estimated selected committed artifact bytes and 32 MiB overhead; the existing planner checks resources again for each source and verifies original native state absence on both closed and current source. Output must lie outside native repo and use a new directory. No native writes. Partial candidate preparation failure retains output for diagnosis and never creates a complete tranche receipt.

## Actual closed-archive census

At closed commit `9cdddebab1aafc25481d3100848998ae7608b92e` and receipt `window-evidence/pilot-1797808039884267402.json`, all 100 present growth states are COMPUTED, and 668 growth contexts remain absent. The ten prior/reserved manifests cover 832 distinct routes, including 400 g3/g4, 400 g5/g6, and reserved 32 g7. All prior manifest hashes and the exact native scope are retained in [summary](routing-evidence/closed-100-summary.json). The complete compressed census is [here](routing-evidence/closed-100-census.json.gz), with raw uncompressed SHA256 `f4a1a0ded2b9f25459f1923bd2af679f29ec711c07237e8013d6cf50246da0e4`.

| State | Count |
|---|---:|
| Prior or reserved | 832 |
| Deferred g7 review | 168 |
| Blocked absent growth | 6680 |
| Selected | 0 |
| Total | 7680 |

The census was independently rerun and matched byte-for-byte. Seven fixture tests cover pair ordering and caps, immutable state/parent identity, receipt count and hash failures, exact g7 pair/domain allowlist, explicit variant domain filter, 7,680-row full mocked metadata census with lower-priority gate, and resource guard before output writes. The initial pre-v2 archived receipt has no versioned manager field; it is accepted through its exact release and zero-error full-state audit, not a mutable live manager status. No actual candidate materialization was performed in this checkpoint because the approved/reserved registry exhausts the currently admitted closed low-generation sources.

## CLI

From this directory, set `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1` and `ulimit -v 3145728`. Run `nice -n 10 python -m unittest -v test_route_tranche.py`.

For exact replay of the archived local census, use the same ten manifest paths recorded in the summary and the following command (shell array includes all ten, in recorded order):

```bash
mapfile -t roots < <(python -c 'import json; print("\n".join(x["root"] for x in json.load(open("routing-evidence/closed-100-summary.json"))["prior"]))')
prior=()
for root in "${roots[@]}"; do prior+=(--prior-manifest "$root"); done
nice -n 10 python route_tranche.py census \
  --repo /home/ppotepa/git/labs/physics/SPECIAL-THEORY-OF-OBJECTIVITY \
  --commit 9cdddebab1aafc25481d3100848998ae7608b92e \
  --receipt window-evidence/pilot-1797808039884267402.json \
  --seed 3043235587 --expected-prior 832 "${prior[@]}" \
  --output /tmp/new-closed-100-census.json
sha256sum /tmp/new-closed-100-census.json
```

A future admitted closed archive uses its own exact commit/receipt, an updated complete prior registry/count, and explicitly reviewed domain choices. First run `census` to a new external file. Review counts, selected IDs, filters, source bytes and SHA. Only when separately authorized, reuse the identical arguments with `prepare` replacing `census`, `--output` pointing to a new external candidate directory, and `--expected-census-sha256` set to the reviewed SHA. The candidate output includes `census.json`, archive `source/`, `source-receipt.json`, `batch-1` etc. with immutable manifests, and `tranche.json`. Run the existing `routing_audit.py --manifest PATH ... --source-receipt CANDIDATE/source-receipt.json` for read-only global collision and source integrity status, including all previous and new candidate manifests. Existing `executor.py --help` documents independent status/audit/run operations. A routing candidate never authorizes an executor run.

Example external reviewed g7 allowlist shape, with actual values supplied by the coordinator:

```json
{
  "schema": "MG5-R3-reviewed-g7-allowlist-v1",
  "commit": "exact closed commit SHA",
  "release_sha256": "exact frozen release SHA256",
  "review_reference": "immutable coordinator approval reference",
  "validated_domains": {"TD/uniform_edge/single_edge": "immutable review evidence reference"},
  "probe_ids": ["exact g7 base ID", "its exact paired g7 10 ID"]
}
```

The `--domain TD/uniform_edge/single_edge/g7` parameter is also required for this example. The exact allowlist hash and review reference appear in the census. No full class approval is inferred from a single safety sample.
