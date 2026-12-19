# MG-REL-03 — verification and limitations

## Provenance

The primary protocol and three addenda were committed before their corresponding new computations. Source helper routines are reused from the prior MG2-01 and grammar scripts, with separate stream namespaces. Repetition of the endpoint geometry is a repeated model experiment using shared diagnostics, not an independent mathematical proof.

## Independent algorithmic checks

The [snapshot audit](snapshot-audit.json) reads the recorded edge arrays using a separately written invariant check, verifies hashes, exact integer degree vectors, connectedness and net edge difference. It checks all 1,044 original+extension cheap snapshots and 102 exact matched blocks. The A3 [memory audit](memory-audit.json) independently verifies 480 snapshots, 240 perturbation pairs, 120 exact matches and 120 trap records.

The [multi-scale bridge algorithm](trap_audit.py) independently builds adjacency lists, computes DFS bridge-subtree intervals, and uses smaller-side unions for all tested cutoffs; the direct component recomputation on small graphs is a second implementation check. It verifies all 216 recorded lineage/shuffle observations against the original F16/F64 routines. These are independent implementations of stored observables by the coordinator. They are not independent-worker replication of the spectral solver.

## Evidence boundaries

All reported benefit intervals resample complete independent histories, rather than treating graph vertices as independent observations. Composite gate denominators include unavailable histories. The source q=.75 signal repeats across new histories and size but remains an imposed-memory mechanism with exact realized composition matching. Different nominal q values have different actual composition across histories. The multi-scale bridge effect is favorable through 5% N, and the half-graph cutoff effect is underdetermined. Full larger-window spectrum and projector coverage must be recorded before G1 promotion.
