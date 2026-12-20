# Operational addendum 02 — cached pilot admission

2026-12-20. Adopt `campaign_cached.py` only after the native queue drains. This is a scheduler optimization and recovery repair; the frozen scientific worker `campaign.run_one`, original/addendum ledger IDs, source and runtime hash `a7109966eada4f2e544ecac801783fce8d08d19c5f6997e65f84529851aa3766`, file formats and scientific criteria remain unchanged. The original CLI remains available for plan, validate, status, audit, report and native resume. The cached CLI uses the same exclusive lock, verifies the same release, audits all states at restart/drain, refreshes each completed state, verifies direct dependencies before dispatch, and preserves archived dependency-blocked records if a retry recovers a prerequisite. It does not open other release stages.

D synthetic dispatch benchmark on 17,680 candidate rows found matching native eligibility (64 E1 growth IDs) with cached eligibility .024 s vs .235 s with mocked in-memory states. Real savings are expected from avoiding repeated full output hashing, not inferred from that toy timing. D corrected CLI lock routing, direct dependency revalidation and failure recovery; B independently reviewed the same wrapper logic and passed eight focused tests. D then added explicit `all` filters with a ninth test. [Proposal](CACHED-SCHEDULER-OPERATIONAL-PROPOSAL.md). Final adopted source and test hashes are in the checkpoint manifest. Pilot scientific worker outputs remain at the same frozen revision. No state was rewritten as part of this operational amendment.

Start after a drained native admission:

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
python campaign_cached.py validate --release-manifest PILOT-RELEASE.json
python campaign_cached.py run --release-manifest PILOT-RELEASE.json --experiment E1 --kind depth --workers 3 --budget 540
```

All experiments/kinds use `--experiment all --kind all`. Keep native `campaign.py audit --release-manifest PILOT-RELEASE.json` as full independent stored audit at checkpoints. Runtime changes, if ever required, need separate revision and explicit provenance transfer; this amendment does not alter runtime code.
