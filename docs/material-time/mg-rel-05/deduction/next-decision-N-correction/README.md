# D01-R1 fixed graph propagation correction prototype

20 December 2026. **Scratch research adapter, no production release.**
The [control design](PROTOCOL.md) was committed at `c85cce9c27`
before execution. Source evidence and limitations are in
[N01/D01/D02](../next-decision-N/README.md), commit
`31c12fcd5e5d43d13a013e8ed6fb9da725e3da69`.

The isolated prototype in [corrected.py](corrected.py) preserves the
frozen field recurrence, and adds distinct, correctly normalized heat
probability quantiles, synchronized wave velocities and energy,
sampled arrival intervals with an initial time, and independent seeded
uniform source selection. A bounded synthetic benchmark shows the
prototype can reuse distances and accumulate local wave energy much
more efficiently on the larger tested graphs.

## Correction

The symmetric heat field x satisfies x'=-Lx. The normalizer is
sqrt(d)^T x = sqrt(d_s) for the initial delta at source s. Probability
is therefore sqrt(d_i) x_i divided by conserved mass. Finite values,
relative mass error <=1e-10 and total negative mass <=1e-12 of expected
mass are required. The adapter reports raw mass and clipped negative
mass, and renormalizes only after passing those checks. Radius and
tail of probability mass have their own fields. Amplitude-squared
coverage and amplitude threshold metrics retain the prior semantics.

The field leapfrog is unchanged. At t_n, let v_back=(u_n-u_(n-1))/dt.
The centered velocity is v_n=v_back-dt*kappa*L*u_n/2.
The code records both velocities' energy and their respective local
energy quantiles. The centered local energy sum is checked against
v_n^T v_n + kappa*u_n^T L*u_n. This is a fixed-graph normalization
and time-synchronization correction, without any growing-event release.

A compact interval histogram per threshold includes the initial time
t=0, intervals ending at later observation times and the number of
vertices right-censored at the final time. These are first *sampled*
detections; an earlier threshold excursion between observations can be
missed. Report heat amplitude arrivals and probability arrivals
separately, along with wave amplitude arrivals.

One independently drawn uniform vertex has a recorded seed sequence
in namespace 0x4e303152, stream 0. It is an individual uniform draw.
The central and peripheral cohorts use the frozen bounded deterministic
mean-distance ranking. A source override exists only for isolated
same-source numerical controls. A supplemental release should record
the reference source before opening paired arms. Keep source IDs and
seed derivations paired where corresponding vertices exist.

## Exact controls and frozen parity

[Controls](controls.json) span K2, path17 and star32, three source labels,
three kappa values and two step sizes (54 graph/source/kappa/dt rows).
The field and backwards velocity arrays agree with frozen arrays
exactly on these controls. Exact dense symmetric normalized incidence references
confirm heat fields within 1.67e-15 maximum absolute error. The path17
endpoint at t=1 recovers probability quantile radii (1,2,3) and
squared-field radii (0,1,2).

| Max exact error over small controls | dt=1/8 | dt=1/16 |
|---|---:|---:|
| Wave field L2 | .00563927 | .00139762 |
| Centered velocity L2 | .01316626 | .00328130 |

Each graph/source/kappa pair has error reduction at least 4.0012 for
the field and 4.0016 for centered velocity. Local energy sums satisfy
the registered tolerance. The five [tests](test_corrected.py) also
exercise mass discrepancy, substantial negative probability, NaN,
isolated and disconnected inputs, invalid grid, unstable step, tiny
negative clipping, time-zero detection and right censoring. The 4096
seeded source mappings match a separately assembled NumPy SeedSequence
and PCG64 call at every seed. Counts across 17 vertices range from 203
to 277. This verifies implementation of a draw, not PRNG quality.

## Matched performance and parity

The [benchmark](benchmark.json) ran 24 fresh-process measurements:
both initial motif tags, g3/g4/g5, two alternating repeats of each
method. It compares native fixed propagation with the corresponding
legacy heat/wave summaries to corrected propagation and summaries.
Both methods receive the same synthetic graph, source IDs, time grid,
kappa and dt. Graph and source IDs agree in all 12 paired measurements.
All legacy amplitude quantile/threshold radii and legacy energy radii
match across those pairs. Numeric summary maximum absolute discrepancy
is 2.22e-15. The arrival summaries deliberately differ because they now
include t=0 and censoring intervals.

