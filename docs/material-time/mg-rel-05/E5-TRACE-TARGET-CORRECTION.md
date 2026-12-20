# E5 trace-target and edge-count clarification

This append-only correction clarifies the regular synthetic trace table without modifying its existing report, CSV, or JSON artifacts. The original `ds_bootstrap_within_5pct` metric is calculated against the continuum targets (`ds=1` for the cycle and `ds=2` for square tori), while the table's “Exact finite-window ds” column reports a different finite-mask slope. Those columns must not be interpreted as if the bootstrap fraction used the finite-window value.

The archived raw per-probe curves and masks were resampled with the original 2,000-replicate count and seed sequence. The correction output reports both fractions explicitly. For these six rows, the fraction within 5% is 1.0 against both the continuum target and the exact finite-window slope. The equality here is a fixture result: the two targets differ by under 2.3%, and all estimates remain inside both 5% bands. The definitions still differ, so future reports must keep the labels separate.

Edge-count metadata also differs between artifacts. The regular trace benchmark's `m` is `S.nnz`, the count of directed nonzero adjacency entries, equal to twice the undirected edge count. The irregular binary-tree extension's `m` is `len(edges)`, the undirected edge count. The correction JSON names regular `m` as `m_adjacency_nonzeros` and records the conversion note. Compare edge counts only after converting regular `m` to undirected edges.

Reproduce the correction from the archived synthetic JSON:

```bash
python docs/material-time/mg-rel-05/e5_trace_target_correction.py
```

Source benchmark JSON SHA-256: `458af84d4c8a99d567c8fa4bccdb67946346eca8919a238b6d1022008bdbb1ec`
Correction script SHA-256: `e275102ccc069d8e9ba73c291df0a31d7a740326dadaae490c0559bf3d50b550`
Correction JSON SHA-256: `0d76dbcc09333338d8b52b80796df56c06f29621dd0d5144edc07c0237e50fca`
