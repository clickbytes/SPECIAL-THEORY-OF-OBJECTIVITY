# The observed motif disagreement rate remains roughly constant through g4–g6

**Evidence status: retrospective descriptive analysis of already frozen telemetry.** No new histories, no independent replication, no selected holdout. This audit connects the [coupling-disagreement theorem](../next-decision-M-active-bound/README.md) to four existing active runs. The theorem supplies normalized bridge-fraction source decay when expected cumulative motif disagreements are sublinear. The available finite sizes do not establish that premise.

Count an event as a motif disagreement when the two edited arms receive different actual T/D birth tags under their common physical parent and uniform streams. K is the cumulative number since the matched start at g3. Rates divide by the number of replacements since g3 and average the two roots within a history, then average histories. The two event counts at g4 and g5 are 216 and 1,512; g6 is 9,288. The signed conditional source can vanish in expectation even with nonzero K, as the symmetric balanced kernel shows.

| Cohort | Complete histories | Kernel | g4 rate | g5 rate | g6 rate |
|---|---:|---|---:|---:|---:|
| Initial active pilot | 32 | candidate | 1.534% | 1.631% | — |
| Initial active pilot | 32 | balanced | 1.468% | 1.578% | — |
| Initial active pilot | 32 | identity | 0 | 0 | — |
| Ordinary matched transfer | 96 | candidate | 1.900% | 1.991% | — |
| Ordinary matched transfer | 96 | balanced | 1.789% | 1.886% | — |
| Same transfer first 16 | 16 | candidate | 2.098% | 2.156% | 2.084% |
| Same transfer first 16 | 16 | balanced | 1.997% | 2.071% | 1.985% |
| Targeted intervention | 63 | candidate | 2.344% | 2.332% | — |
| Targeted intervention | 63 | balanced | 2.076% | 2.066% | — |
| Targeted boundary | 190 | candidate | 2.350% | 2.334% | — |
| Targeted boundary | 190 | balanced | 2.208% | 2.228% | — |

The pointwise 95% paired bootstrap intervals for every adjacent-size rate difference include zero. For the 190-history boundary candidate, g5−g4 interval [−0.00107043,0.000710109] in fractional units. In the 16 fixed calibration histories candidate g6−g5 interval [−0.00241722,0.000755115]. These data show no clear decay in the sampled range.

A descriptive finite count-growth exponent compares mean K ratios to ratios of elapsed event count, using logarithms. Constant rates imply exponent one. For the 190-history boundary candidate the g4→g5 estimate is 0.99637 (pointwise 95% [0.97712,1.01601]); for the ordinary fixed 16 candidate the g5→g6 estimate is 0.98146 [0.94197,1.02101]. Every reported nonzero-kernel interval includes one. These finite-size estimates may exceed one because the mismatch *rate* can change. They do not prove a limiting exponent, eventual linear disagreement growth, or failure of a decay theorem outside these sizes. Identity's zero counts leave this log-ratio undefined.

## Exact checks on measured trajectories

All 2,904,768 paired kernel events across the four cohorts satisfy the integral observable consequences of the coupling bound. This check also includes partially paired but successfully measured roots, while the rate table uses complete history blocks.

Let E₀ count actual initial mismatched endpoint coordinates in the stored starts. Use K before each event from the stored actual birth flags. The integer candidate neighbor total N12 and T count C give exact inequalities

    |ΔC| ≤ 6K
    |ΔN12−12ΔC| ≤ 12(5E₀+55K).

For candidate additionally

    |12ΔC+ΔN12| ≤ 4(15E₀+201K).

These are direct rearrangements of the conservative expected-source upper bounds. The measured values satisfy every event check; this neither demonstrates sharpness nor requires reconstructing every intermediate endpoint-coordinate difference. The finite exact 20,608-path controls in the theorem separately test the stronger endpoint update.

[All rate intervals, exponents and coverage](results.json), [analysis script](analyze.py), [input manifest references](INPUTS.sha256). The analysis uses 20,000 common whole-history resamples for sizes and kernels within the named cohort. Do not compare the fixed 16 g6 rate directly against all 96 g5 histories; the matched subset is provided separately. The targeted and ordinary cohorts are different intervention designs; their rate difference is descriptive.

```bash
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
ulimit -v 3145728
sha256sum -c INPUTS.sha256
python analyze.py | cmp - results.json
sha256sum -c EVIDENCE.sha256
```
