# Matching length while changing where links cross

Two four-slot exchanges with cancelling length changes gave legal eight-slot interventions for both roots of all 32 archived histories in the middle and far bands. This establishes feasibility on these controls. No treated spectral or transport response was measured.

The [algorithm](cancel.py) and [protocol](PROTOCOL.md) were frozen at cb04632c. The [evidence table](eligibility.csv) covers all 192 graph-band cases. Every successful case used the first available untreated mode. No paired-join cap was reached. The archive is the same one used for [the previous designs](../../Q/cut-matching-r2/README.md), so the increased coverage is a design diagnostic on reused graphs. No prospective yield or causal effect is estimated.

| Band | T roots / 32 | D roots / 32 | Both roots / 32 | Prior R2b both / 32 | Median absolute Z span / untreated Z | Exact Z roots |
|---|---:|---:|---:|---:|---:|---:|
| 2–4 | 30 | 30 | 28 | 0 | 23.12% | 2 |
| 5–9 | 32 | 32 | 32 | 5 | 10.62% | 7 |
| ≥10 | 32 | 32 | 32 | 8 | 3.05% | 22 |

The short cases h1 D, h2 T, h8 T and h32 D remain unresolved. No compatible joins occurred for h8 T. The other three had disjoint candidates but no legal witness in the tested orders. The 50,000 sampled blocks exclude untested pairings. Z was a diagnostic, with no filtering. Both roots had Z span at most 10% in 0, 8 and 20 histories respectively across short, middle and far. Equal lengths do not ensure equal bridge summaries.

## Construction and checks

For each candidate four-slot block compute the signed vector of changes in the number of inserted edges at each untreated distance. Orient the two possible arms so that the first nonzero change is positive. Two disjoint blocks with the same oriented change can be combined with opposite signs. The length changes then cancel at every distance. The total crossing count changes by the difference in their oriented changes on the fixed partition. All sixteen endpoints are distinct. The pairing uses the same eight deleted oriented slots for the two arms. Different bands use different slots.

For example, the h1 T far witness joins proposals 513 and 862. It exchanges second endpoints on slots 13, 64, 87, 113, 127, 139, 163 and 213. Both inserted-length lists are 11, 12, 13, 14, 14, 15, 17, 17. The untreated cut has one crossing. The two paired arms have three and seven crossings. Their Z difference is 0.73% of untreated Z. [All witnesses](witnesses.json) give the untreated cut, proposal labels, unchanged slot tags, arm-specific switches and lengths, crossing counts and Z values.

The [independent replay](verify.py) rebuilt all 188 witnesses from the original PCG64 proposal indices using breadth-first distances. It checked the nonzero histogram changes and exact cancellation, all 1,504 intermediate graphs, and crossing counts. A separate dense generalized eigensolve on the small 174-vertex untreated controls verified the first-mode sweep partition and its optimal conductance among eligible prefixes. No treated operator was computed. The primary run also checked Z via direct bridge deletions.

[Summary](summary.json) · [Receipt](receipt.json) · [Frozen source manifest](FREEZE.sha256)

From MG5 use one BLAS thread and a 3 GiB virtual memory limit.

~~~bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
dir=runs/NEXT-96/hour1/A/cut8
sha256sum -c "$dir/FREEZE.sha256"
python "$dir/cancel.py"
python "$dir/verify.py"
~~~

The next test would freeze the far-band first-mode intervention, retain all prospective failures and evaluate a response on independent graphs. A change in the crossing count also changes other routes, so even exact length matching cannot isolate one mediator.
