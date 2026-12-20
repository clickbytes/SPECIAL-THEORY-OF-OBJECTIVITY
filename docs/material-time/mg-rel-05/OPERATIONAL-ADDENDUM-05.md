# Operational addendum 05 — four-worker mixed trial

The frozen pilot release and worker remain unchanged. After the fourth three-worker mixed admission drains, a single 900 s admission may explicitly request `--mode mixed --workers 4`. This reserves two E1 depth lanes and permits two ready E2/E3 growth lanes (or E4 when E2/E3 is exhausted); the historical queue remains separately capped at two workers. Three-worker mixed mode keeps its previous two-depth/one-growth behavior. No active admission is hot-swapped.

The host has eight physical cores, 16 logical CPUs and about 30 GiB installed RAM. During the previous mix, a measured snapshot showed 16.9 GB available RAM, load1 6.67, and ~240–277 MiB RSS per active worker. The existing resource gate reserves 5 GiB system memory and four logical CPUs, applies a 768 MiB measured-RSS budget per task, and re-samples before dispatch. The 3 GiB virtual limit and one BLAS thread per process remain. If the gate admits fewer than four tasks, depth has priority and extra growth lanes wait. All admitted jobs drain normally, followed by full audit.

The trial is operational, not a statistical experiment. Compare added historical, E1 depth and E2/E3 growth cells per total elapsed second with the previous three-worker mixed windows (88, 81 and 76 total new tasks, respectively; different task mixtures). Record actual worker service times by diagnostic/generation, peak RSS and host headroom. Retain the four-worker configuration only if it improves aggregate progress without clear degradation in the reserved depth lanes or host memory reserve. Revert to three workers if the trial is unfavorable or the resource gate cannot sustain it. No task, seed, scientific code, metric or tolerance changes.

The independent scheduler review verified continued single-writer locking, dependency checks, release/state validation, old three-worker compatibility and drain auditing. The 18 focused scheduler tests passed, including explicit four-worker lane priority and live three-slot resource fallback. These synthetic tests validate dispatch/accounting, not actual throughput.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
python campaign_cached.py run --release-manifest PILOT-RELEASE.json --mode mixed --workers 4 --budget 900
```
