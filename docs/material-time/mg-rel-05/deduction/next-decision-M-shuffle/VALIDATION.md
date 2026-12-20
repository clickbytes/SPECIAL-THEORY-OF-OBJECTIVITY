# Independent validation allocation locked before opening new histories

Use the untouched validation family word 0x4d334192, chronological histories 1–32 inclusive. This is the variance-only selected sample in [sizing.json](sizing.json). The primary g6 family, fixed ±.02 margins, four positive identity criteria and whole-history inference remain exactly as [PROTOCOL.md](PROTOCOL.md). All 32 attempts, both roots, all three rules and two matched controls. No replacement/interim scoring or adjustment. If fewer than32 complete, withhold a positive population-level shared-benefit decision and report coverage and all failures.

Primary run g6 with nested g3–g5, rank16 disturbed g5 on predetermined histories 1–8 only. After the core g6 run drains, independently replay validation histories 1–8 through g7 under their same seed words and source-rule birth streams; this is a fixed nested size extension, not an additional independent sample. All arms, base and 10% F64 g5–g7, no expensive g7 rank. Compare g6 prefix sequence, graph/tag hashes, active/cumulative composition counts and F64 exactly across core and extension. The g7 extension is descriptive only, with no new equivalence margin or U1/G1 promotion. Lower priority than full g6 core; preserve any resource block. No outcome-dependent selection. Independent native bridge/rank replay of selected history(ies) as in pilot; audit all sequence/age strata. Resource cap one thread, 3 GiB VM, nice 10. Original data directories remain untouched.

From this directory:

```bash
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
ulimit -v 3145728
sha256sum -c VALIDATION.sha256
nice -n 10 python experiment.py --family 0x4d334192 --count 32 --gmax 6 --rank-g 5 --rank-first 8 --output validation --freeze VALIDATION.sha256
nice -n 10 python analysis.py --family 0x4d334192 --folder validation --output validation-summary.json
nice -n 10 python experiment.py --family 0x4d334192 --count 8 --gmax 7 --output validation-g7 --freeze VALIDATION.sha256
nice -n 10 python analysis.py --family 0x4d334192 --folder validation-g7 --output g7-summary.json
```

The g7 summary's g6 primary family is duplicated via prefix replay and must not be added to the 32-history primary. Treat the g7 secondary rows descriptively.
