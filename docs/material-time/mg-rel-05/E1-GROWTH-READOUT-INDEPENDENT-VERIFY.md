# Independent E1 growth readout verification

## Result

The published E1 growth-only readout passed an independent, read-only
reconstruction. The verifier checked the 832 source artifacts pinned in the
result JSON, reconstructed all 400 raw history rows from their growth, base
metadata and g7 cheap10 source files, rebuilt the fixed whole-history contrast
matrix, and reran its paired bootstrap. It did not open any depth artifact.

| Check | Result |
|---|---:|
| Histories | 201–208 (8) |
| Growth JSON | 400 hashes verified and values reconstructed |
| Base metadata JSON | 400 hashes verified and edge counts reconstructed |
| g7 cheap10 JSON | 32 hashes verified and F64 values reconstructed |
| Raw CSV | 400 rows matched JSON output |
| Contrast CSV | 83 rows; every denominator 8 |
| Whole-history bootstrap | 10,000 replicates, seed 20261222 |
| Recomputed simultaneous critical value | 2.6851754427244 |
| Maximum difference from published contrast means, intervals and SDs | 0 |
| Depth artifacts read | 0 |

The 83 published exploratory contrasts comprise 40 active/cumulative root gaps
(4 mixed branches × 5 generations × 2 measures), 20 pure-reference values
(pure T/D × 5 generations × 2 measures), 20 candidate-versus-balanced or
candidate-versus-identity paired differences (2 comparisons × 5 generations ×
2 measures), and 3 g7 F64 contrasts (root0, root1 and pooled). This is broader
than the main preregistered confirmatory contrast family. The exploratory
bootstrap critical value must not be copied into confirmatory power planning;
future power sizing must use the frozen protocol's primary families and
fixed target effects.

## Provenance and manifest status

The result JSON, raw CSV, contrasts CSV, E1 report, readout source and its
synthetic test all match their entries in
`E1-GROWTH-READOUT-MANIFEST.sha256`. The full manifest command reports four
other current files as different from its recorded hashes: `FINDINGS.md`,
`docs/material-time.md`, `DECISIONS.md` and `STATUS.md`. Their manifest hashes
match exactly the immutable PR63 source commit
`b6ab4814c52a9ad22e232e3791c6b35f6a6df22a`; the current append-only documents
have since changed. This is historical manifest drift outside the readout's
data and code files, not a mismatch in the 832 growth/cheap inputs.

## Reproduction

From the MG5 worktree root:

```bash
python docs/material-time/mg-rel-05/verify_e1_growth_readout.py
```

The verifier only reads the published E1 growth readout, its listed
growth/metadata/cheap10 inputs and its two CSV exports. It writes no files and
does not import the scheduler or read state/depth outputs.
