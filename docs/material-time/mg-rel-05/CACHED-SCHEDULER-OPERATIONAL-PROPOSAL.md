# Cached scheduler operational proposal — 2026-12-20

Status: synthetic review only; not active and not a release change. Do not start it until coordinator admits a numbered operational amendment. `campaign_cached.py` remains outside the frozen scientific runtime hash.

## Proposed behavior

The wrapper uses the exact frozen release validation, task IDs, state paths, output validation, source revision, and unchanged `campaign.run_one` worker. It takes the existing exclusive `campaign.scheduler.lock`.

At restart it calls `campaign.state(row, frozen_revision)` for every row once, which verifies computed output manifests. It dispatches from this in-memory state map, refreshes the state for a task when its worker returns, and applies the same dependency rules. Failed, blocked, and unverified prerequisites persist a BLOCKED child with explicit dependency statuses. A probe with a blocked generation/tag cheap record is blocked only for that output. It does a full `campaign.state` audit over the entire union after the queue drains. Restart and drain both force complete state verification.

Immediately before submission, only the candidate row and its direct prerequisites are rechecked with `campaign.state`. If any state changed since the cached eligibility pass, the cache is updated and that row is deferred to the next dispatch pass. The native scheduler marks a child BLOCKED after a prerequisite reports FAILED; that child is otherwise terminal in the frozen implementation. This wrapper preserves the failure record in a sibling recovery archive, removes the canonical child state back to PENDING once every prerequisite computes successfully, then allows a retry. The underlying per-task failure log remains intact.

## Synthetic controls

The focused tests cover cached/native eligible ID equivalence, dependency-failure block persistence, corrupt-state retry, changed stale/corrupt preflight deferral, worker completion refresh, initial/drain full audit, failure-state archive and recovery after parent retry, and CLI contention on the same exclusive native lock. The 17,680 candidate task union is loaded from frozen ledgers only; no task worker or actual output is touched. For an all-PENDING in-memory state map, cached dispatch selected the same 64 eligible E1 growth IDs as the native eligibility function. A local scan measured 0.026 s for cached eligibility and 0.161 s for native eligibility with mocked in-memory status lookups (about 6.3× for this one synthetic pass). This excludes the required one-time full disk state audit and final full audit; those keep the same output-hash verification cost as native state checks.

Reproduce the focused controls and benchmark:

```bash
python -m pytest -q docs/material-time/mg-rel-05/tests/test_campaign_cached.py
```

Focused suite result: 8 passed. Wrapper SHA-256 `ab9c06764ab78da36f8254401b7d3214dadc26faccf832f6ff1af5f0cb2084ad`; test SHA-256 `dcb11623180fc2d464218d407b40c57276f527fd644fe66aa0ff6b29c56139f8`.

The proposed E1-growth command, after amendment approval only, is:

```bash
python docs/material-time/mg-rel-05/campaign_cached.py run \
  --release-manifest docs/material-time/mg-rel-05/PILOT-RELEASE.json \
  --workers 1 --experiment E1 --kind growth
```

No live queue was run to prepare this proposal. The native `campaign.py`, frozen task ledgers, pilot outputs, and release manifest were not modified.

CLI defaults remain `--experiment E1 --kind growth`. `--experiment all --kind all` maps to the unfiltered campaign selection and can admit all ready kinds after release validation and prerequisite checks. Selector test included in the focused suite. Latest wrapper SHA-256 `873a913caca5d4abbdfa5cdc5eec5ed19025c448d56e3006eb64dcb9ce2ce7b8`; tests SHA-256 `585122e719251e0b7f6b20cf3984539c280a36529ac2d6f46cf0d849d0d3d3c0`; suite 9 passed.
