# Agent A finding draft — MG-REL-05

## MGREL05-A-01, 2026-12-20 — Snapshot lineage and schedule variants

**Status:** implementation and synthetic controls passed; integration review pending. **Domain:** finite MG-REL-05 graph growth for the three declared initial graphs and two parent schedules. Baseline TD task IDs/keys/serialized task rows remain byte-for-byte unchanged. New IDs include `-sched-<schedule>-init-<initial_graph>`. TD and A map to the same patch and deterministic grammar RNG word.

**Evidence:** `SNAPSHOT-SCHEMA-V1.md`; `mechanisms.py`, `runner.py`; synthetic runner fixtures (not registered campaign tasks). Snapshot metadata v1 preserves native graph hashes and exact native ordered NPZ edges; tag and birth arrays are mapped to that order. Event records contain chosen parent edge endpoints with orientation, pre-replacement parent tag, age, and child tag. Base snapshots are COMPLETE. Ten-percent rewire snapshots retain graph probes but genealogy transfer is BLOCKED because switch operations do not supply a verified ancestry map.

**Size rule:** starting `(n0,M0)` is `(2,1)`, `(3,2)`, `(3,3)` for single edge, path_2, triangle. At generation g, `t=M0*(6^g-1)/5`, `n=n0+4t`, `M=M0+5t`. The synchronous schedule freezes each microscopic generation pass, determines all child tags against the frozen graph, and then replaces every starting edge once. Its asynchronous drift identities are explicitly unavailable. Uniform-edge schedule retains event-by-event selection.

**Reproduction:** `python -m pytest -q test_mechanisms.py test_diagnostics.py` (latest result: 9 passed); synthetic `run_task(...,metrics="growth")` at g3 for all six schedule/initial combinations confirmed sidecar/native edge equality and event counts 43/86/129. Generic cheap path fixtures completed base/10 degree-preserving switch snapshots for path_2 and triangle; legacy estimator status is explicitly BLOCKED because it asserts `n=6^g`. A separate deterministic pure-T test matched the first two frozen passes against an independent edge replacement reference. Resource test at 3 GiB virtual cap, nonregistered history/seed: g7 baseline 4.879 s, 191,828 KiB peak RSS; g7 triangle synchronous 14.108 s, 560,352 KiB. These exclude spectral probe costs.

**Uncertainty/limitations:** input IDs are synthetic; no scientific pilot or claim promotion. Ten-percent tag/genealogy transfer remains blocked. Generic cheap graph snapshots are valid; legacy MG4 fixed-size estimator outputs are absent. Parent edge endpoints permit graph replay, while `event_edges` is only a schedule-local index. Integration with downstream B/D probes remains under review.

**End-to-end feasibility:** an actual baseline cheap runner fixture with native estimator, base/2%/10% perturbations, trap audits and sidecars completed at g6 in 3.97s, 145,436 KiB peak RSS, 1,202,075 bytes output; g7 completed in 33.55s, 484,008 KiB peak RSS, 6,748,722 bytes output. Both used the same 3 GiB cap, temporary outputs and patched nonregistered RNG. No campaign IDs were admitted.

## MGREL05-A-02, 2026-12-20 — Archived interface scarcity and cancellation readout

**Status:** completed read-only analysis of 204 existing archive replays. **Evidence:** `historical-replay-analysis.json` SHA256 `adaec35095949283edb83369c4fd97ae7b54f503e8ec7afc621b611bd5e3f54f`; reproducible with `python archive_analysis.py`. Inputs are individually hashed in the report; source manifest is also hashed. No replay was rerun.

P is positive interface mass, Q negative interface mass, boundary is signed boundary mass, normalized absolute mass is `(P+Q)/M`, delta `(U−V)/(12M)`, and cancellation ratio `abs(P−Q)/(P+Q)` where denominator is positive. Pooled median unlike pairs rise from 16 at g3 to 20,769.5 at g7; median qualifying pairs rise 6.5 to 8,412. Median cancellation ratio among defined rows falls .333 to .0476, while median normalized absolute mass remains approximately .0024–.0028 and median absolute delta falls .000772 to .000171. At g7, branch/root/source-pair strata vary materially (cancellation medians roughly .01–.59; normalized mass .00054–.00952), so pooled values hide dependence. Twelve pure-reference rows at each generation have zero unlike/qualifying pairs and undefined cancellation; missing denominators are retained. The evidence supports compensation in pooled histories rather than simple scarcity, with parameter/root exceptions.

**Blocked question:** archive checkpoints retain parent-age hashes but not age vectors, so age-conditioned cancellation and age/drift correlation cannot be computed without rerunning; this is blocked by missing archived vectors, not treated as a measured null.

## Historical MG4 continuation

First admission drained at 601/1,984. Second 540-second admission is running as session 99030, three workers, 3 GiB virtual-memory cap, single-thread BLAS. At next drain, rerun plan/status and record full counts plus hashes. No MG5 pilot task was run.
