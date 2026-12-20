# E5 explicit-record adapter review

## Adapter behavior

`e5_record_adapter.py` accepts only an explicit JSON object with a `records` array; it does not scan paths or state. It reads the native probe row fields `task`, `generation`, `tag`, `n`, `radii`, `ball_volume`, `times`, `return_probability`, `msd_graph_distance`, and `sampled_effective_diameter_q90`. Root, tag, and non-grammar condition values remain separate grouping keys; rules A and B are retained. The fixed protocol masks are applied as written: radius at least 8 and ball volume at most N/10; time at least 8 and return probability at least 10/N; time at least 8 and MSD at most 0.1 times q90-diameter squared. Curves with fewer than four valid points are retained as unresolved, as are failed/missing records.

For each observable/group, it fits power or exponential radial/time dependence with a common rule exponent/rate or separate rule exponents/rates. It applies one training-only RMS prefactor per rule and observable, then fits one group-level shape intercept/slope; held-out graphs have no graph-specific parameters. Generations 3–6 train and 7–8 hold out. The output reports held-out point error and 10,000 resamples of whole histories. The same history draw carries both rules and all held-out rows in the stratum. Intervals describe conditional held-out error around the frozen training fit; training-model uncertainty is not refit inside the bootstrap.

## Synthetic fixture and checks

The fixture includes eight whole histories, both roots, both training rules, generations 3–8, and explicit failed and short-window rows. It exercises all three observables. The run produced six computed root-by-observable groups and retained 68 missing/short-window records. Assertions verified the missing statuses and that each model records zero held-out graph-specific prefactors. `py_compile` passed.

## Limits

- The adapter scores raw observable curves against raw radius/time. It does not yet build the full finite-size transformed `x` curves from independently estimated `dH`, `ds`, and `dw`, restrict comparisons to their exact common transformed domain, or perform the full H4 transfer analysis.
- Synthetic curves are noiseless and do not test E5 estimator error, finite-size saturation, held-out grammar C, or simultaneous familywise inference.
- The current bootstrap holds the training fit fixed. A later analysis can use nested whole-history resampling if pilot-calibrated uncertainty warrants its cost.
- RMS prefactor normalization is retained as a frozen training summary; exponent/rate fitting has a group-level intercept per rule so it can accommodate departures from that RMS level. No held-out graph contributes to either parameter.

## Reproduction

Synthetic fixture:

```bash
python docs/material-time/mg-rel-05/e5_record_adapter.py
```

An explicit record bundle may be passed with `--input path.json --output result.json`; it must contain a `records` array. The adapter does not read pilot data as part of this check.

Script SHA-256: `8182f9d9a842e9095599d87b108bc5c9366807d9f20892d578e91a6d5d299f8c`
Synthetic output SHA-256: `847b092ed73ab107ace8f281745d57ff8ffb312c5cea97057b175e9c9de5f1ed`
