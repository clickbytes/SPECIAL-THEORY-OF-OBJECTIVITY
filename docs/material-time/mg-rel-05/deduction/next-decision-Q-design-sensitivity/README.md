# E1 design sensitivity and complete E4 coverage

20 December 2026, 23:51 CET. The eight-history E1 pilot cannot establish
the eligible G1 rates needed to justify a particular confirmation size.
The complete E4 grid is now available for registered exploratory analysis.

## Sensitivity

The [design](PROTOCOL.md) was frozen at 51048aa6c2. The date at its
start anticipated midnight; the design and this report were both prepared
on 20 December CET. [Code](sensitivity.py) consumes the complete [E1
pilot](../next-decision-Q-e1/pilot.json) and uses the existing empirical
power machinery. Four paired contrast sample SDs are .00465, .00912,
.04845 and .05210. The common linear shift and scale preserve standardized
bootstrap differences, allowing 12 alternatives to share the same draws.
With six sample sizes, this took 600 million inner bootstrap draws,
verified against direct-index transforms at n=32,99,512.

All 1,008 combinations are retained in [the result](sensitivity.json).
The Monte Carlo lower/upper bounds are separately one-sided with error
.05/72 across the continuous scenario grid. G1 uses exact binomial
marginals with alpha=.05/12 and strict lower confidence limit above 2/3.
The joint lower bound uses the union bound. There is no assumption of
independence between arms.

Example conditional powers under H2=.12, H1=.035 and twofold residual SD:

| n per pool | Continuous pass frequency | All G1 p=.8 joint interval | All G1 p=.85 | All G1 p=.90 |
|---:|---:|---:|---:|---:|
|32|.9033|[0,.0931]|[0,.2721]|[0,.6003]|
|64|.9995|[0,.3523]|[0,.7543]|[.8093,.9764]|
|99|1|[0,.5793]|[.5141,.9394]|[.9936,.9993]|
|128|1|[0,.7433]|[.8885,.9862]|[.9991,1]|
|256|1|[.8822,.9854]|[.9992,1]|[.9993,1]|
|512|1|[.9992,1]|[.9993,1]|[.9993,1]|

Under the more difficult H2=.105, H1=.075, inflation=2, all G1 p=.90
scenario, n99 joint power is bounded [.3529,.3896], n256 [.8963,.9151]
and n512 [.9972,.9996]. These are conditional sensitivity endpoints
and the empirical eight-atom law approximates future histories.
At observed 7/8 shuffle-T successes, the one-sided 95% lower bound is
.52932 (allocated .35834). Seven 8/8 arms have marginal lower .68766
(allocated .50405). Even the rate uncertainty at this small pilot size
extends to regimes in which reaching 90% power is impossible at a
lower-rate null. Evidence supports further mechanism discrimination
and better feasibility estimates before selecting a confirmation size.
The registered H1/H2 thresholds and 51/52 remain sealed.

## Coverage changes

The [archival receipt](archive.json) binds the 23:51 [pilot
window](../../window-evidence/pilot-1797806814149798629.json) and
23:50 [history window](../../window-evidence/history-1797806924285438944.json).
9296 native pilot tasks checked with no errors, including the complete
8000 E4 grid, 832 E1, 512 E2, 144 E3 and 64 E5 overlap growth tasks. Pending
are 704 E5-only growth and 7680 shared probes. Historical coverage
1966/1984, with 18 pending. Native source commit
4840b5f60063bc17fd8957a5b13fd23f6beafed9, integrated at
18bef9348140695d878758aa8f06f3427d1c85c0. E4 scientific readout follows
with the fixed-root composition controls and independent review, and
the E5-only growth stage continues.

## Replay

From this directory use one BLAS thread and a 3 GiB VM cap.
Run the [check](check.py) for 36 direct-index shift/scale comparisons and
1008 exact binomial bounds. Recompute the complete sensitivity with
python sensitivity.py in a disposable copy of the directory, retaining
the sibling modules and pilot. Verify [hashes](SHA256SUMS).
