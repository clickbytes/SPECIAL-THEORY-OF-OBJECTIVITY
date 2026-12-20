# Concurrent queue observation

20 December 2026. Existing production supervisors remained active. These are copies of closed-window compact summaries from the production worktree. The SHA256 values match its append-only window manifest at capture; underlying per-task data are maintained by the production lane and are not independently replayed by this coordination checkpoint.

- history: 1,761/1,984 recorded (223 pending), window closed 2026-12-20T21:02:13Z. [Receipt](observed-history-1797800498520460167.json), SHA256 `9dc08490e2b15369eea05a31a2c4cf9ac05decc017bbd8364fa69009af5bb840`.
- pilot: 7,791/17,680 recorded (9,889 pending), window closed 2026-12-20T21:03:13Z. [Receipt](observed-pilot-1797800387504463003.json), SHA256 `0be70e31b871ae8fea142876ba9c966d999bbe93017c47032ffb4e3916155ac9`.

Both pilot and history lanes were active; no new writer was admitted. Family 51/52 release and analysis remain outside this checkpoint. The pilot receipt shows 1,505 mixed, 704 growth-only, and 7,680 shared-probe IDs pending. Shared probes require E6 independent checking and E7 observable scrutiny based on the separate N decision report.
