# MG5 exact-prefix operational review

## Synthetic g6 parity

Run from the MG5 worktree with one BLAS thread and a 3 GiB virtual-memory cap:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
python docs/material-time/mg-rel-05/benchmark_mg5_prefix.py
```

The harness used three fresh MG5 graphs in temporary directories, with the
nonregistered synthetic seed namespace `991122`, and compared native
`core.spectrum` with MG4 `depth_prefix.load_prefix()`. Every measurement used
generation 6, stream 206 and the same task model words on both methods. The
canonical `gs.serial` payload omitted only `numeric_continuation`.

| Branch | Graph SHA-256 | Snapshot SHA-256 | Canonical payload SHA-256 | Probe seed SHA-256 | Native / prefix seconds | Max RSS KiB | Stationary residual |
|---|---|---|---|---|---:|---:|---:|
| candidate, root 0 | `88e90da88559f0e8bb223ab6faaa660f59c40e1f03eb349ff1e4e5e0a559ba4d` | `73d70e8fceabf82fa1abb24a351a89955eec84483db0f70941ca2411e1ef0596` | `3e2389375aa6a71ae20e35414e8013b3353543ed40790d7d88c8cadaf98696eb` | `2900cc1134e1e780e298e08a81498dda7020d7cf57d788f12b84af06ceedbb6a` | 23.550 / 16.640 | 138,372 | 1.04e-16 |
| pure T, root 0 | `1f7bb3c8976a3bdfd84bf310cc3ddd2c62d57747e9a58676fc5b20930e3f4bd6` | `b630727441deb39adcbfa3ecd830b5653ff57ac542d57e0eb908481aa3d81125` | `334a1717c4fe85849ea82892cc24d5563a53d6d634a7a708550cb3b198082647` | `2900cc1134e1e780e298e08a81498dda7020d7cf57d788f12b84af06ceedbb6a` | 20.870 / 14.294 | 145,380 | 1.29e-16 |
| pure D, root 1 | `9cb5f55b951907123721d1f62136b3f070c3500a5c0376b638403b66dd8e114a` | `0967ef44b1d156a1e59d7136181856601e4bb794edff1a3a14664e4f047d720f` | `1dcfddf046ec1a0fa9edd46fd7cbb7b14ca8828658e76c520d80745178244ac2` | `f98c224a795a060fa35f053f89d29bfdea5472b0a80efcc350714119ffce64` | 19.269 / 15.599 | 145,380 | 6.58e-17 |

All three canonical payloads and probe stream hashes matched exactly; reported
maximum canonical payload difference was zero. Observed speedups were 1.42x,
1.46x and 1.24x respectively. The generated graph sizes were 37,326 vertices
and 46,656 edges in all cases. These are three synthetic graphs but one seed
namespace; this does not estimate repeated-graph precision or cover all MG5
model, grammar, perturbation or random-graph combinations. Projector/mode
optimization was not tested.

## Verified E1 g7 replication

Status: PASS, exact parity and no demonstrated speed gain. The sole admitted production input is frozen E1 row
`depth:f50-h201-r0-q05000-a02500-b02500-TD-pure_t:g7:base:spectrum`. Before
starting, `campaign.validate_release(PILOT-RELEASE.json, load_plan())` passed,
and `campaign.state(row, campaign.code_hash())` reported `COMPUTED`, matched
the frozen runtime revision, and verified the row's single output manifest
entry. The source cheap row, exact task/generation/base path, source row hash,
snapshot hash and graph hash all matched the native output provenance. The
graph was copied into a temporary directory, and the native task, state and
output were read-only. One child process was capped at 3 GiB with BLAS threads
set to one. The comparison used native MG5 RNG words for the exact task/model
and g7 stream 207.

| Measure | Value |
|---|---|
| Frozen task ID | `depth:f50-h201-r0-q05000-a02500-b02500-TD-pure_t:g7:base:spectrum` |
| Frozen runtime revision | `a7109966eada4f2e544ecac801783fce8d08d19c5f6997e65f84529851aa3766` |
| Native output manifest SHA-256 | `be65f3f1ef4413b14c55806032e4901d95dac09b143655c43352911ec44f9aea` |
| Source graph SHA-256 | `110aeb7f12e68c7178ab20d3c79ad55efd24322698e3967ba11b194240a1e600` |
| Source snapshot SHA-256 | `3427be44cd24e2900771daf471cac8ad219a6d3429da69002f44256b50e4eab5` |
| Vertices / edges | 223,950 / 279,936 |
| Native / prefix canonical payload SHA-256 | `9969a78941fc58c9f74cd3abdc7041e015b9e69e49d35c8a25771d1ab0fc88d8` / `9969a78941fc58c9f74cd3abdc7041e015b9e69e49d35c8a25771d1ab0fc88d8` |
| Exact payload difference | 0 |
| Probe stream SHA-256 | `00f2592ff4ee793d29737afcd4a8fb4197d19a2ad9f1a4f6f0c7065cebdb0731` |
| Native / prefix seconds | 386.535 / 494.210 |
| Native / prefix process max RSS KiB | 268,260 / 218,188 |
| Stationary residual | 2.03e-16 |

Prefix took about 28% longer on this concurrent host while using less RSS.
Exact numerical transfer is demonstrated for this single g7 task, but no g7
speed gain is demonstrated. Do not activate the prefix for E1-wide work from
the g6 result alone. This is one existing pure-T row and does not cover other
g7 branches/tags or randomized graphs.

## Operational worker limit proposal

`campaign_cached.py` remains outside the frozen scientific runtime. Its
resource gate allows depth jobs to request up to six workers while imposing
all of these limits on every dispatch wave:

- retain at least 5 GiB `MemAvailable` for the system;
- budget 768 MiB per depth worker, three times the observed ~250 MiB RSS;
- retain four logical CPUs after subtracting one-minute load average;
- cap all non-depth kinds at three workers.

At the reported host snapshot of 16 logical threads and load 7, a request for
four depth workers admits four. A request for six admits at most five, subject
to available RAM. This proposal has not been used for a live scheduler run.
The coordinator instead chose a measured 2 MG4 + 2 MG5 worker trial, leaving
this wrapper unactivated. `tests/test_campaign_cached.py` passed 11 tests,
including synthetic resource thresholds and dispatch capping.

## Evidence/code hashes

The exact command for the read-only g7 comparison was:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
python docs/material-time/mg-rel-05/benchmark_mg5_prefix.py --compare-verified-e1-g7
```

Release, task, source-row, source snapshot and graph provenance checks passed.
No native task, state or output was modified. Hashes of the final benchmark,
wrapper, test and report files are recorded in the accompanying agent report.
