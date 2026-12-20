# Variant growth trap evidence augmentation

21 December 2026. A real failure appeared during the first v2 growth
window. Native runner.cheap_rows explicitly records legacy_metrics_status
BLOCKED for path_2 and triangle starts because the original legacy cheap
estimator assumes the single-edge size model. However, the overall
computed graph row passes through runner.row_complete, which requires
a g6/g7 trap file, and campaign.output_paths requires the same file.
The variant branch never creates it. Actual growth run_one therefore
fails its check_output assertion despite materialized graph snapshots.
Retain original failed states, logs, native blocked dependent records
and source hashes before retrying.

Provide a separate, explicit, real bridge audit for the missing
variant g6/g7 snapshots. Apply the original smaller-side union cutoffs
16,64,256,1024,1%,5%,half using actual N; require graph/snapshot hashes,
simple connected graph, degree bound, base/10 degree equality and
unique-edge change agreement. Verify F16/F64 and bridge count against
the independent native CSR low-link implementation. Keep the existing
legacy metric fields BLOCKED. The new trap artifact records its
independent method and actual graph hash; no fabricated legacy
observable, no modification to frozen worker or release. Only write
a missing trap file after passing all checks; any existing differing
file is a fatal error. Validate the original native output checks
against real augmented artifacts; replay original growth for failed
IDs under the native scheduler, retaining all prior state artifacts.

Use a separate wrapper around the original runner.run_task outside
the frozen runtime hash. The wrapper's own SHA256 must be bound to
operational provenance. Validate on isolated copies of the failed
variant outputs and compare every unaffected source file before/after;
test simple fixtures and known corruption. Do not repair a failure
until native workers drain, locks are held and failure evidence is
archived. The original task identities and frozen runtime inputs
remain intact. Preserve fatal conditions and explicit unresolved
legacy metrics. No confirmation/blind admission.

## Second live variant validator defect (00:41 CET)

The triangle exact shuffle exposed a separate original assertion in
TrackedGraph.verify: motif-birth checks tested shared >=2 although
path_2/triangle have initial_n=3. Shared vertex index 2 is initial,
has vertex_tags=-1 and lacks a motif birth event. The requirement
therefore does not apply to it. Independently validate the same
native star reconstruction with shared >= self.initial_n, retaining
all other checks and returned native fields. Do not repair initial
vertex tags or modify the growth rule. Also record that the old
degree_weighted_total field is 16t, omitting the initial line-graph
degree sum (2 or 6 for path_2/triangle). This legacy field is
retained for exact replay and is not interpreted as the total for
these variants; all actual graph checks and normalized interface
masses use the native exact counts. Full native source and runtime
hash remain unchanged. Preserve all second-failure states before
restarting with the separate validator wrapper version.

## Recovery restart closure

An independent reviewer confirmed that a crash between a computed
parent's native state write and recover_children could leave eligible
BLOCKED descendants at restart. The versioned second growth worker
uses the existing StateCache.recover_children method once for already
computed parents inside the scheduler lock, before admission. This
retains native blocked-state archival and respects true blocked
snapshot guards. This is an operational replay safeguard. Archive
all newly identified failures separately. A real BLOCKED perturbation
cannot be made COMPUTED by manufacturing a trap file; if original
output_manifest demands an impossible artifact for it, preserve
the failure and review separately.
