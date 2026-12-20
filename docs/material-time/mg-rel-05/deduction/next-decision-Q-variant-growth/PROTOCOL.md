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
