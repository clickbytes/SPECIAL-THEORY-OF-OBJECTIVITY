# Disposable g9 benchmark and forecast

At 10,077,696 edges the pooled passive predictions are ΔB/M = −0.000008682151 and ΔU = −22.45789. The [six target values](prospect.json) are analytic extrapolations from g3. No g9 endpoint score was retained. No g9 inference was performed.

The [benchmark protocol](PROTOCOL.md) was written and hashed before the disposable run under Q's earlier approval. Code and protocol were present locally before execution. The later instruction to commit the transform before new draws arrived after the benchmark had started. The recorded code hashes document what ran and cannot establish a pre-run Git commit. All disposable streams are excluded from future inference.

The [driver](prospect9.py) changes the reverse solver's signed integer type from 64 to 128 bits in a temporary build. A bound for the largest intermediate is max(M³, 2 × (number of replacements + 1) × (2M)²), approximately 1.64 × 10²¹, beyond the signed 64-bit range. The path length can increase by only one cut per replacement. This bounds the count of terminal offsets, and each offset is at most 2M. Slot indices and vertex degrees still fit in 32 bits. The compiler checks all relevant structure sizes. The [measurement log](resources.json) records the generated C++ source hash, temporary binary size and VM preflight. The 16 g7 and g8 absolute cut totals agreed with direct low-link reconstructions.

| Paired archived start | Wall seconds | CPU seconds |
|---|---:|---:|
| h12 | 7.699 | 7.429 |
| h20 | 6.621 | 6.617 |

The one-thread process used peak RSS of 844,136 KiB and peak address space of 896,212 KiB. It ran under a 3 GiB VM limit and 120 CPU-second cap. Time includes g3 intake, untreated forward growth and reverse passes at g7–g9. Independent prefix checks are outside the future per-pair projection.

The planning model first clears 90% family resolution at 128 complete repetitions, with an approximate lower power of 93.94%. That design projects to **657 wall minutes** and 634 CPU minutes on the measured host before extra verification. This exceeds the current time window. The planning model uses an empirical proxy for U variability and a 25% contingency. Both hardware throughput and variance can differ in a new run. Any further validation needs a fresh namespace, independent resource approval and a locked scoring plan.

[Receipt](receipt.json). From B under the original one-thread settings and 3 GiB VM cap, run `python g9-plan/prospect9.py` to verify inputs and recalculate the forecast from retained timing. Existing resource records are reused. The original invocation generated the temporary 128-bit source from [the archived solver](../B3/tree.cpp).
