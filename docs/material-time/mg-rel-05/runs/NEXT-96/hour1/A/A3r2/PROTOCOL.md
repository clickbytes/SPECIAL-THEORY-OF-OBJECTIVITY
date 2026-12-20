# NEXT-96 · A3r2 prospective feasibility pilot

Q allocated 0x4e394132 (1312375090) on 20 December 2026 for this pilot only. A repository search for both encodings and a check of the MG5 seed register found no prior allocation. These eight paired histories are permanently excluded from training, confirmation and blind validation. The task tests whether the [archival redesign](../A3/README.md) can generate the required interventions. It releases no A4 histories.

## Fixed design

Use h=1 through 8 in order, roots 0 (T) and 1 (D) paired through identical independent PCG64 streams with SeedSequence([1312375090,h,s]). Streams 0,1,2,3 respectively choose a parent slot, inheritance, innovation and neighbor. Use exactly 43 REC05 growth events to g3, q=.50 and ε=.25. Retain all 16 graphs including any failures. No additional growth, gap, propagation or other response calculation.

Apply the frozen A3 revision unchanged to each untreated g3 graph. The three arms exchange second endpoints on the same twenty oriented slots, with all insertions in 2–4, 5–9 or ≥10 untreated hops respectively. Keep the tags, positions, first endpoints, second endpoint multiset and degrees. Require a connected simple graph after every exchange. The geometry optimizer starts Python Random(5) independently of the growth stream, reset to the same state on each graph. Use at most 512 proposals, stop early only for zero span. Follow the incumbent with the frozen enumeration of up to 32 matchings per band. Record every attempted proposal status and every order tested for connectivity, including rejected orders. Recheck all chosen and alternative witnesses by independent shortest paths, traversal and direct deletion of every edge for Z. No retry with alternative histories or tuning.

## Decision fixed before generation

For each root require three legal witnesses, correct independent checks and 10 × (largest Z − smallest Z) ≤ untreated Z, where Z sums (u+1)(v+1) over bridges for degree volumes u,v measured before deletion. Require all eight paired histories to pass. A failure holds release. Success only permits Q to review a future distance study. This 10% cutoff is an engineering check of support under bounded search. It has no causal or statistical equivalence interpretation. Show exact agreement and 1%, 5% and 10% descriptive spans, plus within-band availability of any distinct Z and a two-sided 95% Clopper–Pearson interval on paired pass probability. Variation in Z is secondary and does not change the primary decision. No inference on mediation, universal geometry or dynamics.

## Replay

From MG5, after the freeze commit and Q release, run the following. Hash checks cover the frozen algorithm, pilot, protocol, dependencies and the archival decision. The pilot refuses to overwrite a different result.

~~~bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
dir=runs/NEXT-96/hour1/A/A3r2
sha256sum -c "$dir/FREEZE.sha256"
python "$dir/pilot.py"
~~~
