# Mixed pilot admission proposal

`campaign_cached.py` now has an opt-in `mixed` mode outside the frozen
scientific runtime. The default standard scheduler path is unchanged. Mixed
mode uses the same release validation, exclusive scheduler lock, verified
state cache and unchanged `campaign.run_one` worker.

## Admission policy

- Total worker cap is explicitly three (`--workers 3`).
- Two lanes admit E1 depth rows only. Their growth prerequisites must already
  be verified `COMPUTED`; this mode never admits E1 growth.
- One lane admits E2/E3 growth first, then E4 growth when no ready E2/E3 row
  remains. Existing row dependencies are checked before each dispatch.
- With reduced RAM/CPU headroom, fill available E1 depth lanes first up to
  `min(2, allowed_workers)`, then use a remaining lane for growth. If no E1
  depth is ready, the growth lane can run by itself.
- The existing resource gate recalculates before each wave: keep 5 GiB
  `MemAvailable`, budget 768 MiB per active worker and retain four logical
  CPUs after subtracting one-minute load average.
- At checkpoint, admission closes and every active worker drains before a
  full state audit. The summary records admitted and completed counts and
  final state counts separately for E1 depth, E2/E3 growth and E4 growth.

This mode does not start a second scheduler or alter native runtime files.
It excludes other task kinds and experiments. It is not activated for a live
queue.

Example command for a future coordinator trial, after the current native
scheduler drains and the release is revalidated:

```bash
python campaign_cached.py run --release-manifest PILOT-RELEASE.json \
  --mode mixed --workers 3 --budget 540
```

## Synthetic tests

`tests/test_campaign_cached.py` passed 16 tests. Mixed-mode fixtures verify
the 2+1 lane allocation, E2/E3 priority over E4, low-headroom depth priority
at one and two workers, prerequisite blocking, no duplicate admissions,
drain at checkpoint, final per-lane states, and use of the shared lock. The
test also confirms the frozen `campaign.code_hash()` is identical before and
after the synthetic scheduler run. No live task was executed.
