# Exact identity memory has an exchangeable null at flip rate one half

**Evidence status: analytic identity and exact tiny-slot counterexample.** The [frozen controls](PROTOCOL.md) at 761ff4dfffb9ab0ff392dbb4834e83f8b37be1de enumerate two eight-event physical slot paths, both roots and f in {0,1/8,1/2,1}. All arithmetic for probability and observable means is rational.

Identity uses symmetric independent flip probability f=(1−q)ε after parent choice. For every event t, its parent birth time p_t is fixed by physical slots and y_t=y_{p_t} xor F_t, y_0=root. Therefore parent→birth agreement has expectation 1−f, and spin product expectation 1−2f. At f=0 all event labels equal root; at f=1 labels equal root xor event-depth parity. Shared flip streams make paired-root labels complements pathwise.

At f=.5, conditional on slots and every previous event bit, the next birth bit is exactly a fair independent bit. Thus conditional on physical slot tree and root, the entire event-label vector is iid Bernoulli(.5). Conditional on total birth counts per chronological block, or per block×log2 parent-edge age, each allowed label arrangement is equiprobable. The exact and age-stratified matched uniform permutations therefore preserve the conditional distribution, and so preserve the marginal distribution of any deterministic observable of the sequence, slots and independent diagnostic stream. Even with common diagnostic randomness, expected shuffle-minus-source F64 exactly equals zero. The same marginal statement holds at f=0 because source and controls are identical pathwise. This analytic null can calibrate the per-rule shuffle framework.

## Tiny exact sign test

The [results](results.json) enumerate all 256 flip vectors for each path/root and f, then uniformly average the F64 of all label vectors with the same exact or age group counts. Tiny graphs use direct bridge deletion and native tie-side convention excluding vertex zero on equal-size sides. No perturbation is applied.

At f=.5 and f=0 both expected benefits are exactly zero in all four path/root fixtures. At f=1 the chain-like path gives exact/age benefit −2/51 for both roots. The second branching path yields −1/17 and −2/17 for root T, but +5/136 and +5/68 for root D. This is an explicit sign counterexample under deterministic anti-persistence. At f=1/8 the signs can also vary on tiny paths. Parent persistence or anti-persistence alone does not determine the F64 sign; the actual event topology and motif placements matter.

The geometry agent's prospective larger candidate q=0 ε=1 comparison has exactly the identity update at that parameter (every birth flips), permitting independent cross-study comparison. A new g6 identity exact/age test at q=0 ε=.5 (exchangeable null), q=0 ε=1 (parity) and q=.30 ε=.10 (persistent f=.07) should evaluate whether the finite larger graphs reproduce the pattern. No larger-graph outcome is implied by these controls.

```bash
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
ulimit -v 3145728
python exact.py | cmp - results.json
sha256sum -c EVIDENCE.sha256
```
