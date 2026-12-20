# Versioned growth-stage handoff

21 December 2026 00:15 CET. The native supervisor drained naturally
with [9332/17680 checked tasks](../../window-evidence/pilot-1797808039884267402.json),
668 remaining growth and 7680 probes. Historical 1984/1984 complete.
[Staging receipt](archive.json), source commit 9cdddebab1aafc25481d3100848998ae7608b92e.

The proposed one-pass manager recomputed all four drained reports on
the actual complete closed state. [Parity receipt](parity.json)
shows exact byte equality, including campaign audit/status, E1 depth
audit and gap screen. The actual one-pass plus retained E1-depth
and gap audit ran in 159.919 seconds; original supervisor had run its
audit/report separately. [Process log](parity.log). This is a measured
whole-window parity check. No assertion about a universal speed ratio.
The initial attempt to time the parity with /usr/bin/time was not run
because that executable is absent; the subsequent shell timing succeeded.

The [prospective wrapper](manager.py) invokes the native manager and
native campaign scheduler. Changes only operational routing, one-pass
audit/report and the separate stop-before-probe guard. Four tests
passed, including pre-probe successful hold, native routing and audit
failure semantics. The original workspace data and task code are unchanged.
Pinned running wrapper source 9e63cc4095e75f5f3af71933d394d74b511e3ab3 (exact source/checksum verified).
At 00:15 CET systemd transient unit mgrel839-pilot-v2 started with three
growth workers, one BLAS thread, 3 GiB VM per process and the native
load/RAM resource guard. The original pilot/history units had drained
and were inactive before the new unit acquired the native lock. The
authorised existing pause marker was removed. The new unit stops only
at the drained probe boundary or normal failure guard.

When all native growth is done, the separate corrected full-probe
release must be qualified. The 7680 original probe IDs remain pending
while the corrected version is reviewed, because actual original
grammar B gap measurements have omitted the null mode or failed.
Corrected tasks use separate provenance/IDs; original results actually
measured retain their own status. Do not equate release coverage
across methods without the explicit mapping and verification.

The first actual v2 [native compact receipt](../../window-evidence/pilot-1797808529513432316.json)
retains wrapper and one-pass source SHA256s, three growth workers and
stop-before-probe. [Archive verification](start-archive.json) source
b63863965dcb7530ee868acc9ccc7a129c4f10b1. At 00:18 CET three native pool workers were active; first
completed growth rows had reported RSS approximately 751–762 MiB.
