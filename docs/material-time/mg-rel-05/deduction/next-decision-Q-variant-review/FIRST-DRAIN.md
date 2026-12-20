# First live recovery drained audit

21 December 2026, 00:55 CET. The transient mgrel839-growth-recovery unit drained at approximately 00:55:16; status inactive/dead, Result=success, ExecMainStatus=0. The independent read-only comparison against the archived first failure receipt completed at 00:55:45. No native service or state was edited during this review.

| Archived state | Current native state | Count |
|---|---|---:|
| FAILED | COMPUTED | 44 |
| BLOCKED | PENDING | 560 |
| BLOCKED | COMPUTED | 12 |
| BLOCKED | FAILED | 3 |
| BLOCKED | BLOCKED | 30 |

All 44 original missing-trap failures recovered. The comparison verified each of their 50 original partial artifact paths and hashes within the native output manifest, the four added real trap artifacts and their schema/hashes, and unchanged native runtime hash. Every reopened original BLOCKED state has its archived version preserved. The three newly FAILED dependent states are the separate triangle initial-vertex validator issue under investigation. Remaining 30 BLOCKED require separate corrected recovery.

[Full drained comparison receipt](first-drained-recovery.json), SHA256 `87b6b12c5456b88a9bc69b708471ebe53531565e0e429b35a3d9169ce3a33693`.

The receipt captures this specific drained state, not the current status after future recovery. Reproduction requires the same drained native state and archived first-failure receipt. Run the existing root recovery_compare command using those immutable inputs. This checkpoint does not admit a worker.
