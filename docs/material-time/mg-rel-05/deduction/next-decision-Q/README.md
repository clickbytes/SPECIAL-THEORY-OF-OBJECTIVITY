# Q — planning adverse-event coverage

20 December 2026. **Exploratory design calculation.** The [paired archive](../size-transfer/README.md)
contains five g6 histories where the far-link gap falls below the short-link gap.
The exact pointwise 95% binomial interval on the occurrence fraction is
[0.01280, 0.08880]; the estimate is 0.03906. At these probabilities, 32
independent histories have respectively a 66.2% or 27.9% probability of
containing zero reversals (lower endpoint or point estimate).
The chance of observing five or more reversals reaches 90% at 623 or
203 histories, respectively. Ten reversals require 1,107 or 362.
These calculations assume independent histories and a fixed occurrence
probability under the same intervention. Selection of another edit,
grammar or size can change the probability. The interval describes
uncertainty in the archive proportion. It does not bound a new design's
probability. The event-count calculation gives no power guarantee for
classification, sensitivity, calibration or a predictive improvement.
Keep the continuous paired loss as the principal feasibility endpoint.
If adverse outcomes are sparse, report the counts and uncertainty.
A deliberately enriched sample requires a separate sampling design
for population inference. No family 51 or 52 results were accessed.

## Replay

From this directory, using the published size-transfer archive:

```bash
OPENBLAS_NUM_THREADS=1 python reversal_planning.py | cmp - reversal_planning.json
sha256sum -c SHA256SUMS
```

Source revision: 4bab61c2b30f3debc957f62a81b36c5827db11b6.
Next unresolved question: whether a predictor based on the untreated
graph improves paired forecast loss, with sufficient adverse examples
for an independent directional assessment.
