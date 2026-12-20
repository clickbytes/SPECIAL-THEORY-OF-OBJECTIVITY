# More crossings of a fixed cut did not reliably speed up relaxation

The intervention raised conductance of the inherited partition by a geometric mean factor of 2.3965. The estimated g5 gap ratio was 1.0643, with half the paired histories showing a decrease. The mean direction prediction passed at g5 and g6. **The gap effect remains inconclusive.** These data do not establish equivalence.

The [protocol](PROTOCOL.md) and [code hashes](FREEZE.sha256) were frozen at 83db1985 before generation. All 16 independent paired histories were eligible, with 288 graph measurements, no replacements and no technical failures. Each root had two passive interventions on identical eight oriented slots, with exactly equal multisets of inserted lengths measured before intervention. All inserted lengths were at least ten hops. The untreated graph defined one Fiedler sweep partition before either pairing. The high arm has more crossings of that partition.

## Pilot summaries

The ratios compare high to low. Average log contrasts over both roots within each history and exponentiate the sample mean. Bounds are marginal 95% percentile intervals from 20,000 common paired draws. The exact two-sided sign-flip p values assume symmetry. Holm covers the three gap comparisons. The repeated sizes are linked.

| Size | Gap ratio [interval] | T / D root ratios | Positive / negative pairs | Raw / Holm p |
|---|---:|---:|---:|---:|
| g3 | 1.1669 [1.0187, 1.3601] | 1.1667 / 1.1671 | 11 / 5 | .05643 / .16928 |
| g5 primary | 1.0643 [.9283, 1.2553] | 1.0344 / 1.0951 | 8 / 8 | .48590 / .79437 |
| g6 forecast | 1.0739 [.9386, 1.2582] | 1.0506 / 1.0978 | 7 / 9 | .39719 / .79437 |

The g6 positive mean coexists with nine negative paired contrasts because their magnitudes differ. There was no requirement that a majority be positive. The g3 marginal interval and sign-flip test differ in this small pilot. Retain the registered p adjustment and the uncertainty. The high-minus-low mean U changed by −0.0670, −0.1021 and −0.2243 at g3, g5 and g6. Seven of the 32 root cases had identical complete labeled bridge-profile digests across arms at each size. [Analysis](analysis.json) also gives Z differences and root-specific conductance ratios.

## Exact inherited-cut invariant

Each new vertex inherits the side of the control parent's first endpoint. That first endpoint is common to all arms. The T and D replacements put every new edge within this side except the unique lead carrying the parent's second endpoint. That lead crosses precisely when its parent crossed. Thus each arm preserves its own crossing count c through growth. Every old degree remains unchanged in a replacement and the fresh vertices have total degree ten, all on the same side in every arm. The two degree volumes u and v therefore change identically across arms. This proves that high/low conductance for this inherited cut is always c_high / c_low. The checks cover every measured graph. The 16 paired ratios all exceeded one, with geometric mean 2.3965 [2.1210, 2.7644] at each size. This is a manipulation check.

Global λ₂ minimizes the Rayleigh quotient over all degree-centered functions. A two-valued function constant on each of the sides supplies only the upper bound λ₂ ≤ c(u+v)/(uv). Increasing that particular bound does not force the minimum upward. The inherited cut need not remain the optimizing partition or describe the slow mode. Other cycles, paths and partitions can change even when lengths agree exactly.

## A reversal with identical labeled bridge cuts

In [history 10, D root](h10.json), both pairings inserted lengths 13, 13, 15, 15, 15, 15, 17 and 17. Crossing counts remained seven versus three. A deterministic prediction proportional to this cut's conductance would scale the gap by 7/3. The actual gap was smaller in the seven-crossing arm at every measured size.

| Size | Volumes u, v | Common B | Common Z | Gap, three crossings | Gap, seven crossings |
|---|---|---:|---:|---:|---:|
| g3 | 191, 241 | 10 | 45,112 | .0044283024 | .0040364363 |
| g5 | 7,761, 7,791 | 655 | 451,953,512 | .0000447049 | .0000385502 |
| g6 | 48,251, 45,061 | 4,758 | 32,501,101,104 | .0000044929 | .0000038793 |

The [certificate with graph and profile hashes](certificate10.json) gives exact rational signs at g3 and g5. At thresholds 42/10,000 and 41/1,000,000 respectively, q(D−A)−pD has two negative directions for seven crossings and one for three, with no zero pivot. The common zero normalized eigenvalue counts toward these totals. These thresholds were chosen retrospectively. At g6 the independently solved ratio is 0.86343805, with relative discrepancies below 3.42×10⁻¹¹. The g6 spectral comparison is numerical. Its Rayleigh upper bounds are about .00030042 and .00012875 for the high and low arms respectively. Both exceed their actual gaps by a wide margin.

The g6 bridge equality was checked directly by a second decomposition. After removing every bridge, the vertex-component labels agree exactly and the lists of bridge slots and endpoints agree. Contracting components gives the same labeled bridge tree. Every induced bipartition therefore agrees. This single case refutes a deterministic increasing prediction based on crossing count under matched lengths, even with identical bridge partitions. It cannot determine the population mean effect.

The strongest paired decrease was h10, with geometric ratio .74591 over T (.64437) and D (.86344). The largest individual decline was [h3 T](h03.json), ratio .60547 with seven versus three crossings and different bridge counts (7,098 versus 7,103). [Independent numerical checks](reversals.json) include residuals, upper bounds and geometry diagnostics. These examples were selected retrospectively.

## Reproduction

The [receipt](receipt.json) indexes every per-history file and the output hashes. Primary runtime was 151.51 seconds and peak RSS 179,740 KiB. [Native replay](verification.json) regenerated all 288 graphs independently, checked the partition inheritance at every birth, verified the untreated sweep and histogram cancellation, reproduced the bootstrap and sign tests and independently solved 18 g6 gaps with maximum relative discrepancy below 1.61×10⁻¹⁰. From MG5, after the [protocol command](PROTOCOL.md), keep the same resource limits and run

~~~bash
dir=runs/NEXT-96/hour1/A/cut8pilot
python "$dir/validate_cross.py"
python "$dir/exceptions.py"
python "$dir/certificate10.py"
~~~

The pilot stops here. A predictive account of which paths carry the slow mode would need separate data and a new forecast.
