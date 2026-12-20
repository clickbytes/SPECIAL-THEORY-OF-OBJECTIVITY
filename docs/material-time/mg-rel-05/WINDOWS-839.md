# Operational addendum 08 — repeated audited admissions

The [dispatch graph](REMAINING-FLOW-839.md) resumes from a0486789. The
first admissions used the two 900-second commands at the end of
[NEXT_RUN](NEXT_RUN.md). MG4 and MG5 run independently. Only the coordinator
owns the MG5 scheduler. The [supervisor](continue_pilot.py) waits for
the first scheduler PID in each lane to exit before its first audit.
It uses one advisory lock per lane in the worktree Git directory. Do not
start a manual writer alongside a supervisor.

## Operation

Linux user services created for this invocation are transient. They can end
on logout or reboot. From this directory inspect services and latest audits.

```bash
systemctl --user status mgrel839-{history,pilot}.service --no-pager
journalctl --user -u mgrel839-history.service -u mgrel839-pilot.service -n 10
windows="$(git rev-parse --absolute-git-dir)/mg-rel-windows"
ls -lt "$windows" | head
```

To drain without admitting the next window, create the marker below. An
already admitted window finishes normally. The marker is shared by both lanes.

```bash
touch "$(git rev-parse --absolute-git-dir)/mg-rel-windows/PAUSE"
```

After a stop, verify neither service nor its workers are active. Inspect any
failure before removing the marker. From a drained checkout the following
commands start new transient units. Omit a completed lane.

```bash
rm -f "$(git rev-parse --absolute-git-dir)/mg-rel-windows/PAUSE"
for lane in history pilot
do
  systemd-run --user --unit="mgrel839-$lane" --working-directory="$PWD" \
    --property=Nice=5 "$(command -v python)" -u "$PWD/continue_pilot.py" "$lane"
done
```

For verification only, use the following on a drained copy. The native
audit reports are regenerated. These commands do not start simulation jobs.

```bash
python continue_pilot.py pilot --audit-only
python continue_pilot.py history --audit-only
python -m pytest -q tests/test_campaign_cached.py tests/test_window_handoff.py
```

## Boundaries and checks

* MG4 uses its original source checks, full-scope plan, two workers and
  independent extension audit. Its pending count excludes the 324 archived
  records. MG5 requires a validated pilot release, output audit, status
  report, E1 depth audit and reconciliation of the disjoint pending split.
  The clean a0486789 replay with the supervisor reproduced 963 historical
  and 8,457 mixed, 704 growth-only and 7,680 shared probe pending IDs.
* The first window exposed an idle-lane problem when a short CPU load
  increase left only long depth jobs active. From the next window the
  [mixed scheduler](campaign_cached.py) rechecks available slots every
  five seconds under reduced capacity. A regression test simulates a
  capacity change from two to four before either spectrum completes.
  The original tasks, worker, seeds, eligibility and limits are unchanged.
* Every worker inherits one BLAS thread and 3 GiB VM. Admission windows
  last 900 seconds plus drain and audit. Wait below 7 GiB available RAM
  or with less than four logical CPUs of load headroom. Stop on failed
  audits, two stalled windows or less than 15 GiB free disk. Disk space
  is checked at window boundaries. A long active job can delay a checkpoint.
* Once mixed work finishes, route the E5-only growth and then the shared
  probes through single-worker standard windows. The frozen worker retains
  all original fields. [Gap screening](gap_screen.py) inventories nested
  failures, invalid values, omitted null modes and excessive residuals.
  **All E6 relaxation results require independent verification**, including
  rows that pass the screen. See [B0](B0-TRANSFER-839.md) and
  [independent review](e5-trace-scratch-d839/REVIEW.md).
* Each normal drain writes a local log and digest summary under the Git
  directory. [Evidence archiving](window_evidence.py) appends a compact
  report, checksum, findings and project index. Full audit files are
  refreshed in place. Git publication remains a coordinator operation.
  Counts measure recorded coverage. A blocked or unverified outcome is
  never a successful measurement. No confirmation, blind validation,
  experimental solver, trace or event-level release is enabled here.
