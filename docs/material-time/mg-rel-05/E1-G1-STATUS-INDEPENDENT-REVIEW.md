# E1 G1 status and exact-binomial independent review

**Scope.** Result-blind source review of `pilot_review.py`, its exact-binomial helper in `mg5_stats.py`, and synthetic known-case tests only. No live E1 rows or outcomes were read.

## Checked behavior

Added and ran:

```bash
pytest -q docs/material-time/mg-rel-05/tests/test_e1_g1_exact_status_independent.py
```

Result: **3 passed**. The synthetic cases verify fixed eight-history denominators, missing-as-failure treatment, h202-style partial rows, and separation of G1 counts from continuous equivalence contrasts.

For each fixed branch/root arm, `summarize` counts only `g1_status == 'PASS'` as a success and uses `trials=len(histories)` (eight by default), irrespective of how many rows are present/computed. `PENDING`, absent rows, `BLOCKED`, and `UNVERIFIED` therefore remain in the denominator and count against successes; explicit `FAIL` also counts against successes but is not categorized as missing. `mg5_stats.clopper_pearson_lower` returns the one-sided exact 95% Clopper–Pearson lower bound `Beta.ppf(.05, k, n-k+1)` (zero when k=0). Synthetic 7/8 and partial cases agree with that formula.

The partial-history case remains n=8: two candidate/root-0 passes give 2/8 with six missing; one candidate/root-1 pass gives 1/8 with seven missing. No partial task or generation row inflates the trial count. The branch/root output includes the eight fixed arms.

G1 and equivalence outputs are separate. Changing a G1 status alone leaves the active-root-gap estimate unchanged; changing composition values alone leaves the G1 success count unchanged. Both candidate root-gap equivalence columns remain separate primary continuous contrasts.

## Gate interpretation to resolve

- The current summary exposes eight **marginal per-arm** lower bounds and does not compute a pooled G1 binomial or a G1 pass/fail status against a lower-bound threshold. `primary_power_plan` separately plans all eight G1 probabilities and refuses incomplete pilot arms; it is not an observed gate classifier.
- Do not pool all 8 arms × 8 histories as 64 independent trials: branch/root outcomes within one history are clustered. If a pooled all-arms gate is needed, define one history-level composite success (for example, all required arms pass) and compute a bound over the eight independent history blocks, with its own preregistered interpretation.
- If a decision requires all eight arm-specific lower bounds to exceed a threshold, the displayed CP bounds are each marginal 95% bounds. State that they are descriptive marginal bounds, or predeclare a familywise adjustment for the all-eight decision. The code’s future power plan allocates alpha over its 12 fixed primary components, but that does not make the reported `summarize` CP bounds simultaneous.
- Equivalence is presently represented through continuous contrast estimates/bootstrap intervals and fixed primary equivalence names; there is no separate observed `equivalence_gate_status`. Keep it independent of G1 and apply only its frozen margins when the readout layer is explicitly defined.

## Reproduction command prepared

Once the coordinator supplies the next drained/audited checkpoint designation and frozen release revision, use the fixed CLI with an absolute data root, exact release manifest, and 10,000 bootstrap replicates:

```bash
python docs/material-time/mg-rel-05/pilot_review.py \
  --data-root /home/ppotepa/git/labs/physics/STO-MGREL05-worktree/docs/material-time/mg-rel-05/data \
  --release-manifest /home/ppotepa/git/labs/physics/STO-MGREL05-worktree/docs/material-time/mg-rel-05/PILOT-RELEASE.json \
  --revision <frozen-release-code-sha256> \
  --output docs/material-time/mg-rel-05/e1-readout/partial-checkpoint-<coordinator-id>.json \
  --bootstrap-replicates 10000
```

The output name and revision placeholder should be filled only from the supplied checkpoint/release record. No command was run against live E1 data in this review.

## Hashes

- `pilot_review.py`: `bec70c21ce270126c0b0aa3889da629c3b1ec043d9eac246425657dbb75df6dc`
- `mg5_stats.py`: `84f0f8d06f36c328fcc331ebba03da8f8d64228b55606faa7eee677def3b384d`
- Synthetic tests: `a2458eabef74e27743a573d7b32281b8111bbef3897d4e3347c22fdc205de5bf`
