# MG-REL-04 — endogenous local memory without a supplied composition

**Status: frozen proposed successor protocol, no successor scientific measurements. Execute breadth only after the remaining MG-REL-03 A4 spectral/projector work has concluded and the coordinator has reviewed its complete status.** The protocol and model do not promote the previous interior geometry claim. See [derivation and mechanism draft](../mg-rel-03/endogenous-draft.md), [MG-REL-03 source protocol](../mg-rel-03/PROTOCOL.md), [prior readout](../mg-rel-03/READOUT.md), [A1 larger window](../mg-rel-03/ADDENDUM-01.md), [A4 full gate](../mg-rel-03/ADDENDUM-03.md), [genealogy](../mg-next/MG2-00/model-genealogy.json).

## Model and controls

MG4-NEIGHBOR adds one local mechanism to MG3-LINEAGE (D3), hence D4 under the existing D6 bound. Identical asynchronous grammar, edge-index selection, vertex degree cap 3, six children, four new vertices and growth checkpoints. Each active edge carries its birth tag A∈{0,1}, where 0 is T and 1 is D. Upon uniform edge selection, inherit A with probability q; otherwise flip A with conditional probability ε; otherwise choose a uniformly random adjacent edge sharing an endpoint (excluding itself) and copy its tag. If there is no adjacent edge retain A. Create the six edge tags equal to the selected birth type, remove the parent tag. Diagnostic perturbations do not feed back into growth. No D/T proportion is supplied. Frozen pairs (q,ε) are (.75,.10), (.75,.25), (.50,.25), (.25,.50) in this order; the first is primary, all four evaluated regardless of results. Root edge tag is separately fixed T and D for every pair.

Controls for each history and root are:

- **Candidate** uniform neighbor copy as above.
- **Balanced** same candidate proposal, accepted with probability min(1,k_e/k_f), where k is the current line-graph degree; a rejection retains the parent tag. The symmetric off-diagonal kernel 1/max(k_e,k_f) has zero conditional composition-copy drift. Root isolated edge identity applies.
- **Identity** keep A in the neighbor-copy branch, with the same inheritance and innovation probabilities. This symmetric control isolates memory and innovation.
- **Shuffle** independently permute candidate birth types within each chronological checkpoint block, retaining exact realized D counts in each block. Reconstruct from the root using the identical edge-index stream; save and verify the sequence. Tests ordering conditional on realized composition.

Additional pure D and pure T references (six histories each, one corresponding root per pure type) use the identical growth schedule, plus exact-degree random graph baseline controls for the eligible full-stage branches. No-innovation pure root and q=1 analytically absorb; no additional scientific runs are needed to identify these absorbing controls. Root gap is a finite-size outcome, distinct from geometry qualification.

## Exact identities and diagnostics

At event t, M=1+5t, x the fraction of active D tags, K the line-graph copy matrix. δ=M⁻¹Σ_e[(Ka)_e−a_e] is the interface-driven bias of the candidate. Then E[Δx|G,a]=6(1−q)[(1−ε)δ+ε(1−2x)]/(M+5). For candidate, δ=M⁻¹Σ_{unordered adjacent e,f}(a_f−a_e)(1/k_e−1/k_f). For balanced and identity δ in the conditional expectation is zero. Record the unbalanced graph/tag δ statistic for every branch independently of that branch's conditional kernel. The local update maintains the interface sum incrementally, since vertex degrees at existing endpoints are preserved and only terms involving the replaced edge and its six children change. Recompute both equivalent formulas independently at every size. Record active and cumulative D fraction, branch counts, cumulative realized and conditional expected innovation and interface drift and residual for the three stochastic branches.

For balanced/identity the exact D-root-minus-T-root ensemble mean active fraction gap at event t is the product over j=0,…,t−1 of (1−12(1−q)ε/(6+5j)). It is bounded above by (6/(6+5t))^α with α=12(1−q)ε/5. The four exponents are .06,.15,.30,.90. Graph-dependent D/T interface degree correlations can alter the candidate gap. Neither this bound nor δ implies concentration or geometric stabilization. Root-conditioned observations are reported as such.

## Frozen seed namespace and order

