# Complete empirical-block power calculation for the primary E1 gate

**Method-development status.** The [frozen design](PROTOCOL.md) at 2431c335ba
implements the full H2 sample-mean and positive-bound criteria, H1 simultaneous
equivalence and exact eight-arm G1 success bounds. It uses no production
outcome in the synthetic check. Existing release/state semantics are unchanged.
The source is an authorized complete E1 summary when the coordinator later
provides it. Missing/pending/invalid arms prevent this power calculation.
Native G1 pass counts and eligible counts after the separate minority
composition criterion are both retained.

An outer simulation samples all four centered primary contrast columns as a
whole history vector. An inner bootstrap samples the outer empirical
multinomial counts over eight original support rows. This exactly preserves
the empirical resampling distribution of linear means, while avoiding
materializing n observations for every inner draw. The max-deviation
interval uses the native fixed bootstrap SE and simultaneous quantile logic
for the four primary columns. It combines continuous-family power (with
Monte Carlo uncertainty) and exact G1 marginals via a joint lower bound
without assuming independence. Declared alternatives, residual inflation,
the candidate sizes and all eight eligible G1 design probabilities must
be supplied explicitly.

In the deliberately synthetic n=32 example, 9,983/10,000 simulated
continuous families passed the complete gate (one-sided MC lower
.997451). Conditional G1 p=.95 implies .926195 marginal pass probability
for each independent-history arm and 29/32 required successes. The joint
bound is [.407007,.926195]; 90% joint power remains unresolved in this
hypothetical example. No actual design size follows. The full 100 million
inner bootstrap replicates executed in 71.36 seconds with process peak
935,840 KiB on one BLAS thread under the 3 GiB VM cap. Times and RSS depend
on the installed numerical libraries, load and batch size.

Four [tests](test_empirical_power.py) verify equivalence of weighted and
expanded sample means and intervals for 10,000 inner draws, strict decision
boundaries, missing/zero-variance/out-of-support input guards and exact
binomial critical counts. The support and design are deliberately synthetic
[inputs](synthetic.json) and [config](synthetic-design.json).
[Full benchmark receipt](synthetic-result.json). Sampled design power still
depends on the empirical eight-history support and selected design
alternatives, and is subject to Monte Carlo and pilot uncertainty. Statistical
validity of the final H-level decisions continues to depend on the registered
whole-history analysis and observation validity.

Reproduce from this directory:

```bash
bash replay.sh
```

Actual planning (only after the complete drained pilot review and external
design freeze) uses:

```bash
python empirical_power.py --pilot-summary /absolute/path/to/validated-complete-pilot.json --design /absolute/path/to/frozen-design.json --output /absolute/path/to/new-design-readout.json
```

The proposed readout is not a family release. If a credible design exceeds
99 currently reserved histories, document the namespace/schema and resource
extension before materializing any jobs. If it is underpowered, retain that
status. The [normal-model boundary diagnostic](../next-decision-Q-power/README.md)
explains why the power alternative must exceed the sample-mean floor.

Independent replay returned the same 9,983 continuous passes and bounds in
67.95 seconds with process peak receipt 159,744 KiB. The two high-water
receipts differ substantially, so they are retained as observations;
the lower value should not be used to increase concurrency without a
separate controlled process-memory benchmark.
