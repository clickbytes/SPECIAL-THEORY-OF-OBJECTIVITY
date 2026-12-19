# MG2-01 — Local degree-preserving perturbations

Status **COMPUTED / CONDITIONAL**, positive scoped G1 screen, full matrix checkpointed. Earlier intermediate checkpoints remain below. Model MG2-GEOM-PERTURB extends the restricted MG06 D/T graph grammar. The protocol is frozen in commit 65e45aa. All observables are dimensionless.

## First controls

**REPRODUCED** — using the archived seed namespace solely for reproduction, the exact normalized-Laplacian heat traces, spectral dimensions and logarithmic slopes of generation-4 D and T history 12 agree with the archived values to maximum absolute error zero. D has an exact plateau of 5.625 octaves and T has 4.25. This replay reuses the established generator and diagonalization; it is a numerical reproduction.

**COMPUTED** — in the six new asynchronous generation-3 histories, the mean F64 is 0.1264 (D) and 0.9406 (T) at baseline, and 0.1274 (D) and 0.9358 (T) after 10% net edge change. The mean exact plateau durations are 1.667 and 0.896 octaves at baseline, and 1.667 and 1.188 octaves after 10% change. These small-system diagnostics distinguish the trap fraction under this particular local perturbation. They do not establish the stability or scaling gate at the prescribed large sizes.

## Method and evidence

- The switch replaces ab,cd with ac,bd while retaining bc. Every endpoint of the removed edges remains connected to the same component through the central edge. Degree, edge-set uniqueness, connectivity and the net change count are verified at each recorded threshold.
- `run.py` uses the campaign seed namespace, independent growth, switch, source, spectral and solver streams, and the original spectral window and masks with the required SLQ orders. All complete cells and rejected proposals are recorded in [results.json](results.json), which is atomically updated after each cell.
- Exit-time solves cover proper balls within the fixed volume-fit window. Outside-window exit times are unavailable. Low-mode projector completeness is checked with two starts and comparison with exact multiplicities for small systems.
- `analyze.py` produces [summary.json](summary.json) from a consistent checkpoint, with held-out size predictions and path eigenvalue controls.
- Random graph controls preserve the exact degree sequence and record the reason for every rejected half-edge pairing. The fixed 256-trial cap is retained.

Reproduce or resume:
```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python run.py --budget 1200
python analyze.py
```

## Initial checkpoint decision

**G1 OPEN at that checkpoint** until the two largest sizes, full scaling estimates, independent histories and controls are evaluated. The optional generation 7 remains unrun. Missing cells and solver failures must remain visible. Distinguishing D from T with trap fractions at generation 3 is a preliminary result. Further comparisons require matched larger histories.

Independent review pending.

### Additional numerical control

`check_bridges.py` removes each edge in turn and recomputes connected components without the DFS bridge algorithm. For the actual history-31 generation-3 graphs at the 10% threshold, this direct algorithm agrees on all trap-mask memberships: D has 3 bridges and T 59. See [bridge-check.json](bridge-check.json). This is a second diagnostic implementation by the same worker; an independent reviewer remains pending.

## Large D history checkpoint

All six asynchronous D histories are now measured at 37,326 nodes before and after the 10% net edge switch. Validated SLQ plateau lengths range from 11.375 to 12.375 octaves both before and after. The mean small-trap F64 rises from 0.0009823 to 0.0028086 (absolute difference 0.0018263). This increase is visible despite the low absolute trap fraction. All six held-out power fits predict the largest size more closely than logarithmic fits, with baseline alpha estimates 0.4673–0.5204 and perturbed estimates 0.4735–0.5100. The baseline power-law prediction errors span 0.00657–0.2719 relative; these histories differ materially in predictive accuracy.

Four histories (31, 33, 35, 36) have defined volume and exit-time power fits at both g5/g6, passing the measured 20% changes and projector/plateau criteria. Histories 32 and 34 lack a qualifying four-radius volume window in at least one g5 condition. Those results remain unavailable. See the [G1 worksheet](G1.md) and [full per-history criterion data](gate-details.json). Large T and random controls are still being computed, so G1 remains OPEN at this checkpoint.

## G1 decision — scoped positive screen

**COMPUTED / CONDITIONAL. G1 screening criterion is met** by the restricted asynchronous D grammar under the tested 10% degree-preserving local change. Four of six predeclared histories (31, 33, 35, 36) jointly meet the size-scaling, fixed volume-window, spectral-plateau, low-projector and perturbation criteria and the matched control distinction. The other two histories (32, 34) are unavailable for joint screening because their generation-5 volume and/or exit-time fits lack the required four radii. All six are retained. The complete [G1 worksheet](G1.md) gives the per-history evidence, including held-out fit errors and relative changes.

All six generation-6 degree-matched random D controls have exactly 1.0 validated octave and no qualifying four-radius volume scaling window. The corresponding D plateaux are 11.375–12.375 octaves. The six generation-6 T controls have plateau durations 6–10.375 octaves and mean F64=0.9091. The D baseline F64 mean is 0.0009823. D rank-16 projector participation ratios span 0.686–0.777 versus T 0.614–0.673, and the low-mode share in F64 traps is about 0–0.001 for D versus 0.897–0.908 for T. The D and T projector controls passed; random graph projector computations remain explicitly pending or unavailable where the solver budget was exhausted. The random spectral/volume discrimination and D/T trap/projector distinction support the scoped gate.

The full optional and lower-priority matrix remains incomplete at this checkpoint, and all missing cells are listed in summary.json. The screen establishes a candidate for further geometry and matter experiments under the supplied grammar and tested perturbation. Physical calibration, spacetime dimensionality and universal propagation remain open. No physical manifold claim follows.

## Resume commands

Run in the MG2-01 directory, retaining all prior shards and hashes. The continuation intentionally skips recorded keys. The random-projector retry verifies every reconstructed graph SHA before solving and preserves the other diagnostics.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python parallel.py --subsets T-extra --output continuation-T-extra.json --budget 1200
python merge_shards.py continuation-T-extra.json
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python retry_projectors.py --budget 1200
python merge_shards.py projector-retry.json
python analyze.py
python gate.py
```

## Session checkpoint

270/276 mandatory grid cells contain recorded measurements. 6 cells are pending, listed by exact key in [summary.json](summary.json). 12 large random-control projector cases remain unavailable; all other measurements for those cells are saved. Generation 7 is optional and unrun. G1 scoped positive remains at four of six joint histories. All worker measurement processes have stopped at this checkpoint.