Use NumPy default_rng(SeedSequence([20261221,8,history,stream])) and append the integer model word where specified. Histories 121–126 in increasing order. Family 8 is disjoint from prior MG-REL-03 families. Streams 0 edge choice, 1 two uniform branch draws, 2 neighbor proposal uniform, 3 acceptance uniform, 4 shuffle permutation. At every stochastic event consume exactly two branch draws and one draw from each of proposal/acceptance irrespective of the selected branch. The candidate/balanced/identity use common draws across pairs and roots of one history, with independent histories. Adjacent edges are sorted lexicographically by the source-oriented edge tuple before selecting by the uniform variate. Edge replacement preserves the established swap-last deletion and insertion ordering. The shuffled and pure branches consume the same edge-index stream independently. The growth graph is unaffected by diagnostics.

Model word for local branches is 100000+2(100q_pct+ε_pct)+root, where q_pct and ε_pct are integer percentages, and 90000 for pure controls. Perturbation RNG stream 10+g with model word. Diagnostic source and solve randomness use original `run.core.rng(model,history,stream)` routed to family 8 and the model word; identical model word for all four branches within pair/root. Pure reference model word is shared between pure types. For spectrum random degree control use stream 400+g with the local branch's model word; its spectrum model namespace is the local word plus 1000000. Bootstrap seed family 8, history 0, stream 800 and comparison code as deterministically specified in `summarize.py`, 10,000 resamples of the paired complete histories. Do not select or replace seeds.

## Breadth, extension and checkpoints

All tasks in fixed order rep, pure T, pure D, parameter-pair, root T then D, candidate/balanced/identity/shuffle. There are 192 paired branch histories and 12 pure references, 204 total. Breadth g3–g6 first for all (1,632 cheap rows), then g7 extension for all (408 additional rows). No result-driven extension selection. Sizes 174, 1038, 6222, 37326, 223950. At every size unperturbed and 10% net changed initial unique edges with 2% intermediate step, inherited degree-preserving switches, budget and tolerance unchanged. Record connectivity, degree, distance and independent exit solves with 32 sources and four-radius windows, F16/F64, and multi-scale smaller-side unions at g6/g7 using A2's 16,64,256,1024,1%,5%,half cutoffs (816 planned audit rows). Record graph hashes, snapshot hashes, actual counts and reached status, unavailable measurements and source assumptions. An unperformed audit remains pending; a blocked perturbation is explicitly recorded. Root and composition diagnostics refer to preperturbation growth state and repeat on paired disturbance rows only for provenance.

Write each row, snapshot and multi-scale audit atomically. Save the exact event sequence with SHA256 manifest per completed stage, verify the g6 prefix at g7. On resume reconstruct deterministic growth and verify previously recorded graph hashes, exact event counts and diagnostic source snapshot hashes. Partial task results survive failure. Separate task failure records preserve errors; no silent drop from the denominator. The inherited 3 GiB virtual-memory cap and maximum three concurrent single-thread CPU workers apply. Use the same FP64 routines as MG-REL-03; no reductions to solve precision, source count or perturbation budget. Breadth and extension each use a time budget for admitting new branch tasks, allowing already-admitted tasks to finish. Re-running the same command resumes only pending checkpoints. No branch selection based on observed diagnostics.

From the prior A1/A3 stage runtimes and compressed snapshots, estimate 15–25 minutes cheap wall time with three workers plus operational margin to 30–40 minutes, ~450–550 MiB durable snapshots and diagnostics (reserve 1 GiB). Actual time depends on graph/audit costs and interruption. Full depth is separately budgeted. Based on existing A4 runtime records (representative g6 spectra ~20 s and modes ~3 s, g7 spectra ~209 s and modes ~30 s per cell), a single branch history's g6/g7 full diagnostics may consume ~12.5 CPU minutes. The primary candidate+shuffle pair with both roots and six passing histories each would require about 1.7 hours on three workers plus shared reference costs. If every local branch history qualifies, all 1,920 local depth cells and up to 84 shared reference cells may require around 14 hours on three workers; this is a planning estimate rather than a runtime guarantee. Record the actual plan after all cheap rows complete and schedule in the frozen order within the separate depth budget.

