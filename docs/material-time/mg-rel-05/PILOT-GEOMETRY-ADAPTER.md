# Family-50 pilot geometry adapter

Status: adapter and synthetic validation only. The live 17,680-row union/readout was not run.

## Behavior

`pilot_geometry_adapter.py` verifies `PILOT-RELEASE.json` ledger hashes, streams both released task ledgers, filters family 50 before opening any state or artifact path, then checks each consumed artifact against the state output manifest (path, byte size, SHA-256). Growth rows preserve raw base and 10% F64 values; the readout pairs 10% `shuffle − candidate` within history, root, and condition. Probe rows emit raw ball-volume, return, and MSD curves with the prespecified fixed-window mask, plus compact E6/E7 summaries, omitting per-vertex arrays. The readout fits pooled training-only RMS prefactors per observable and rule, then applies them unchanged to held-out generations. Missing state, manifest entry, artifact, malformed state, or hash mismatch remains explicit. The output is a valid bundle for `pilot_geometry_review.py` written with records serialized incrementally.

## Commands

```bash
python docs/material-time/mg-rel-05/pilot_geometry_adapter.py RELEASE_ROOT adapter-bundle.json
python docs/material-time/mg-rel-05/pilot_geometry_review.py adapter-bundle.json geometry-review.json
python -m pytest -q docs/material-time/mg-rel-05/tests/test_pilot_geometry_adapter.py
```

The first two commands are documented interfaces only; they were not run against live pilot state. Synthetic tests verify frozen ledger hashes, output-manifest artifact hashes, missing-state rows, fixed raw curve windows, and that family 51 state and blind grammar C state are not opened. The adapter/review synthetic suite has 10 passing tests. No family 51/52 state or artifact reads occurred in testing.

## Limits

E4 densification requires paired candidate/shuffle roots and 10% `bridges.F64`; records missing either remain unranked. E5 global prefactors use only generations 3–6 and remain unresolved with fewer than four valid points. Raw curves are capped at 4,096 points per observable; fixed windows with fewer than four points remain unresolved. The adapter does not generate any missing measurements or renormalize an individual graph.
