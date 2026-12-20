# Remaining constrained-shuffle development

The existing [development](README.md) established exact constraint preservation, symmetric proposal probabilities on small classes, and nontrivial rearrangement on known g5 pilot sequences. It did not establish large-state irreducibility or converged mixing.

The longer [mixing diagnostic](MIXING.md) and its frozen manifest were prepared, then deprioritized in favor of the completed independent per-rule validation, nested g7 and rank6 calibrations, and fresh identity flip-rate target. Its 200-proposals/event chains remain **NOT_RUN**. No new prospective constrained-shuffle research family has been opened. Do not silently interpret the earlier 50-proposals/event chains as exact conditional samples.

To resume the known-start diagnostic:

```bash
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
ulimit -v 3145728
sha256sum -c MIXING.sha256
nice -n 10 python mixing.py > mixing-results.json
```

Evaluate Hamming/second-ancestor/run-length plateau, lag correlations, interchain differences and exact active-count checks before specifying a fresh finite algorithmic surrogate or stronger sampler. At deterministic identity f=0 or f=1, preserving all exact transition counts yields a unique constant/parity labeling and no nontrivial constrained shuffle. Limit the prospective constrained experiment to noisy interior regimes with measured support.
