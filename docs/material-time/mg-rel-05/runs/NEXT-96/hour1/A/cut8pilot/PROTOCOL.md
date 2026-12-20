# Exploratory far-band cut intervention

The [eight-slot archive study](../cut8/README.md) found witnesses on both roots of all 32 archived far cases. This pilot uses 16 independent fresh paired histories h1..16, PCG64 SeedSequence([0x4e394138,h,s]), decimal 1312375096. Streams 0..3 retain REC05 parent, inheritance, innovation and sorted-neighbor ordering, shared across T and D roots. No earlier history is reused. Keep every failure, no replacement or outcome-dependent tuning. The pilot has no confirmatory status.

Grow the asynchronous T/D generator with q=.50 and ε=.25 to g3. Use only the first untreated Fiedler sweep partition from the archived [algorithm](../cut8/cancel.py). If unavailable, record failure. Search only far (every inserted length ≥10 hops). Reuse the frozen block search with fresh proposal SeedSequence([0x4e394351,32×1312375096+h,root,2]), 50,000 sampled blocks and 50,000 joined pairs at most. Take the first legal witness without Z filtering. The two arms use identical eight oriented slots, sixteen distinct vertices, identical inserted-length multiset, unchanged degree and slot tags, distinct crossing counts and connected simple prefixes. All choices for the two roots precede treatment measurement within a history. Retain the untreated graph and both passive arms. Carry control births, tags and slots through g3, g5 and g6. No active growth response, blind pool or additional search.

## Invariant and outputs

Initially assign each vertex its untreated cut side. Assign all four new vertices of every substitution to the side of the original first endpoint in the control. This endpoint is identical in each passive arm. Every internal motif edge and the first lead then lie within that side. The second lead crosses exactly when the parent crossed. Thus each arm retains its own boundary count for this inherited partition. Every old degree is unchanged by substitution and each arm adds the same internal degrees, so the two side volumes remain equal across arms at each checkpoint. They can grow over generations. Conductance is crossing count divided by smaller degree volume. The ratio of high to low conductance must therefore equal the g3 crossing ratio at every size. Verify exact integer counts and volumes at each checkpoint. An invariant failure blocks interpretation. The inherited partition is not reoptimized after intervention.

Keep all graph, tag, birth and inherited-partition hashes, exact side volumes, boundary counts, gaps, independent cut sums U and Z, and each complete bridge profile as a replayable graph plus a digest of sorted bridge slot, endpoints, volume and labeled vertex side excluding vertex zero. Report profile equality between arms. Every graph is reproducible from its recorded seed, selected exchanges and control stream. No graph with a technical failure can contribute to the pilot summary. Incomplete support limits descriptive summaries to complete pairs and withholds an overall directional verdict.

## Predicted direction and analysis

Primary g5 estimates are high/low geometric mean normalized gap and inherited conductance ratios, averaging log contrasts over both roots within each history. Predict gap ratio above one, conductance strictly above one by construction. Forecast g6 mean gap ratio above one and invariant conductance ratio. Failure of either directional point prediction is reported separately from uncertainty. For g3, g5 and g6 report positive/negative history counts, root geometric means, a 95% marginal percentile interval from 20,000 common paired resamples ([1312375096,0,8]), and exact two-sided sign-flip p under symmetry (absolute tolerance 1e−14). Holm-adjust the three gap p values. Conductance is a manipulation check without a p value. Report bootstrap uncertainty descriptively, never as confirmation. Also summarize changes in U, Z and profile matches. Matching lengths and degrees does not control every other cut or cycle.

## Reproduce from MG5

~~~bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
dir=runs/NEXT-96/hour1/A/cut8pilot
sha256sum -c "$dir/FREEZE.sha256"
python "$dir/cross.py"
~~~
