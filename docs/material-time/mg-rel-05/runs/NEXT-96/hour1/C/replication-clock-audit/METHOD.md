# Two-cohort return audit

## Separation of training and scoring

The [study](../../Q/replication-clock/PROTOCOL.md) reuses the A4r2 graphs.
Their gap and bridge measurements were already available. The split is
by whole history and concerns short return curves only. Each history has
two roots, two arms and two source cohorts. Training histories 1–32 do
not overlap with scoring histories 33–128.

[Git inspection](seal.py) found exactly 32 training NPZ records and no
scoring records or score tables at the [training seal](seal.json).
Each committed record hash was checked against the sealed training
file and local content. The committed evaluator and protocol were
checked byte for byte. The code review found that training requests
only the first 32 records. The scorer loads the fixed factors, validates
training hashes and then requests the other 96 records. This verifies
the recorded separation. A Git tree cannot prove what files an operator
may have inspected outside the committed procedure.

The source entropy words are [0x4e394358, h, c] with c=0,1. The
bootstrap uses [0x4e394358, 0, 9]. Growth uses a separate 0x4e394135
namespace. [The seed and fixture check](synthetic.py) regenerated all
256 source arrays independently, checking bounds and sampling without
replacement within each cohort. The same eight vertex IDs are paired
across arms and roots within each cohort. Reuse across cohorts is
possible and does not create independent observations.

## Numerical controls

[Eight cases](synthetic.json) on a path, cycle, grid and branched graph
included partial and complete source overlap. The joint sparse
Chebyshev evaluator agreed exactly with separate ARC-C1 calls on this
machine. Direct dense eigenfunction evaluation of the same localized
returns differed by less than 3.80e−15 across 61 trial factors,
four ticks, three processes and two cohorts. Lazy returns at fractional
steps use adjacent-step mixtures. Signed wave returns use displacement,
so squaring occurs only when evaluating the loss.

The [independent graph replay](graphs.py) targets h1, h32, h33 and
h128. It scans the untreated incident edges directly through g3 and
applies the recorded switches to the actual edge arrays. It then
grows control, short and far graphs together using [the independent
continuation kernel](../continuation/kernel.py). This directly tests
the coordinator's second-endpoint ownership shortcut. The audit uses
the selected exchanges as inputs. It does not repeat the optimizer.

## Statistics

The [recalculation](stats.py) does not import the primary clock code.
It checks each NPZ hash, the source record's hash, identity, namespace,
freeze digest, required dimensions, source choices and gap alignment.
Training minimizes the ratio of Euclidean norms over all paired
history-root-tick entries, equivalent to normalized RMS. Agreement is
checked over the entire 61-point grid including separation and tie
rules. [All six fits](train-check.json) selected grid index 20 (unity).
The largest discrepancy was 1.78e−15 or less.

Within each scoring history we sum squared prediction errors and
squared target values across roots and ticks. Index-based resampling
draws whole histories together 20,000 times and computes the square
root of the ratio of summed errors to summed targets. This differs in
implementation from multiplying by a count matrix. The same draw
indices serve all processes, cohorts and alternatives. Percentile
limits are central 95% marginal and central 1−.05/18 simultaneous
intervals. They condition on the already locked training factors.
Coverage is nominal and the extreme quantiles have only about 28
bootstrap draws per tail.

A fixed factor of one and a unity baseline are the same prediction.
Their identical losses say nothing about whether an untested alternative
would differ. The identifiability diagnostic checks a grid separation
on training data. It is not evidence that rescaling improves transfer.
