# D01-R2 production-size paired performance result

20 December 2026. **All eight matched native fixtures passed.**
The fixed graph correction and distance/energy caching reduce the
measured propagation-and-summary workload substantially on the first
released family50 candidate history, both roots and base/10%
disturbance, at g6 and g7. This is a workload benchmark on selected
native pilot graphs. No native computation has been replaced.

[Protocol](PROTOCOL.md), frozen at commit `798455ef4f).
[Benchmark source](bigbench.py), recorded in commit `946d734de9`.
[Full matched receipts](benchmark-large.json). Native archive root:
`STO-MGREL05-worktree/docs/material-time/mg-rel-05`.
Original frozen release SHA256:
`c89a1a3d837d939e0d92014b94b54a8238c4d356b25fc4e854bf96aae491ee70`.
Two complete native growth state copies are in [native-inputs](native-inputs),
with the original full 54-artifact manifests. The graph/source hashes
and state digest are in each matched fixture receipt. Both growth
states and all eight source snapshot receipts were rechecked after
benchmark completion.

The benchmark parent used the native verifier as originally committed in
`946d734de9d53979a26d385d962722d1f7599891` (native.py SHA256
`3987190ff8d50d6db6d236c6b4cbdf2de58e604811ba92a2b8d70bc1a77eaf2c`).
The subsequently committed version adds a final native-state digest check,
generation-size and event-history digest checks. No change to graph
selection, snapshot hashes or propagation computation follows. The
child workers only use its file hash helper. The current stricter
verifier can reproduce the same input identities. The frozen scaling
and prior scratch corrected implementations are pinned by their
existing manifests, with no modification.

The initial benchmark attempt did not admit any computation because its
temporary filesystem had less than the protocol's 15 GiB disk reserve.
It was stopped before the first method and restarted using isolated
disk-backed scratch with adequate headroom. All 16 measured processes
ran sequentially, with one BLAS thread, 3 GiB VM cap and nice 10. The
method order alternates by fixture.

## Matched timings

| g | root | disturbance | old s | corrected s | paired ratio old/new |
|---|---:|---|---:|---:|---:|
| 6 | 0 | base | 17.010 | 3.661 | 4.646 |
| 6 | 0 | 10% | 16.201 | 3.620 | 4.475 |
| 6 | 1 | 10% | 22.969 | 3.180 | 7.223 |
| 6 | 1 | base | 14.268 | 3.263 | 4.373 |
| 7 | 0 | base | 126.514 | 30.037 | 4.212 |
| 7 | 0 | 10% | 111.852 | 19.684 | 5.682 |
| 7 | 1 | 10% | 128.075 | 23.414 | 5.470 |
| 7 | 1 | base | 73.771 | 17.434 | 4.231 |

| Size | Vertices | Old median s | Corrected median s | Median paired ratio |
|---|---:|---:|---:|---:|
| g6 | 37,326 | 16.606 | 3.441 | 4.561 |
| g7 | 223,950 | 119.183 | 21.549 | 4.851 |

Aggregate timed workload was 510.659 s versus 104.293 s (4.896-fold
ratio). These times include native fixed-graph fields and summary
calculations. They exclude loading, provenance checks, source-override
preparation, process startup and JSON serialization. Per-process wall
time including startup/loading and preflight resource measurements are
retained alongside the scientific timing. One repeat per native
fixture and concurrent unrelated machine load limit precision.
This is no estimate of whole-family E7 throughput, shared E5/E6/E7
workload acceleration or scientific power.

The old fixed-native source IDs are used unchanged on each fixture,
including the old uniform label at vertex zero. These are matched
engineering controls. A supplemental E7 plan will instead use its
seeded uniform source and baseline-paired sources, as described in
[SUPPLEMENT](SUPPLEMENT.md). The new method computes additional
probability-mass, centered energy and sampled-arrival fields.

## Parity and resources

All eight comparisons passed the registered 1e-10 numeric gate.
The maximum absolute numeric observation-summary discrepancy is
1.954e-14. No legacy amplitude quantile, threshold radius or energy
radius category differed. Arrival output intentionally changes by
adding initial-time and separately normalized probability detections.
Small exact field-array parity was established in
[D01-R1](../next-decision-N-correction/README.md).
The present large result compares deterministic scientific summaries
in the temporary worker outputs; full temporary field arrays and
per-method summary files were not archived. The committed reproducible
benchmark code, verified immutable inputs and complete parity receipts
supply the evidence. No exact continuous-time front inference follows.

For g7 maximal process-reported peak RSS was 420,624 KiB old versus
222,636 KiB corrected (47.1% lower). g6 both methods reported the same
154,444 KiB maximum, probably because inherited preparation high-water
RSS masked the actual smaller measurement; no g6 memory advantage is
inferred. Corrected serialized summaries were about 90 KiB versus
35 KiB old (depending on graph), reflecting the additional metrics
and retained legacy controls.

The measured gains come principally from one shortest-distance and
ordering calculation per source and vectorized wave edge-energy
accumulation, reusing sparse operators. The corrected method preserves
the actual field recurrence. Record scope is native candidate,
grammar TD, uniform-edge schedule, single-edge initial graph, history
201, both roots and two tags, g6/g7. Further grammar/schedule/initial
graph and independent-history controls are needed for broader release.

## Replay

From this directory:

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
ulimit -v 3145728
sha256sum -c BENCHMARK-EVIDENCE.sha256
python verify-benchmark.py
nice -n 10 python bigbench.py --native-root /path/to/verified/native/mg-rel-05 --output /disk/path/new-benchmark.json --minutes 32
python verify-benchmark.py /disk/path/new-benchmark.json
```

The replay accepts no overwrite of the evidence file. It requires the
native source tree's original release and archived growth artifact
bytes. Timing, RSS and machine headroom are machine dependent.
Compare exact identities and bounded observation parity in the new
readout. A failed, timed-out or withheld row should remain an explicit
new receipt, never silently replaced by the archived pass.

A prospective supplemental candidate should use only verified pilot
family50 source snapshots with separate immutable supplemental IDs,
while the native jobs and states remain untouched.
