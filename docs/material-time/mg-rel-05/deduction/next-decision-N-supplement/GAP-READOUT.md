# N02 large sparse gap and numerical inertia result

20 December 2026. **Eight of eight native g6/g7 scalar gaps and
independent numerical index brackets passed.** The same eight paired
family50 development snapshots used in [D01-R2](BENCHMARK.md) were
reverified and read without native writes. No frozen E6 gap was read,
changed or substituted. This is a separate numerical reference.

[Protocol](GAP-PROTOCOL.md) frozen at `5daff67382);
[code](gap_index.py) committed at `61ff5fd0fd` before the large
readout. [Complete results](gap-large.json) include exact small
control counts, both orderings, both endpoint checks and input
hashes, time and RSS. The original source snapshots and growth states
are pinned by [benchmark-large.json](benchmark-large.json) and
[native-inputs](native-inputs).

## Small exact controls

One hundred threshold/order queries across K2, path17, cycle24,
star32, barbell24 and single D motif were independently checked by
the N01 exact Fraction congruence routine. Forty-seven regular
queries passed with the correct count. All 34 singular queries and
19 additional regular queries were withheld. No accepted sign was
wrong. This includes both historical binary near-pole thresholds
on single D under both orderings. At the two problematic thresholds,
MMD_AT_PLUS_A gave pivot growth above 10^15 and relative tested
factor-action discrepancies 0.106 and 0.411 despite zero recorded
symmetry discrepancy. The independent action and pivot gates
therefore matter. A small symmetry discrepancy alone cannot establish
a correct numerical sign near singularity.

## Native large gaps

The scalar estimates use the independently constructed signed-incidence
normalized operator, two negative shifts, two null-deflated grounded
inverse solves with different anchors/starter vectors, null alignment
and original-operator residual gates from
[admissibility.py](../next-decision-N/admissibility.py). There were no
dense large allocations. Maximum relative scalar disagreement was
3.081e-10, maximum positive-mode/null combined residual 2.019e-14
and maximum null alignment error 3.106e-12.

The distinct index check factorizes the sparse generalized pencil
BBᵀ−tD under symmetric permutations, with equilibration off,
no numerical pivot threshold and two independent orderings.
In exact arithmetic pivot signs give inertia. We require matching
row/column permutations, sufficient scaled pivots, bounded growth,
factor symmetry and seeded backward-action checks. With each
grounded candidate λ the first predeclared bracket
λ(1±1e-4) passed both orderings with one negative level below
and two above. Wider brackets were therefore unnecessary.

| g | root | disturbance | numerical gap | max relative scalar disagreement | index half-width |
|---|---:|---|---:|---:|---:|
| 6 | 0 | base | 1.94844505834e-6 | 6.54e-11 | 1e-4 |
| 6 | 0 | 10% | 1.95959770555e-6 | 7.07e-11 | 1e-4 |
| 6 | 1 | 10% | 2.83400707623e-6 | 1.09e-11 | 1e-4 |
| 6 | 1 | base | 2.86670491363e-6 | 1.23e-11 | 1e-4 |
| 7 | 0 | base | 1.93458177488e-7 | 3.08e-10 | 1e-4 |
| 7 | 0 | 10% | 1.91034957672e-7 | 2.99e-10 | 1e-4 |
| 7 | 1 | 10% | 2.84615752311e-7 | 1.19e-10 | 1e-4 |
| 7 | 1 | base | 2.89844752636e-7 | 1.27e-10 | 1e-4 |

The minimum accepted scaled pivot was 2.743e-6; maximum scaled pivot
1.569. Maximum relative factor symmetry discrepancy was 6.34e-17
and maximum tested relative action discrepancy 1.38e-16.
Maximum sparse factor nonzero count relative to input matrix count
was 1.636. These are robust numerical consistency diagnostics under
the declared guards. Random action tests and pivot thresholds do not
provide worst-case factor error bounds or a mathematical proof of
the signs. The numerical index bracket is distinct from the scalar
agreement interval. It does not exclude very close unresolved modes
inside that bracket. No rigorous certificate or universal gap
solver admission is claimed here.

## Resources and decision

One fresh process per native fixture, nice 10, one BLAS thread,
3 GiB VM cap. g6 timed gap plus both orderings' endpoint counts
took 1.46–1.52 s (median 1.489 s). g7 took 15.22–23.73 s
(median 18.995 s), max process RSS 315,124 KiB. Total measured
worker workload 82.902 s. These times combine four independent
scalar solves plus four numerical endpoint counts. They omit input
verification and load, as explicitly recorded in the protocol.
The g6 memory metric has the same inherited preparation floor
(154,432 KiB) noted in the D01-R2 benchmark. All eight inputs
fit within the cap. No g8 task or release.

For E6 review, a versioned supplement may use this method as an
independent numerical reference on the tested native domains.
The frozen E6 output status and native code are unchanged.
Broader regimes and ill-conditioned/pole-adjacent graphs remain
subject to explicit withholding and separate validation. Exact
arithmetic or a rigorous factorization perturbation certificate
is a separate opportunity to strengthen the index evidence.

## Replay

From this directory:

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
ulimit -v 3145728
sha256sum -c GAP-EVIDENCE.sha256
python verify-gap.py
nice -n 10 python gap_index.py --native-root /path/to/verified/native/mg-rel-05 --benchmark benchmark-large.json --output /disk/path/new-gap.json --minutes 20
python verify-gap.py /disk/path/new-gap.json
```

The optional replay verifies exact native input identities, original
count statuses and new bounded numerical scalar agreement. Time,
RSS and factor timings are machine dependent. New negative outcomes
remain separate evidence.