After A4, launch from `docs/material-time/mg-rel-04`:

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python successor.py --stage breadth --workers 3 --budget 540
python successor.py --stage breadth --status
# Repeat breadth until all 204 branch histories have final breadth records.
python successor.py --stage extension --workers 3 --budget 540
python successor.py --stage extension --status
# Repeat extension until all 204 branch histories have final extension records.
python summarize.py
```

The status command verifies extant checkpoint hashes and performs no scientific calculations. `summarize.py` records the full 2,040-row coverage, gate counts including unavailable roots, all paired differences and intervals. It does not declare full G1.

Static and tiny-algebra validation before launch (no research graph generation, diagnostic solves or spectra):

```sh
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python -m pytest -q test_successor.py
sha256sum -c SOURCE-MANIFEST.sha256
```

## Predeclared discrimination and full stage

The existing A1 cheap gate applies without any threshold change: train distance power/log fits g4–g6, hold out g7, positive alpha and better held-out power before/after, available positive dH and available dw at g6 and g7, inherited ≤20% relative change in alpha, mean distance, dH and dw; reached perturbations. Candidate/pair qualifies for separately budgeted full study if ≥4/6 cheap histories pass in **each** root class. For each eligible branch/pair with this criterion, use the same history IDs, g6/g7 before/after, 32-probe nested SLQ and unchanged 256/512 and 512/1024 orders, zero-mode deflation, matching split/nested convergence masks, complete rank ≥8 and ≥16 projectors from two starts with residual checks, T baseline comparator, exact-degree random baseline (256 attempts). Random projectors remain ancillary. Preserve pure D reference measurements and matched T baseline. The full gate is the exact A4 screen: validated plateaux ≥2 octaves in both states and both sizes; ≤20% plateau duration and median ds change, complete D/T rank-8/16 projectors and D/T trap share distinction (<T in both states, and F64 <T), random plateau <2 octaves. Pending and unavailable rows remain explicit denominators. No adaptation of thresholds to cost or geometry results. Schedule all eligible pairs in frozen pair order, both roots, all cheap-qualified histories, and explicitly label any depth cells not funded in the separate full-stage budget. Prioritize spectral cells before mode cells within each branch/history/size.

Inspect the plan after all cheap extension records have completed. The separate `depth.py` stage writes individual spectrum and projector checkpoints, hashes source and degree-matched random snapshots and preserves the A4 gate in `depth-results.json`. A pure D reference with a positive cheap gate is included in depth when any local branch qualifies. Full-stage budgets are admission budgets; an admitted cell may run past that budget. Interrupted cells remain pending or failed with a recorded failure artifact. Incomplete projector records remain explicitly unverified.

```sh
python depth.py --status
# After allocating the separate depth budget:
python depth.py --workers 3 --budget 540
python depth.py --status
```

Distinguish three conclusions. (1) A finite-window endogenous interior geometry candidate requires ≥4/6 complete G1 histories in each root class, with minority cumulative substitution fraction ≥.05 in those histories at g7. The near-pure cutoff is a declared diagnostic boundary. (2) A common composition candidate additionally requires the entire paired 95% bootstrap intervals of active and cumulative D-share differences between roots at g7 to lie within ±.10; report whether differences contract from g6. Distinct compositions in successful roots give robustness across initial conditions without identifying a common selected fraction. Persistent distinct root-conditioned fractions imply lineage retention at tested sizes. (3) A local ordering advantage requires complete G1 in both root classes for both the candidate and the shuffle (≥4/6 each) and robust matched F64 benefit, mean F64(shuffle)−F64(candidate) ≥+.10 after 10% with the 95% whole-history interval above zero on all six measured pairs in each root class. Report baseline benefit and all cutoff intervals too; the half-graph result can remain uncertain. Compare balanced kernel and identity separately; differing compositions cannot by themselves establish ordering effects. A positive cheap result is evidence for finite-range diagnostics only. A complete common-selection assertion requires both (1) and (2); a cheap-equivalent root gap alone establishes neither. Retain all null, unfavorable, endpoint-dominated and unmeasured outcomes.

No new physical time, criticality or Lorentz-specific assertion. Transfer any evidence and limitations to the permanent findings register using immutable source commits and manifests.
