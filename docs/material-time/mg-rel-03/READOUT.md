# MG-REL-03 — mixed growth and local lineage memory

## Question and method

This iteration follows the scoped MG2-G1 geometry pass and negative MG2-G2 matter-improvement screen. The [frozen protocol](PROTOCOL.md) tests independent mixing and a local memory label inherited from the edge's creating substitution. Both use the same D/T gadgets, growth budget, uniform edge selection and degree-preserving disturbance. A correlated history is compared with its actual type sequence shuffled within size blocks, holding exact composition fixed.

The [larger-size addendum](ADDENDUM-01.md) was frozen after the breadth results, before new histories at generation 7. A further [memory-strength addendum](ADDENDUM-02.md) freezes a fresh q grid and a [focused spectral addendum](ADDENDUM-03.md) defines the large-window lineage depth test. Original gate thresholds and source bytes are preserved.

![Composition and lineage trap diagnostics](diagnostics.png)

Error bars are percentile bootstrap intervals across six independent histories. The three panels distinguish effects of composition, paired local ordering at equal composition, and the size of the smaller-side bridge cuts. The plot is reproduced by [plot.py](plot.py).

## Broad independent substitution screen

All 336 scheduled cheap independent-mixing rows are recorded. At 37,326 vertices, the following are whole-history mean trap fractions:

| Nominal p(D) | F64 baseline | After 10% net edge change | Cheap-qualified histories (of 6) |
| ---: | ---: | ---: | ---: |
| 0 | .909125 | .894725 | 0 |
| .25 | .822385 | .805730 | 0 |
| .50 | .677767 | .658290 | 0 |
| .75 | .422190 | .409527 | 0 |
| .90 | .194101 | .188184 | 1 |
| .95 | .102935 | .101015 | 2 |
| 1 | .000375 | .001983 | 5 |

The strong finite dependence on composition survives graph perturbation; even a 5% T mixture produces substantial F64 compared with the pure D endpoint. At p=.75, .90 and .95 the original G1 volume-fit prerequisites are often unavailable at g5. Do not equate missing volume windows with disproving stability.

The full depth stage completed its 40 selected candidate and T/random control rows. At p=1, five of six new histories pass the full G1 screen; the sixth is unavailable. No interior p qualifies for the original full G1 stage. No adjacent verified interior region is established under that protocol, so its independent confirmation branch remains gated. [Primary results and gate details](results.json).

## Exploratory lineage ordering at equal composition

All 288 scheduled cheap paired rows were recorded at q=.75 across p=.75/.90/.95. The positive benefit means F64(shuffle) − F64(lineage).

| p | 37,326 baseline mean | After 10% net change mean | 95% paired interval after change |
| ---: | ---: | ---: | --- |
| .75 | .132839 | .122698 | [.114758,.129231] |
| .90 | .061025 | .054564 | [.045232,.063896] |
| .95 | .031881 | .029640 | [.024000,.036839] |

At p=.75 all six initially screened paired histories exceed +.10 after change. It is a benefit at equal realized gadget counts, outside the prior unsuccessful Gibbs-selection mechanism. The full geometry claim is still gated. The parent type tag and q are prescribed extra local state and probability, not a mechanism deriving the D/T composition. The observed mean p depends on finite lineage history.

## A1 — independent larger-window depth

All 420 cheap rows through generation 7 (223,950 vertices) completed. At the newly frozen g6/g7 diagnostic window, the cheap qualification counts are T 4/6, p=.75 6/6, p=.90 6/6, p=.95 6/6, D 6/6. This resolves the original volume-window availability obstacle in the new finite size range. Even T often meets those cheap criteria, making independent spectral/low-mode trap distinctions essential. The original g5/g6 gate remains unchanged.

For the six fresh p=.75 lineage histories, both lineage and composition shuffle pass all cheap g6/g7 criteria 6/6. Mean paired F64 benefit at g7 is .128695 before and .119527 after 10% perturbation. Whole-history interval after perturbation [.111606,.126899]; all six exceed +.10 (range [.104720,.131556]). At g6 the same fresh histories give mean .112210 after perturbation, one individual pair below +.10. This is a reproducible finite-model trap statistic. At g7, mean volume exponents dH for lineage/shuffle are 2.079/2.057 baseline and 2.060/2.044 after 10%; exit exponents dw are 2.654/2.609 baseline and 2.640/2.606 after 10%. The paired branches retain similar volume and exit exponents. A lower trap fraction alone is insufficient to pass the full scale and spectral gate. This is not yet a full larger-window G1 success. [Extension results](extension-results.json).

## A2 — independent multi-scale audit

The independent adjacency-list bridge algorithm verifies 216 lineage/shuffle graph observations and reproduces all recorded F16/F64 counts. Small graphs also pass direct edge removal and component-union checks. It confirms the effect is present over larger cutoffs, rather than solely below the F64 cutoff.

At g7 (six fresh paired histories, after 10% change):

| Smaller-side cutoff R | Mean paired benefit F_R | 95% interval |
| ---: | ---: | --- |
| 16 | .045652 | [.042765,.048712] |
| 64 | .119527 | [.111793,.126948] |
| 256 | .185640 | [.172427,.198090] |
| 1024 | .222773 | [.204003,.241130] |
| 2,239 (~1% N) | .229818 | [.202736,.253263] |
| 11,197 (~5% N) | .241745 | [.212405,.275683] |
| 111,975 (~50% N) | .058111 | [-.048785,.176383] |

