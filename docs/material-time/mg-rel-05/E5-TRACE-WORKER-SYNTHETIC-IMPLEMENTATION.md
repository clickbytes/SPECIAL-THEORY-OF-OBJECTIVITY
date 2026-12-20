# E5 trace manifest worker synthetic implementation

**Synthetic-only implementation for independent review. No family50 trace job or release manifest was created.** The worker accepts only descriptors explicitly marked synthetic and rejects grammar C, other families, non-base tags, histories/roots/generations outside the fixed narrow core selection, and conditions outside the fixed core cell. The scope is 160 rows: TD/B, histories 201–208, roots 0/1, q50/epsilon25, candidate, base, uniform-edge/single-edge, g3–g7. TD is recorded as the verified protocol-A genealogy alias. Its output manifest is marked `SYNTHETIC_ONLY` / `NOT_RELEASED`; incomplete fixtures are test-only and cannot imply the full 160-row selection. The prior 192-row expectation through g8 is superseded; no g8/g9 expectation is frozen.

## Implemented

- Manifest rows bind source snapshot file SHA-256, source row SHA-256, ordered-edge hash, canonical undirected graph hash, row condition, generation, size, and per-row sparse-matvec/edge-visit/storage preflight.
- The manifest pins Python, NumPy/SciPy versions, a NumPy build-configuration hash, and relevant thread environment variables. Its canonical checksum is revalidated by the worker.
- Seed entropy is derived from a versioned domain-separated string and canonical row key. The worker records probe and bootstrap entropy words, row-major probe order, hash of all 128 Rademacher vectors, and hash of the nested first-32 prefix.
- The sparse worker uses the fixed E5 time sequence and computes both `trace(S^t)/N` and the degree-stationary-weighted `trace(diag(pi)S^t)` estimates. It uses one full-128 threshold mask for nested-32 and conditional bootstrap comparisons, and also reselects the mask within each probe-bootstrap draw to capture mask-selection variation. It emits first-32 and full-128 mean curves, standard errors, per-time return bootstrap intervals, relative curve-RMSE intervals, conditional and mask-reselected `ds` intervals, and unresolved-draw counts. The same probe-bootstrap indices are used for both source measures, with a paired `ds_stationary - ds_uniform` interval.
- Outputs carry source, manifest, graph, code, seed, mask, and environment provenance. A payload checksum detects corruption. Writes use same-directory temp files, `fsync`, and atomic replacement. Retry revalidates the manifest row and source snapshot before deciding an existing output is complete; corruption or code/source/manifest mismatch refuses overwrite.

## Verification

`pytest -q docs/material-time/mg-rel-05/tests/test_e5_trace_manifest_worker.py` passed: **16 passed**. Tests cover fixed-scope rejection, source and manifest corruption, checksum corruption, retry/idempotency, atomic replacement failure, nested prefix/order hashes, numerical environment matching, unresolved short windows, paired-probe bootstrap output, independent cycle and irregular-star exact references, and a scratch validator gate. `py_compile` passed.

This worker reports within-graph probe uncertainty only. It does not aggregate real histories. Separate history-block resampling remains an analysis-stage requirement and is not implemented against family50 rows. The independent validator covers synthetic exact controls but does not establish release-scale cost or power against 5%/10% margins. Real native release/state/metadata verification, resource-wrapper enforcement, scratch calibration sign-off, and an independent 160-row manifest validator remain blockers; no real manifest is available.

## Artifacts and hashes

- Worker: `1048294ce7728a7608bef4284b8bd3c589c4b5ce3570893cfbfa8ecd14853efb`
- Independent validator: `8a1bc8acca24151e779606e6f4e0a85474dace6311d24f442c6e0f1dfddc801d`
- Tests: `0e5d780eb9fd6c05dc2b3f0fc279bfde3e4a355c9237f207efca0b4e9e604a2b`
- Proposal: `49768dba8538dd57c6368a071f97cec23b08cdddaa0f5584e35eec405c1ad040`
