# Operational addendum 04 — concurrent depth and growth in one queue

2026-12-20. Joint drained baseline: 821/1,984 historical and 141/17,680 pilot (80 E1 growth +61/752 E1 depth). Previous two-worker 900s historical admission drained in 1,000.185s with 30 cells, and MG5 two-worker admission added 20 depth cells. Native g7 times are lower than in the most contended three-worker windows; task mix differs.

D implemented a mixed mode, B independently reviewed the exact final code/test hashes and passed all 16 synthetic tests. It uses the same exclusive `campaign.scheduler.lock`, frozen `campaign.run_one` and runtime SHA `a7109966eada4f2e544ecac801783fce8d08d19c5f6997e65f84529851aa3766`. Under live cap 1/2, ready E1 depth takes priority. Under cap 3, at most two E1 depth jobs plus one ready E2/E3 growth job (then E4 growth) run; dependencies are revalidated before dispatch, duplicate attempts prevented, retry failures retained, all admitted jobs drain and full audit follows. No new family or probe tasks opened by this mode. [Proposal](MIXED-SCHEDULER-ADMISSION-PROPOSAL.md). Adopt as a measured three-worker-total trial alongside two historical workers; if resource limit drops, retain depth priority and continue independent work in later windows. No scientific threshold or task ID changes.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
python campaign_cached.py run --release-manifest PILOT-RELEASE.json --mode mixed --workers 3 --budget 900
```

After drain inspect per-lane counts, actual service time, system reserve and full state audit; use the standard unfiltered frozen queue for remaining probes once appropriate. The original source release remains valid. Later confirmation/holdout planning is result-blind and unreleased. The planner's explicit family52 TD baselines and grammar C transfer have nine synthetic checks; larger g8/g9 proposed growth-only rows and n>99 namespace extension require separate sealed execution support. No future-family rows generated.
