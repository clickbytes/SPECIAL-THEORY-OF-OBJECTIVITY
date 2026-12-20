# D01-R3-C full cache parity and first exact grammar B gap

21 December 2026. **Same B g7 full corrected workload, exact
shared-output parity with the bounded cache.** The unchanged E5
distance/MC and E7 source-ranking work benefits substantially from
sparse integer distance reuse. The previously numerical relaxation
bracket also has a separately computed exact certificate.

[Cache protocol](CACHE-PROTOCOL.md) frozen at `0306985cfa` before
the cache result. [Cached full receipt](evidence/case0-base-cached.receipt.json),
[no-cache comparison](evidence/case0-base-cache-comparison.json)
and [frozen comparison](evidence/case0-base-reference-cached-comparison.json)
retain the entire same-input check. The corrected no-cache and
cached full job outputs agree exactly on every unchanged field,
legacy propagation element and corrected propagation element.
The independent N02 gaps agree within the registered 1e-7.
Bounded cache byte/RNG/source and nonprimary scope tests pass.

| Full workload | Frozen reference | Corrected no-cache | Corrected bounded cache |
|---|---:|---:|---:|
| Overall process s | 399.966 | 105.850 | 33.420 |
| Peak process RSS KiB | 667,284 | 420,528 | 423,492 |
| Ball volume s | 13.294 | 18.026 | 2.355 |
| Two walk calls s | 15.709 | 22.155 | 3.992 |
| Sampled q90 s | 7.245 | 10.317 | .046 |
| Corrected streaming E7 hook s | — | 20.328 | 5.998 |
| Relaxation stage s | 298.002 (failed) | 21.454 | 11.863 |

The matched no-cache/cached overall ratio is 3.167 on one graph.
The 11.968 frozen/cached attempted-workload ratio includes a failed
old relaxation, hence does not compare equivalent successful gap
outputs. Shared machine load also varied. The cache reused at most
32 uniform-source distance vectors (28,665,600 bytes), cleared
them after q90, registered 64 hits and 100 sparse distance
computations. Primary adjacency reused twice. The native scalar
random-walk algorithm, neighbor ordering and RNG sequence were
untouched. Nonprimary graph calls fall back to native helpers.
Peak process RSS increased .7% over the corrected no-cache case.
Both input and compressed full result bytes are pinned.

## Independent exact finite gap bracket

[Gap protocol](GAP-PROTOCOL-R3.md) was frozen at `6c886a73e5`.
[Complete certificate receipt](evidence/case0-base-gap-certificate.json)
pins the cached full source identity, 50 small exact regression
queries, exact dyadic thresholds, Fraction residual bounds,
actual sparse factor witness SHA256 values and endpoint receipt
hashes. The N03 exact-residual method certified negative counts
one and two at the N02 bracket:

| Endpoint | Exact threshold (decimal rendering) | Exact-bound b | Compute s |
|---|---:|---:|---:|
| Lower | 1.8868345628413996e-7 | 2.20269e-5 | 21.341 |
| Upper | 1.8872119674944333e-7 | 1.91567e-5 | 22.012 |

Both b values are strictly below one; certified first-positive
normalized Laplacian level lies within these exact finite endpoints.
The [original N03 proof](../next-decision-N-supplement/CERT-READOUT.md)
uses independently reconstructed exact rational residuals and
outward-verified comparison-inverse bounds. Factor arrays are
regenerated from the immutable graph and code; their hashes and
exact bounds are retained. The certificate cost is separate from
the measured full job.

An independent fast two-negative-shift k=2 candidate with null
alignment, original-operator residual gates and two-order numerical
index bracket took 2.600 s, versus the full four-solve N02 stage
11.863 s in the cached job. Candidate gap 1.88702326610e-7 differs
from N02 by 4.93e-10 relative. Two shifts agree 9.16e-11 relative.
The N02 exact bracket also contains this fast candidate. This is
a measured numerical-method opportunity on one graph. The fast
candidate is not an unconditional exact index certificate or a
production solver replacement. Proposed fallback retains N02 and
withholds unresolved cases; independent broader input calibration
and exact verification remain required.

No native graph state was written. All engineering results concern
the same fresh exploratory B uniform/single-edge root0 graph. Other
schedules and initial graphs have their own bounded benchmark
cells. The native 51/52 pools and blind grammar remain untouched.
