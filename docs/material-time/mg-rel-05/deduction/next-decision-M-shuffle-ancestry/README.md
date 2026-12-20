# The ordinary ordering signal tracks parent→birth persistence

**Evidence status: exploratory secondary of frozen independent validation.** No new histories, no altered primary decision. The [frozen ancestry readout](PROTOCOL.md) and [composition addendum](COMPOSITION-ADDENDUM.md) precede independent outcome access. The [32-history validation](../next-decision-M-shuffle/README.md) established a large shared F64 ordering benefit at q=.50, ε=.25 even under identity and both shuffle controls. The genealogy explains a plausible common feature.

At g6, source parent→birth agreement is .8584–.8587 for candidate, .8594–.8597 for balanced, and .87424 for identity (both roots). Identity analytic agreement is .875. The own exact and age-stratified shuffles reduce agreement to .5096–.5118.

| Rule/control | Pooled agreement source−shuffle | Pointwise 95% interval | History-level Pearson with F64 benefit |
|---|---:|---:|---:|
| Candidate exact | .34732 | [.34254,.35161] | .7083 |
| Candidate age | .34715 | [.34308,.35077] | .6599 |
| Balanced exact | .34785 | [.34295,.35210] | .7222 |
| Balanced age | .34791 | [.34389,.35147] | .6844 |
| Identity exact | .36318 | [.35840,.36735] | .7342 |
| Identity age | .36461 | [.36034,.36824] | .7078 |

Both root arms preserve identical physical-slot genealogy because parent selection and edge count progression are topology independent. The ancestry parent index is t−age_t. The data support parent-type persistence as a common explanatory feature, but the history-level correlations are exploratory and do not establish causal mediation. Ancestor agreement at levels 2,4,8 and same-type run length are retained in the [full records](validation-ancestry.json). All intervals use whole-history paired resampling.

## Cumulative versus active composition

For every event y_t birth D bit, A_t selected parent D bit, active count changes by 6y_t−A_t. The [proof](COMPOSITION-ADDENDUM.md) shows that exact parent→birth transition counts per chronological block fix both terms and hence active composition at every endpoint. Ordinary exact/age shuffles only guarantee exact birth counts.

The [composition audit](validation-composition.json) verified 2,304 exact endpoint active/birth count identities across all validation arms, roots and g3–g6. At g6 the mean absolute active D-share difference source versus own matched shuffle is .00115–.00137 across the six comparisons. Exact active count equality occurred only 0–2 times among 64 root pairs per comparison. Thus the shuffles change active composition slightly, even as cumulative births match exactly. Preserving both active and birth composition plus parent transition counts is a stronger prospective control.

[Known pilot ancestry](pilot-ancestry.json), [pilot composition](pilot-composition.json), [validation ancestry](validation-ancestry.json), [validation composition](validation-composition.json). No main release opened.

```bash
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
ulimit -v 3145728
python ancestry.py --cohort validation | cmp - validation-ancestry.json
python composition.py --cohort validation | cmp - validation-composition.json
sha256sum -c EVIDENCE.sha256
```
