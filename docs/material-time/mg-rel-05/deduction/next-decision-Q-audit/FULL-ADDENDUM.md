# Whole pinned snapshot parity extension

20 December 2026. After the 256-state matched benchmark succeeded,
freeze a single-pass verification of the full 17,680-task union at
the archived native 8,268/17,680 checkpoint 33696364c384d68cfc35598301498e87afdd8a5c.
Read the exact state catalog from that immutable Git tree. For each
canonical state in the catalog, require the live immutable state bytes
to match its archived Git blob before and after a native state/artifact
validation call under the frozen release revision. A row absent in the
catalog is PENDING as of that snapshot; ignore any subsequent state
created by the ongoing writer. Compare the returned full audit and
coverage report exactly with archived native JSON bytes interpreted
as objects. Retain all errors and wall-time/resource counts. No task,
worker, release or source artifact is modified and no active-state
snapshot is inferred from this historical read. The full audit consumes
the existing data once, not repeated native report passes.
