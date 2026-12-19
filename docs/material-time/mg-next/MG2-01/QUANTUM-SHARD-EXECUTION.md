# Quantum-worker generation-6 remainder

The coordinator assigned T-random, T-extra and path, using the existing parallel operational shard with no model or parameter change. Initial T-random-first invocation was interrupted in the unshifted eigensolver after approximately 55 seconds before a cell completed. The traceback is preserved in quantum-shard-initial.log.

The reordered run uses path, T-extra, T-random with 390 seconds allotted after the initial interruption. The program stores each complete cell atomically. A final interruption or time budget leaves remaining cells pending under the original protocol.

If the random controls remain pending after the shard budget, T-random-diagnostics.py is the same existing geometry-before-projector operational method used by the geometry agent for D, with model identifiers 2 (growth) and 4 (matched random diagnostics) for T. It executes only the geometry/spectral phase and preserves projector status as PENDING. It does not alter graph seeds, spectral order, criteria or interpretations.

Final disposition: the reordered run was interrupted to prioritize random geometry before the checkpoint. Fourteen rows are complete in quantum-shard.json: path; four T synchronous fractions; and three nonzero T asynchronous fractions for each history 31, 32, 33. The next T history 34 2% calculation was interrupted within spectral quadrature, with trace preserved in quantum-shard.log. Nonzero T fractions for histories 34–36 remain pending.

The geometry-first T-random continuation completed all six rows in T-random-shard.json, preserving any unavailable projector statuses. All shard files returned to Agent A for consolidated merge.
