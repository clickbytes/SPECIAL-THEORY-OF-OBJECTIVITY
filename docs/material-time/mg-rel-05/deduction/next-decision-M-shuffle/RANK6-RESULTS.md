# The g6 low-mode trap-share calibration agrees in direction across the three rules

**Evidence status: descriptive supplementary n=4 nested histories.** Predeclared in [RANK6.md](RANK6.md) before validation outcome access. The first invocation failed at import resolution before any numerical result, preserved and corrected in [R01](RANK6-R01.md). All 72 disturbed g6 graph projectors ultimately passed native two-start criteria and independent negative-shift eigensolver checks. All selected clusters had exactly rank16. Ordered graph hashes, native 10% perturbation receipts and base/disturbed F64 matched the original validation rows exactly. There are no failed or unverified numerical rows in the completed supplement.

Mean native/independently checked rank16 projector mass share in F64 trap-side masks, shuffle minus source:

| Rule/control | T g5 → g6 | D g5 → g6 |
|---|---:|---:|
| Candidate exact | .11337 → .11305 | .11070 → .11733 |
| Candidate age | .11097 → .10343 | .09418 → .11211 |
| Balanced exact | .11670 → .11625 | .11141 → .11750 |
| Balanced age | .11148 → .10635 | .09033 → .11196 |
| Identity exact | .09904 → .10672 | .11160 → .11972 |
| Identity age | .09970 → .09944 | .09477 → .11480 |

All values positive in both sizes and all 12 means. On these same four histories disturbed F64 benefits range .11590–.13562 at g6. The rank16 trap-share measure reflects low-mode subspace mass in the bridge-side union, which is a complementary spectral observable rather than the vertex fraction itself. No equivalence margin or powered inference was registered for rank16 at n=4. The independent 32-history F64 result remains unchanged.

[All per-history modes and rank/PR checks](rank6), [summary](rank6/summary.json), [run receipt](rank6-run.log). The corrected code reuses the saved source event labels and slot stream, with no new stochastic histories. The batch ran approximately 8.5 minutes with one BLAS thread, 3 GiB VM cap, nice 10. The independent shift compares first 16 positive eigenvalues, null alignment, residuals, cluster rank, PR and F64 projector share. It strengthens finite numerical agreement but does not certify all large-graph eigenvalue indices by exact inertia.

```bash
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
ulimit -v 3145728
sha256sum -c RANK6-R01.sha256
nice -n 10 python rank6_fixed.py --output /tmp/mgrel-m-rank6-replay
cmp rank6/summary.json /tmp/mgrel-m-rank6-replay/summary.json
sha256sum -c RANK6-EVIDENCE.sha256
```

A full duplicate supplement batch was not required after independent solver agreement on every row; the command reproduces it. No g7 rank16 was registered for this nested calibration.
