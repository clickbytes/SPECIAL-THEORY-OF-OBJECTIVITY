# NEXT-96 · Independent passive matched-distance replication

This record must be committed with code hashes before the first replication draw. The [pilot](../A4/RESULTS.md) and [matching study](../A3r2/RESULTS.md) are excluded. Grant applies to a finite-size test of this specified generator and selection procedure only. It opens no blind grammar, ultimate validation pool or physical interpretation.

## Population and selection

Use 128 paired histories h1..128, PCG64 SeedSequence([0x4e394135,h,s]) (1312375093). Namespace 0x4e394136 (1312375094) h1..128 is separately reserved for blind evaluation and stays unopened. Registry and tracked code checks precede allocation. No replacement, extension, outcome-dependent stop or additional sizing. Prior h labels use disjoint entropy words. Slots (s=0), inheritance (1), innovation (2) and neighbor rank (3) are independent streams shared within a history across both roots. Use REC05 q=.50 and ε=.25, asynchronous T/D growth from one edge.

At g3 apply the frozen [A3 redesign](../A3/README.md) separately per root. Each optimizer resets Random(5), 512 proposal cap, zero-span early stop, 32-match refinement, with full simple/connected prefix checks and independent direct-deletion verification. Slots and orientations are common across three arms within each root. Every insertion spans 2–4 (S), 5–9 (M) or ≥10 (F) hops in the untreated graph. Require all three and 10 × (max Z − min Z) ≤ untreated Z for both roots. This support rule uses pre-deletion degree volumes only and has no equivalence interpretation. Freeze both roots' choices before measuring that history. No re-selection after growth.

Control births and slots are identical in passive replay. Each later replacement connects the original second endpoint to exactly one new terminal lead. Track this lead by slot ancestry, keeping the untreated graph and changing only the relevant second endpoints. All other edges and tags, births and degrees stay fixed. Record graph hashes, measurements and reconstruction seeds for g3, g5 and g6. No active or alternate coupling arms. g4 passes through the same growth path without a measurement. G6 uses the identical slots and realized g5 growth prefix, then the next untreated draws. No tuning on g5. Every history receives an atomic checkpoint with replay hashes. Recompute only missing or corrupt checkpoints from the same seeds. Use sparse normalized Laplacian shift-invert with deterministic start, verify the connected null mode, residual <1e−9 and an independent solver on any failed numerical check. Technical failures remain explicit.

## Estimand, tests and missingness

For each feasible history average both roots' log ratios log(λ₂(M)/λ₂(S)) and log(λ₂(F)/λ₂(M)) at each of g5 and g6. The four target effects are their conditional expectations given both roots pass g3. Report exponentiated means, root means, U and Z differences, and sign counts. Report the exact two-sided 95% Clopper–Pearson interval on feasibility over 128. For each endpoint report the positive-sign fraction among measured eligible histories and worst/best counts over all 128 assigning every absent or ineligible history negative/positive. Do not extrapolate conditional means to the unselected generator. Keep all attempted cases. If fewer than 120 pairs pass or any eligible primary response is technically missing, mark the test inconclusive regardless of observed support. Completion requires all 128 eligibility records. Treat incomplete execution as blocked. Technical failures in determining eligibility also withhold the decision.

Test each log mean against zero by two-sided one-sample Student tests with Holm over four, α=.05. Require all four Holm p≤.05 and all four lower endpoints of Bonferroni two-sided 98.75% marginal t intervals above zero for the finite-range ordered pattern. A simultaneous upper endpoint below zero contradicts the corresponding order. Otherwise unresolved. The t approximation relies on independent histories and finite mean and variance with sufficient sample size. Show separate pointwise percentile and simultaneous max-standardized bootstrap intervals from 20,000 common whole-history resamples (stream [1312375093,0,8]). Inference concerns conditional ordering only. Flag whether the simultaneous lower ratios also exceed 1.10 separately. A failure to clear 1.10 gives no equivalence inference.

## Power and size forecast

The minimum effect used for sizing is ratio 1.10 against 1. A 10% larger gap corresponds to about 9.1% less time per e-fold of the slowest mode. This is a practical resolution choice, independent of the Z support rule. [Simulation](power.py) uses 20,000 paired, centered variance-corrected pilot draws per grid size, each adjacent mean shifted to log(1.10). A Gaussian noncentral t calculation is a second sizing model. The first grid size with at least 90% joint power by both models is 120 feasible histories, with bounds 94.2% and 90.6% respectively. The union bound repeats the two g5 marginal failure probabilities at g6 without assuming independence between sizes. It assumes equal dispersion and shape across sizes. The simulation uses lower binomial limits to reduce Monte Carlo error. These are pilot-based planning calculations, not a guarantee of achieved power. The fixed 128 attempts allow eight support failures. [Power grid](power.json).

Before new outcomes, predict g6 M/S = 1.193993246324474 and F/M = 1.364687281252182 by retaining pilot g5 means without a fitted size correction. The implied F/S is 1.6294273971600128. A separate numerical forecast check requires both adjacent geometric mean ratios within 10% of prediction and lower mean squared error on the two log contrasts than each fixed alternative. Constant predicts (1,1). Two single-step models allocate the entire predicted F/S ratio to only one of the two increments. Report failures and the realized residuals. The 10% forecast diagnostic is an engineering error target. This scoring rule provides no evidence of universal scaling. Neither a graded ordering nor a forecast success separates distance from the changes in cycles or proves mediation by Z.

## Command from MG5

~~~bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
dir=runs/NEXT-96/hour1/A/A4r2
sha256sum -c "$dir/FREEZE.sha256"
python "$dir/replicate.py"
~~~