The paired reduction of the bridge-cut union extends to about 5% of the graph. The half-graph cutoff has unresolved interval sign. This supports a multi-scale small/medium trap-burden change, leaving global bottlenecks and mode localization unresolved. [Independent trap audit](trap-audit.json).

A separate snapshot audit validates all 1,044 original+extension graph snapshots, 522 actual perturbation pairs and 102 exact matched size blocks, including graph hashes, per-node degree, connectivity and net edge counts. [Snapshot audit](snapshot-audit.json).

## A3 — fresh memory-strength grid

All 480 scheduled cheap matched observations completed. At fixed nominal p=.75, fresh histories yield:

| Inheritance q | Mean realized D share | F64 benefit after 10% net change | 95% interval | Histories ≥.10 |
| ---: | ---: | ---: | --- | ---: |
| 0 | .750 | .002822 | [-.004912,.011377] | 0/6 |
| .25 | .749 | .027246 | [.016182,.040084] | 0/6 |
| .50 | .750 | .062521 | [.054261,.070116] | 0/6 |
| .75 | .780 | .104931 | [.099484,.111165] | 5/6 |
| .90 | .795 | .095438 | [.070099,.121993] | 3/6 |

The q=0 control is consistent with no paired effect. The mean benefit rises through .75 on the tested grid, then is smaller and more variable at .90; overlapping intervals and changing realized D shares preclude identifying an optimal q. Each pair has identical realized composition. The q=.75 result is favorable but the independent g6 sensitivity interval straddles the +.10 screen threshold, in contrast to the earlier p=.75 grid and g7 confirmation. The multi-scale audit shows favorable mean differences at R=256 and R=1024, with all controls and uncertainty retained.

[Memory grid](memory-results.json), [independent memory snapshot audit](memory-audit.json). All 480 snapshots, 240 perturbation pairs, 120 exact block matches and 120 large trap-count records independently pass.

## Exact local label dynamics

The [conditional-drift derivation](DERIVATION.md) shows that the active D-tag fraction has conditional expected increment 6(1−q)(p−x)/(M+5). Starting with a Bernoulli(p) root label gives ensemble mean p at each stage, despite finite-history composition differences; correlation along a lineage attenuates as q^ell. At q=1 the root tag persists. This identifies the added local memory and why its effect must be judged at the same actual composition. It does not derive trap fractions or an endogenous p. The [exact rational enumeration](derive_control.py) verifies the formula in 2,952 cases, with [result](derivation-control.json).

## A4 — focused large-window spectral depth

All 72 g6 spectral/projector/control tasks and all 12 g7 tasks for history 101 completed (**84/144**). Three g7 history-102 spectra were operationally interrupted and 57 other g7 tasks remain pending. The first large history meets the full two-size screen in both lineage and composition shuffle, so neither branch meets its required four-of-six denominator at this checkpoint.

At g6 all six matched histories have computed rank-16 projectors. The mean PR benefit (lineage minus shuffle) after perturbation is +.066423, 95% interval [.032497,.108278]. The mean low-mode share in F64 traps decreases by .102789, interval [.089336,.114988]. At g7 history 101, both branches retain 13.25 octaves before/after perturbation, and T 11.25, with random controls 1.0. After perturbation the lineage rank-16 PR is .743866 and low-mode trap share .253270, compared with .643872 and .368517 for shuffle, respectively. All available complete projector diagnostics are measured with unchanged rank and solver criteria.

This supports evidence of reduced low-mode trap occupation and greater mode participation at matched composition, while both branches can pass the measured one-history larger-window screen. The incomplete larger-window gate remains OPEN. [Focused spectrum/mode results and pending keys](depth-extension-results.json), [operational scheduling record](A4-EXECUTION-ORDER.md).

## Current decision

The original interior gate remains unresolved (not qualified at the frozen g5/g6 window). The new cheap g6/g7 screen demonstrates finite-range positive scaling fits for the tested mixtures. More importantly, explicit local lineage memory produces reproducible matched-composition improvement in bridge-cut trap fractions, independently repeated at greater size and extending beyond small traps. This is a promising organizational mechanism within the imposed grammar and tags. It has not yet established a full stable mixed-geometry gate, endogenous selection of p or q, physical spacetime geometry or common propagation.

Reproduction commands from this directory, preserving incremental result files:

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python run.py primary --workers 3 --budget 420
python run.py lineage --workers 3 --budget 420
python run.py depth --workers 3 --budget 720
python analyze.py
python extend.py --workers 3 --budget 540
python analyze_extension.py
python trap_audit.py
python audit_snapshots.py
python memory.py --workers 3 --budget 300
python audit_memory.py
python depth_extension.py run --workers 3 --budget 720
# First session: g6 completed after reordering, resume only pending g7 work
python depth_resume.py --generation 7 --workers 3 --budget 1200
python analyze_depth.py
python plot.py
~~~

Flow graph: [coordinator iteration](https://github.com/clickbytes/clickbytes/blob/main/physics/MIDDLEGROUND_MG3_FLOW.md) · [machine-readable checkpoint](FLOW.json). Every numerical stage has its separate source protocol and code, and its individual records and failure logs are retained.

## Session checkpoint

Primary cheap 624/624, primary full 40/40, A1 cheap 420/420, A2 independent bridge 216/216, A3 cheap 480/480, A4 84/144. The 1,524 graph snapshots were independently checked (1,044 original+extension and 480 memory grid). Native STO suite 212 passed, 2 skipped; final document link check passed. All workers have stopped. [Session inventory](SESSION.json) and [artifact hashes](artifact-manifest.json) retain the exact resume state.
