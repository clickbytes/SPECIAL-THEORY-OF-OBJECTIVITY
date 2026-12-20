# E5 trace-method amendment independent review

**Scope.** Result-blind review of `E5-TRACE-METHOD-AMENDMENT-PROPOSAL.md` only. No campaign files, manifests, rows, or trace outcomes were opened. This is a protocol review, not authorization to run family50.

## Assessment

The proposal has good boundaries: scratch calibration is synthetic-only; family50 is conditional and sidecar-only; grammar C and families51/52 are excluded; the 128-probe primary count and nested 32-probe sensitivity are fixed; source-uniform and degree-stationary return stay distinct; time masks and finite-window versus continuum targets are not to be changed after inspection; probe uncertainty is separated from whole-history uncertainty; and proposed compute/memory caps are explicit. The exact/analytic independent validation requirement is appropriate.

It is **not freeze-ready yet**. These changes are needed before coordinator freeze or any approval request:

1. **Freeze executable manifest rules.** Specify the exact row key and one-row-per-snapshot rule, eligible E5 condition IDs, roots/rules, required COMPLETE states, duplicate handling, and exact exclusions. Require graph and metadata hashes plus release ID and the trace-adapter input hash per row. The proposed 192-row ceiling and exact manifest hash are necessary but do not define this selection algorithm.
2. **Make seed separation concrete.** Define a domain-separated seed derivation using an amendment/version tag plus canonical row key, and state that the domain is disjoint from all existing campaign/generator streams. Pin generator/version, entropy-word encoding, probe ordering, and a hash of the complete ordered probe matrix (or stream). The 32-probe sensitivity must be exactly the first 32 probes from the 128 primary stream. Use a distinct domain for independent validator streams.
3. **Predeclare numeric validation gates.** The text says tolerances and an upper confidence-width limit will be frozen before scratch execution but gives no values. The numbered amendment must set exact return-bias and 95% interval-width thresholds, how they are aggregated across fixtures/times/source measures, and what happens on undefined estimates before the first scratch run.
4. **Specify bootstrap mechanics.** Bootstrap complete probe trajectories jointly across all time powers and both source measures, retaining their within-probe/time covariance. Freeze replicate count, RNG/domain, interval type, and curve/slope statistic. Separately define the paired whole-history resampling unit and replicate count, including how roots and rules travel together and how missing/unresolved rows remain in denominators. Do not treat a probe-only interval as an across-history interval.
5. **Add restart and artifact validity rules.** Before each snapshot and on resume, revalidate the frozen manifest, source release, graph/metadata hashes, estimator/validator hashes, masks, and seed/probe-order hash. Write each result atomically with those inputs and completion status. A partial snapshot must be discarded/recomputed unless a fully specified checkpoint format verifies the entire recurrence state; mismatched inputs must become stale, never silently resumed. Re-running a valid completed snapshot should be idempotent.
6. **Pin the runtime environment and preflight cost.** Record Python, NumPy/SciPy and sparse backend versions plus thread controls. Before any real computation, enumerate the eligible manifest without trace outcomes and calculate row-by-row matvec and conservative memory/time estimates. The 4 CPU-hour/3 GiB limits need a stop rule and one representative scratch benchmark at the largest synthetic graph size; any exceeding estimate blocks the phase instead of selecting a convenient subset.

The proposal’s fixed probe count, `128 × 512` upper matvec formula, one-worker cap, and 192-snapshot ceiling are useful. They do not by themselves establish that the exact manifest fits the budget or that the estimator satisfies a stated precision target. The manifest, independent validation, and restart design should be reviewed before freezing.

## Source hash

Proposal reviewed: `E5-TRACE-METHOD-AMENDMENT-PROPOSAL.md` SHA-256 `38636240948a07fabbda0c21f38fb564d9d858d1e02366881c2cbc30bffca76c`.

No real trace computation was performed or authorized by this review.

Checkpoint formatting normalization removed only trailing whitespace/blank lines from the reviewed proposal. Its content is unchanged; reviewed source SHA `38636240948a07fabbda0c21f38fb564d9d858d1e02366881c2cbc30bffca76c`, repository normalized SHA `d5f3cca93f0a83b0261132f46780ca0a41bbaa34fc09802f98aaac72aae4c132`.
