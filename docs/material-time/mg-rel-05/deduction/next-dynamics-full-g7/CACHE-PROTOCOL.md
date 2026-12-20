# D01-R3-C exact bounded distance-cache extension

20 December 2026. Triggered by full frozen grammar B uniform/single-edge
g7 baseline. The frozen job's _ball_counts, two _walk calls and
_sampled_distance_scale totaled 36.25 s, with an independently
failed 298 s relaxation attempt and legacy propagation costs.
Before opening any cache result, freeze this method comparison.

Use the existing unweighted sparse distance constructor and native
scalar random-walk implementation. The primary immutable adjacency
is identified by the original edge array identity and graph scope.
Compute exact integer shortest-path distance vectors with the sparse
unweighted routine, verify finite, nonnegative, integral int32 values.
Cache only the uniform-source vectors admitted by the initial ball
probe (at most 32), reuse them for the same source's walk and q90
distance scale. The native neighbor list ordering, RNG calls and
all statistical estimators remain unchanged. Stationary and ranking
sources outside that set are computed on demand and never retained.
Release the uniform distance cache after q90. If the identical
primary vertex/edge object is requested again, reuse its adjacency
and sparse distance graph. Nonprimary snapshots fall back to their
unchanged native helpers. No native file edits or production release.

Fixed controls: exact same seed, byte-identical volume, return, MSD,
stationary measures, standard errors, source IDs, sampled q90 and
final RNG state on path/cycle/star, repeated and nonprimary sources.
Validate cache entry/byte bound and clearing. Separate full cached
mode uses exactly the previously corrected E7 and N02 gap path.
First compare on the same fresh case0/base g7. Require exact shared
fields, legacy E7 parity and corrected fields (except explicit runtime/
gap factor timings) against the full corrected no-cache record.
Report stage times, peak RSS, cache bytes and I/O; no extrapolated
throughput. Use cached mode on further fixture engineering controls
only after this comparison passes. Preserve original full-reference
and corrected no-cache outputs. No family51/52 or native task admission.
