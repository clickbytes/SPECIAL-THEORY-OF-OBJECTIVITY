# C-CAP8 · One prescribed TD prefix, scalar solver capacity only

20 December 2026. Reuse the [C2 scratch generator](../capacity.py).
One sample of the same deterministic fair motif bits and slot trace,
extended through g8. No live jobs, campaign inputs, history selection,
growth-driven inheritance, new stochastic namespaces or timing retries.
This is isolated from B's conditional g8/g9 studies. Use Linux with
one BLAS thread, 3 GiB virtual memory, one process at a time at nice
priority 15. Run here with `bash run.sh`.

For g=7,8 generate n=(6^g−1)/5 events with PCG64 entropy
[0x4e393643,0x48314332,0] for slots floor(U_t(5t+1)), and final
component 1 for the same uint8 integer birth stream as C2. Require
the g7 prefix to match both streams byte for byte. Materialize g3
slots as the 216 oriented edges on the 174-vertex cutoff. At g7 only,
also rebuild the edge array, check the C2 NPY hash and recompute the
normalized gap with independent degree-weighted deflated inverse
iteration. Require relative agreement with both recorded C2
shift-invert values within 1e−7. At g8 use only the slot and motif
arrays and g3 prefix. No full-size matrix or edge array at g8.
A 174-by-174 reduced matrix is the only dense square operator in
the reduction.

For the same trace run original Q, guarded v2, and block-pivot v3
long-double bracket searches plus the mixed precision proposal with
v2 and v3 endpoint checks. Never accept a double-only count. Fresh
subprocess per case for peak VmHWM and VmPeak. Separate compilation,
trace construction, bracket search and independent endpoint validation.
Record wall and CPU time, bytes, ambiguous trials where available,
fallback status, scaled boundary pivots and both counts. If an
exception, unresolved count, wrong signs or relative bracket width
above 1e−7 occurs, retain a blocked result. Retain all other cases.
At g7 check every interval against the independent reference, reporting
any failure of strict containment. At g8 compare numerical interval
intersection and relative spread of midpoints. Recount each bracket
on the same prefix using the other guarded pivot order. Agreement is
not an independent g8 gap or proof of interval enclosure. No production
release, universal time factor, physical inference or speed guarantee.