| g | Vertices | Legacy median s | Prototype median s | Median paired ratio (old/new) |
|---|---:|---:|---:|---:|
| 3 | 174 | .05393 | .05541 | .985 |
| 4 | 1,038 | .19880 | .08739 | 2.267 |
| 5 | 6,222 | 1.22969 | .28512 | 4.329 |

The principal optimization is to calculate distances and their sorted
order once per source. Vectorized edge energy accumulation avoids
Python iteration over every edge for each observation. The prototype
also retains sparse Laplacian reuse and avoids extra recurrent updates.
Maximum process RSS for g5 was 68,116 KiB legacy and 63,480 KiB prototype;
median serialized summary bytes were 35,078 and 90,132.5 respectively.
The prototype includes both old and corrected fields and additional
arrival rows. A supplemental schema can omit duplicated immutable
reference summaries after parity has been established through a
separate test, preserving explicit backlinks to the old artifact.

Native version is Python 3.13.5, NumPy 2.2.4, SciPy 1.15.3.
One BLAS thread, 3 GiB VM and nice 10. Times include propagation and
summary calculations; graph generation and JSON serialization are
outside the timer for both methods. This is neither an end-to-end
campaign throughput estimate nor a bound for g6/g7 or production
perturbations. No existing job was accelerated in place.

## Proposal for a supplemental release (no new task admitted here)

Changing `scaling.py` in place changes the frozen campaign's
[code hash](../../campaign.py), invalidating existing release and COMPUTED
state verification. Keep the existing code and task IDs, including
their result files, intact. Use a separate supplemental E7 revision.

1. Enumerate only explicitly released verified growth/snapshot artifacts
   from the original ledger. Require their native dependency state
   and graph digest validation, source snapshot SHA256, metadata hash,
   original task ID and original release code/source hash. Verify
   orientation, degree, connectivity and snapshot generation/tag.
   Reuse existing E5 measurements by reference. An E7 supplement
   does not invalidate independent E5 outcomes.
2. Freeze a new scientific config and code/dependency manifest covering
   this adapter, scaling's unchanged helpers and runtime, including
   source seed words/draw policy, initial source IDs, physical meaning
   of each mass, thresholds, times and steps. For matched comparisons
   predeclare source pairing across common vertex IDs. Store the
   baseline source snapshot and its seed lineage. Only include seed
   families reviewed for this release. No access to sealed families.
3. Derive a stable supplemental ID from SHA256 of a canonical JSON
   object with schema revision, native probe/growth ID, native release
   hash, graph and snapshot hashes, source policy/seed/IDs and the new
   config/code manifest hash. Use sorted JSON keys and separators
   comma/colon, UTF-8 bytes, with no mutable runtime values. Prefix
   the digest with `MG5-E7-D01-R1-`. A changed scientific configuration
   or code produces a different ID. Separate original IDs remain
   admissible under their original frozen ledger and release.
4. Proposed independent namespace:
   `supplements/e7-d01-r1/<release-id>/tasks.jsonl`,
   `state/<supplement-id>.json` and
   `results/<supplement-id>.json`. A separate runner must validate
   sources and headers before scheduling and after reading, use
   attempt IDs, atomically write via sibling temp with flush/fsync and
   rename, verify sidecar hash and never admit old results as new.
   Record log, code hash, wall time, RSS, accepted and failed
   checks and dependency status. Respect the shared admission
   resource budget. The adapter here provides calculation only.
5. Independently validate a broader matrix on both frozen grammars,
   growth schedules, initial graphs and perturbation controls and
   g6/g7 snapshots, before any shared-probe supplemental release.
   Compare exact field/energy checks where feasible, numerical
   convergence, censoring, seeded source coverage and source-pair
   identities. Measure real peak memory and disk usage. The 5/10%
   scientific equivalence margins and independent transfer criterion
   remain unchanged.
6. Coordinator freezes a supplemental analysis before reading
   confirmation outcomes. An admissibility map references each
   immutable native E5/E6/E7 artifact and supplement independently.
   Only verified new probability radii and synchronized energy
   become inputs for future H7, with old amplitude-based observations
   retained for audit. Failed source, mass or energy checks withhold
   the affected observables. Event-level propagation remains cost
   and validation gated.

## Replay

From this directory use `bash replay.sh` (exact controls, five focused
tests, hashes and numerical comparisons). Append `--benchmark` to
repeat the 24-run resource check, with results in a temporary directory.
Correctness parity is deterministic within registered tolerances.
Performance is intentionally excluded from equality checks. The
[evidence manifest](EVIDENCE.sha256) identifies the archived files.
