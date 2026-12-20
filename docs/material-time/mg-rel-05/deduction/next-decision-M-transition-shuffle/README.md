# Development of a transition-constrained genealogy shuffle

**Evidence status: exact finite sampler checks and exploratory mixing development only.** No new independent histories, no F64 outcomes used for tuning. [Frozen design](DEVELOPMENT-PROTOCOL.md) at 818622158b6ab7c3d61c3099fb6128efd53436a3. The proposed control preserves exact block×age birth counts and exact first-order parent→birth transition counts per block. The [active composition identity](../next-decision-M-shuffle-ancestry/COMPOSITION-ADDENDUM.md) then fixes active D count at every generation endpoint in addition to cumulative birth count. This is stronger than ordinary age control.

The physical-slot event tree is fixed. Each proposal chooses event i uniformly and j uniformly within i's fixed block×age group, and attempts a swap of different labels. Only the two incoming transitions and the direct children of the two event vertices can change. Comparing the complete affected transition multiset by child block yields exactly the global constraint decision. Symmetric proposals give detailed balance for uniform mass on each reachable connected component. This does not prove that the feasible assignment graph is connected in general.

## Exact small class enumeration

Two fixed eight-event physical slot paths, each root, all 256 labelings per path/root. The chain-like fixture has 121 constraint classes (largest class9); the branching fixture has 160 classes (largest3). All classes were connected in these tiny enumerations, all literal constraint checks and rational proposal transition symmetry/normalization passed. [Exact results](exact-results.json). Connectivity on these fixtures does not establish irreducibility on larger event trees.

## Known-pilot mixing

Three chains from each of 12 known source sequences (first two histories, both roots, candidate/balanced/identity, g5 prefix). At 50 proposals per event, accepted swaps range 2,131–2,990 out of 77,750. Hamming distance from source ranges .1685–.2495, interchain .1968–.2894. Count-only within-age expected Hamming is .4347–.4893. The constrained state space may naturally admit lower Hamming distances because parent transitions are preserved; these numbers do not by themselves diagnose convergence. [Development checkpoints](development-results.json) retain 5,20,50 proposals/event, three independent chains and genealogy second-ancestor agreement/run lengths. All final constraints checked exactly.

This demonstrates nontrivial rearrangement, not exact sampling or verified mixing. Before a fresh mechanistic test, measure additional within-chain lag autocorrelations and endpoint stability over longer budgets, and predeclare the accepted algorithmic surrogate and sensitivity across multiple chains. No interpretation of the original F64 validation is changed. The future control is a separate mechanism experiment and remains unrun.

```bash
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
ulimit -v 3145728
python exact.py | cmp - exact-results.json
python development.py | cmp - development-results.json
sha256sum -c EVIDENCE.sha256
```
