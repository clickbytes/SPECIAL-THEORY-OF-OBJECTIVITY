# Independent scoped review of variant recovery and validator correction

21 December 2026. **Evidence status: read-only numerical and operational audit, plus exact finite validator tests.** Reviewed the root [variant growth recovery](../next-decision-Q-variant-growth/README.md), original frozen mechanisms, runner and scheduler, archived failures, and actual recovered native artifacts. No source, live state, ledger or output was edited.

## Actual recovered topology

The recovered path_2 identity task h201/root T has N=74,651, M=93,312 at g6. Its stable native COMPUTED state SHA256 is 50d75c89d03e9207ba7314c0be0d1ec3fe5712e91ad25f5871d4288c1237d5ad. Verified every one of its 54 manifest paths before and after the read-only review, including the unchanged 50 original partial artifacts. Independently compiled C++ adjacency-array low-link traversal from the original base and disturbed NPZ snapshots reproduced all seven bridge-union counts, total bridge count, maximum smaller side and the actual graph/snapshot hashes. Degree sequence was invariant and the measured disturbance replaced 9,333 original edges.

| g6 path_2 identity | Bridge count | F16 vertex count | F64 vertex count | F256 vertex count |
|---|---:|---:|---:|---:|
| Base | 12,276 | 31,480 | 42,119 | 49,869 |
| Disturbed | 12,066 | 30,530 | 41,344 | 49,175 |

Full counts in [recovery results](recovery-results.json). The variant wrapper preserves legacy geometry BLOCKED fields and supplies a real independent bridge artifact at actual N. The label independent_csr_bridge_counts stores vertex mask counts at cutoffs 16/64, not counts of bridges; clarify this field in documentation or a future schema version without rewriting existing receipts.

All 44 archived original FAILED tasks have exactly the expected 50 native pre-trap artifacts by filename. All 649 archived failure/block state hashes and 44 failed log hashes match. Traversing archived dependency causes from the 44 failures reaches the exact 605 archived BLOCKED descendants. This independently verifies the captured closure, rather than only testing the message substring. The first-live receipt currently names five recovered rows; its prose should match the retained record count. No claim follows about unfinished later work.

## Triangle validator bug and precise correction

The original TrackedGraph.verify asserts a vertex birth-tag identity for unlike-tag pairs whenever the opposite vertex has degree two and the shared vertex index is at least two. This threshold is correct only when the initial graph has two vertices. Path_2 and triangle have initial vertices 0,1,2 with vertex_tags = −1, so index2 has no motif birth tag. A genuinely motif-born shared vertex can have an opposite degree-two neighbor only on an edge unchanged since that vertex's creation: every later replacement incident to it attaches a degree-three neighbor. The edge tag and birth time therefore agree with the shared vertex's birth tag/time for shared >= self.initial_n. This reasoning also permits an opposite initial degree-two vertex.

Change only the two shared-index assertions from shared >= 2 to shared >= self.initial_n inside a separately versioned validator wrapper, preserving the original native runtime and every returned field. The independent [threshold test](verify_initial_n.py) modified only these two comparisons in an in-memory copy of the original function, enumerating every ordered slot/type path through three replacements and both roots.

| Initial graph | Verified states | Original successful outputs exactly identical | Original assertion failures corrected |
|---|---:|---:|---:|
| Single edge | 1,110 | 1,110 | 0 |
| Path_2 | 2,810 | 2,810 | 0 |
| Triangle | 5,198 | 3,498 | 1,700 |

All 9,118 corrected states passed all remaining original checks. See [exact results](threshold-results.json). No other assertion was removed.

### Degree-weighted total

For line degree k_e=d(u)+d(v)−2, the exact total is Σ_e k_e=Σ_v d(v)(d(v)−1). Every replacement preserves old vertex degrees and introduces two degree-two and two degree-three vertices, increasing that sum by 16. Thus total = L0+16t, with L0=0 for single edge, 2 for path_2 and 6 for triangle. Original degree_weighted_D already checks its exact incremental quantity against direct reconstruction. Original reported degree_weighted_total=16t omits the initial offset for variants. This field is the increment from the initial graph on variants, not the actual total. The threshold correction must preserve the legacy field because original run_task compares all existing growth JSON values exactly. Record the actual total via separate explicit audit/derived metadata or a versioned schema. All enumerated states passed the exact total and weighted-D identities.

### Original delta bound remains valid

At any degree-two or degree-three shared vertex, qualifying opposite-degree-two versus degree-three interfaces contribute at most 1/6 in absolute H=Mδ. A degree-one opposite incidence contributes at most 2/3 when the shared vertex has degree two, and at most 1/2 when shared degree is three. Single-edge original bound is (4t/6+4/3)/M. Triangle has 4t+3 non-leaf vertices and no degree-one ends, giving tighter numerator 4t/6+1/2. Path_2 has 4t newly born non-leaf vertices plus one initial degree-two center (+1/6). At t≥1 the first replacement necessarily touches one leaf, whose terminal then always attaches a degree-three vertex. The two leaf-opposite bounds sum at most 1/2+2/3. Hence path_2's initial center plus leaf allowance is at most 1/6+1/2+2/3=4/3, and the original bound remains valid. All enumerated states satisfy it. The original validator only applies the bound at t>0.

## Operational risks and recommendations

1. Native output_paths currently requires g6+ trap paths for all cheap rows, even an explicitly BLOCKED graph row. The real augmentation correctly skips a BLOCKED graph. Therefore an actual blocked g6/g7 perturbation would still fail native artifact_manifest after runner.complete accepts BLOCKED. Preserve it as unresolved rather than fabricate a trap. Address with a separately approved manifest/state-semantics amendment if encountered.
2. Cached recovery reopens blocked descendants only on a successful worker result from the current scheduler process. A crash after the parent writes its atomic COMPUTED state but before recover_children can strand already-unblocked children across restart. On drained startup, examine terminal dependency-blocked rows, check all direct prerequisites COMPUTED and the exact cheap row not BLOCKED, then archive the old native state and reopen it using the same existing recovery rule. Iterate as upstream dependencies complete, and fail closed on invalid state hashes. The sampled [live raw-state status](live-status.json) found zero currently stranded among the original captured descendants, but it was not a drained full manifest audit. No automatic changes were made.
3. Strengthen variant audit scope checks in a future version to require path generation/fraction, exact integer endpoint dtype/range, native common-field agreement and reached/intermediate perturbation status. Real reviewed rows met all these checks. Refuse optimized Python mode that disables assertions, and set BLAS limits prior to NumPy import at process launch. Actual recovery was launched with explicit one-thread environment.
4. Keep release/ledger/frozen runtime hashes unchanged for the threshold-only scientific correction via an explicitly hashed external wrapper. Preserve every failed state/log and dependency archive before retries. The trap output and validator correctness are separate from legacy geometry metrics that remain BLOCKED.

## Reproduction

Run from this directory. The first program uses the original native mechanisms source; the second reads the actual completed recovered task and original captured receipt, with temporary C++ compilation only.

```bash
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
ulimit -v 3145728
python verify_initial_n.py --repo /path/to/original/STO | cmp - threshold-results.json
python verify_recovery.py --live-repo /path/to/native/STO --evidence /path/to/next-decision-Q-variant-growth | cmp - recovery-results.json
sha256sum -c SHA256SUMS
```
