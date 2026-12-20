# E4 geometry benefit approximately collapses by flip probability

**Exploratory outcome on eight previously observed histories.** The
complete E4 grid was already read when the [analysis](PROTOCOL.md) was
registered. At the same symmetric identity flip probability
f=(1−q)ε, all 89 nonzero-f pair comparisons have mean absolute
differences no larger than .013724. A joint max-deviation band for two
pairs excludes zero (see below). The degree-four f-only model and an
extension adding copy-opportunity terms predict held-out history and
parameter-group measurements with virtually the same error.
This is a candidate one-parameter description over the finite grid.

![E4 paired benefit plotted against effective flip probability](flip-rate.png)

The zero-f limit is exact on this pilot (21 cells). Two f=.5 cells
have mean benefits −.00490 and +.00117. This agrees descriptively
with the topology-free [identity exchangeability null](../next-decision-M-identity-ancestry-null/README.md)
at that probability, which does not by itself establish the candidate
law. The f=1 point is −.06650. Maximum mean benefit lies near f=.06–.07.

| Model | Held-out pooled root/history RMSE |
|---|---:|
| f-only polynomial | .0373572 |
| f and copy-opportunity terms | .0373901 |

The difference of mean squared errors, extended minus f-only, is
+2.46e−6, pointwise paired eight-history bootstrap interval
[−1.13e−6,+5.91e−6]. Each prediction leaves out the entire f group and
the measured history, training only on remaining cells and seven
histories. Because training folds overlap and only eight histories
exist, treat this interval as descriptive, not calibrated transfer
evidence. The model contains four powers of f through degree four
and, in the extended case, three fixed additional terms.

Same-f comparisons retain all eight blocks and candidate's exact
matched shuffle. Two of 89 exploratory simultaneous intervals resolve
a difference: (.10,.10) minus (.70,.30) at f=.09, −.01014
[−.01969,−.00060], and (.20,.20) minus (.80,.80) at f=.16,
−.00567 [−.00884,−.00249]. Both preserve the direction across all
eight histories. This motivates a targeted test of these two equal-f
pairs because a perfect collapse does not follow. The strongest
mean difference (.40,.10) minus (.90,.60) at f=.06 is +.01372,
interval [−.00783,.03528]. Paired bootstrap uncertainty at n8 is
potentially undercovered, and all points were previously observed.
Do not declare additional mechanisms on this basis.

[Code](rate.py) reads authenticated [E4 raw rows](../next-decision-E4-joint-null/full-readout/rows.csv.gz).
All exact block D counts are checked. [Result](result.json) stores
every paired observation, prediction, interval and loss. Run
python rate.py to regenerate and compare output bytes, then
python plot.py to render the chart. [Hashes](SHA256SUMS).
The next prospective transfer should compare the selected equal-f
pairs at new histories with matched exact/age controls, testing
the possible residual effect across size and rule, with an explicit
practical equivalence margin. No release or U-level promotion.
