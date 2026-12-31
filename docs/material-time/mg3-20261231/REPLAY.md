# Reproduce MIDDLEGROUND III

31 December 2026. Parent [5220b139](https://github.com/clickbytes/SPECIAL-THEORY-OF-OBJECTIVITY/commit/5220b139b6959369a3b0ad56db21306278891631). The [register](../../../FINDINGS.md) indexes this as a separate checkpoint. MG III labels here are local to the comparison. They do not renumber the original material-time phases or MG5. The public comparison uses [Time Matters](https://github.com/clickbytes/time-matters/pull/60) and [EUREKA](https://github.com/clickbytes/EUREKA/pull/121) at the revisions linked in the [readout](README.md). These are complementary studies, without independent empirical replication.

## Commands

From this directory on Linux, with Bash, GNU core utilities, a compiler with C++17 and C++20, and Python on PATH:

~~~bash
sha256sum -c SHA256SUMS
bash replay.sh
bash followup.sh
~~~

For a full recomputation of the base experiments, replace the first script with one of these two options. The second runs up to five groups at once.

~~~bash
bash replay.sh full
bash parallel.sh
~~~

Run the follow-up script in either case. To regenerate the SVG, copy figure.py and the walk records into a temporary directory, then run python figure.py there. For the separate graph study use [its own replay procedure](../mg-rel-05/deduction/h202-gap-review/README.md#reproduce). It needs additional pinned repository inputs.

Tested here with CPython 3.12.16, NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0, mpmath 1.3.0, Matplotlib 3.10.8 and GCC 14.2.0. Use the same versions for byte comparisons. The scripts use one BLAS thread per process and print temporary paths for inspection. Floating point order, eigensolver details, symbolic ordering and rendering can depend on platform. Review differences against each protocol. A successful script exit alone does not assert byte identity. Exact count and orbit denominators, ranks and signs must agree.

## What was rerun

The full parallel execution rebuilt counts (including the 18-link and 21-link extensions), the independent forest check, the plane, wave, walk, mixed, spring, orbit, phase and stability runs. All five groups completed. A separate comparison found identical outputs for every generated JSON, JSONL, OUT and TXT record on this host. The short serial route reuses two expensive count records and the JSONL records. The additional script covers later phase reviews, endpoint pilot, uniform rest bound, finite coverage, survival and paired channel controls. It does not change versioned files. The chart was regenerated with trailing spaces removed.

The prospective steps are preserved as individual plan commits. Later protocols explicitly reuse earlier results. The tuning worksheet was archived after that calculation. The offset-rank correction, decimal precision issue, margin comparison, failed controls, endpoint pilot and unavailable physical measurements are retained in the individual reports. The survival reanalysis was planned after seeing the original counts. The transfer crossover root and continuous noise witness were exploratory follow-ups. No external blinding, novelty search across all literature or human peer review is claimed.

## Boundaries for future use

* The all-source graph decision supersedes three window classifications solely within the recomputed candidate set. It cannot certify the withheld trials.
* The dispersion inverse claims concern stationary phases and independent rest and kinematic calibration. The mesh proof uses a specified pair of rest energies, two complete nets and independent coverage bounds. It gives no universal instrumental tolerance.
* The clock and force tests use signed responses, a transfer model and explicit nuisance classes. A null result need not distinguish equal-response theories. A common reparametrization is unidentifiable through internal ratios alone.
* No new raw observation, universal statement about biological ageing, inference from a sundial to electron dynamics, attribution of absolute time, or change in production routing is supported.
