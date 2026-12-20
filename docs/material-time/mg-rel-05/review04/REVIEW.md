# REC04 independent audit

2026-12-20. The [design](../recovery04/PROTOCOL.md) compares two
distance-filtered, connectivity-preserving intervention procedures.
There are 32 independent histories. The roots, generations, slots and
switches share randomness within each history.

## Approach

[Reconstruction](check04.py) uses the [edge-keyed TD implementation](../recovery_review01/rec02_check.py)
and the [fundamental-cycle bridge algorithm](../recovery_review01/audit.py)
from the earlier independent reviews. No simulation or analysis code
from the current worker is imported. It draws PCG64 streams from the
published namespace, reconstructs the controls with literal motifs and
enumerates oriented slot proposals with itertools. It evaluates distances
by Floyd–Warshall on the original g3 graph. It verifies proposal order,
disjoint slots, simple edges, original-distance bounds, degree sequence
and connectivity by breadth-first search after each switch. The original
tags are restored by slot. Passive births replay the control sequence
exactly. All archived edges, tags, birth lists and selected parent slots
are compared directly. This checks the same histories, without increasing
the independent sample size.

For the normalized gap, the verifier solves the generalized problem
(D−A)v = λDv by inverse iteration on a five-vector block, deflating the
constant vector in the degree inner product. The shift is −1e−7. It
requires projected null overlap below 1e−10, residual below both 1e−11
and 1e−6 times the gap, and relative agreement within 1e−7. The verifier
uses its own iteration and Laplacian construction but shares sparse LU
and double precision with the original solver. [Tests](test_check04.py)
cover analytic path and cycle gaps, infeasible switches, paired roots,
sign-flip ties and both effect directions.

[Statistical verification](stats04.py) computes log ratios directly,
uses bootstrap multiplicities with explicit order-statistic interpolation,
and evaluates 100,000 sign patterns in one matrix. It checks all five
contrasts' root estimates, per-history log differences, pooled ratios,
99% intervals, sign counts, raw and Holm-adjusted p-values and decisions.
Sign symmetry is an assumption. Percentile coverage is nominal. Changes
in eligible endpoints, edge age and motif location may accompany changes
in distance. A gap contrast alone cannot identify length as a sole cause.

## Reproduction

Run in this directory using the archived REC04 inputs and a disposable
checkout. Assertions must remain enabled.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
python -m pytest -q test_check04.py
python check04.py
python stats04.py
sha256sum -c SHA256SUMS
```

## Results

[Graph checks](verified.json) passed for all 960 records. Local
replacements spanned 2–4 original hops and distant replacements 10–32
hops, with 1,408 insertions per arm across the 64 root-history pairs.
Maximum relative gap discrepancy was 7.13e−12 and the largest independent
residual was below 1e−11 in at most 32 iterations.

[Inference](statistics.json) agreed within absolute tolerance 1e−12.
At g5 the far/local ratio was 3.83484 [3.29843, 4.42858], while
far/control was 3.63786 [3.18217, 4.13686]. Both had zero exceedances,
the minimum attainable raw p of 1/100001, and Holm p 0.000050.
Local/control and both active/passive contrasts were unresolved. This
supports the long-link prediction for these two procedures. It cannot
establish equivalence of the local arm and untreated growth.

A tighter follow-up could retain the same 22 original slots across arms
while changing their pairings. Holding each original pair fixed permits
too little distance variation to realize both length classes. Reversing
one original edge only moves its endpoint by one hop.
