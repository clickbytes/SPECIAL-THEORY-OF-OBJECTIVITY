# E4-R01 · Paired refinement ranking

**Proposed, analysis only, 2026-12-20.** This result-blind clarification
of the [E4 protocol](PROTOCOL.md) requires independent review and a
coordinator freeze before use. No real pilot outcomes, real candidate
edges, confirmation histories or blind histories entered this review.
The [preflight](e4_preflight_839.py) reads only the released design plus
synthetic controls. The [replacement helper](e4_paired_edges.py) has no
file access. It changes no scheduler or released code.

## Why this matters

[Aggregate helper](phase_analysis.py) divides only the benefit by 0.10.
Using root-gap changes of 0.08 then 0 and benefit changes of 0 then 0.02,
the legacy ranking takes the second edge. Scaling both takes the first.
It also receives no history identifiers.

[Record helper](pilot_geometry_review.py) does normalize both components,
but the [adapter](pilot_geometry_adapter.py) sets a=b=epsilon and the
helper groups by a and b. This separates adjacent epsilon values into
distinct groups. Generation is absent from the cell key. Later rows
overwrite earlier sizes. Missing F64 values are subtracted before the
missingness check. A partial set of histories suffices for a score.
See [synthetic evidence](e4-preflight-839.json) and regression tests.

## Proposed exact convention

1. Verify state ID, task, release code hash, output manifest and artifact
   hashes before adaptation. Check matched shuffle uses candidate as its
   source. Do not rely on the analysis helper to validate provenance.
   Retain all 125 cells and g3–g6 in phase reporting. Require the complete
   regular 11 × 11 grid at g6 for ranking, the largest common pilot size.
   Historical off-grid cells, any extra g7 outputs and pure references
   remain separate controls. Use the regular grid only to avoid adjacency
   changing with irregular historical points.
2. Require 7,744 regular-grid g6 records, each uniquely indexed by percent
   q and epsilon, history 201–208, root 0 or 1 and candidate, matched
   shuffle, identity or balanced arm. Require normalized TD alias A, uniform
   edge, single edge, computed state and verified finite active D share
   and disturbed F64 in [0,1]. Any missing, duplicated, off-grid, wrong-size
   or blocked input stops ranking. Retain the reason and review missing
   outputs separately. Never silently omit a pair or single arm.
3. For each history h at a node i define m = 2x−1 from candidate active
   share x. Use signed G = m(root 0) − m(root 1), following the existing
   record helper. B is the arithmetic mean across roots of 10% rewired
   F64(shuffle) − F64(candidate). For each horizontal or vertical neighbor
   j separated by 10 percentage points, calculate the median of
   |G_j−G_i|/0.10 and |B_j−B_i|/0.10 within history. Then take the median
   over the eight paired scores. Even medians average both central values.
   Use exact rational arithmetic on decimal input representations.
4. Sort all 220 edges by decreasing score, then ascending ordered endpoints
   (q1,e1,q2,e2), with the smaller endpoint first. Take the first two even
   under ties. Preserve all component scores by history and report ties.
   A flat surface has no discriminative signal even if the lexicographic
   rule returns two edges. The next freeze must enumerate endpoints,
   midpoints, in-range five-point offsets and fixed controls per protocol,
   deduplicate them and pin hashes before confirmation. This helper ranks
   edges only.
5. Keep zero variance separate from unresolved Binder denominators. For
   paired opposite pure roots, the mean order is zero, root gap is −2
   and each root Binder is 2/3, while the mean-order Binder is undefined.
   A constant curve cannot identify peak, crossing or model preference.
   Use [diagnostic controls](E4-PHASE-DIAGNOSTICS-ADDENDUM.md), shared
   whole-history resampling, simultaneous intervals and held-out size
   checks before interpreting any feature. No real surface is inferred here.

## Reproduction from MG5

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
python e4_preflight_839.py
python -m pytest -q tests/test_e4_preflight_839.py tests/test_e4_paired_edges.py
```

## Preflight outcome

Verified design only, with 8,000 growth IDs across 125 parameter pairs
and 32,000 expected generation records for g3–g6. There are 21 grid cells
with q=1 or epsilon=0 where a homogeneous root cannot innovate. Keep
these controls even when centered correlation is undefined.

On a synthetic full regular grid with one history the old record helper
ranked 110 of 220 expected edges, including zero epsilon edges. Inserting a
synthetic g3 observation before or after a g6 record changed the top score
from 0 to 3. Missing disturbed F64 raised TypeError. The proposal requires
eight complete histories and a single generation. All 13 tests passed,
including flat ties, opposed paired changes with zero marginal medians,
missing inputs and invalid statuses. The record-level controls demonstrate
why external state and artifact validation remains a prerequisite.
