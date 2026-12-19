# Operational execution and independent checks

The frozen model, seeds, numerical gates, row count and task order are defined by [PROTOCOL.md](PROTOCOL.md) and [SOURCE-MANIFEST.sha256](SOURCE-MANIFEST.sha256). This operational supplement specifies the process cap, evidence checks and checkpoint cadence. It adds no model parameters or scientific measurement criteria.

## Stage run

Begin only when the coordinator confirms all 144 A4 cells have been reviewed. Launch at most three single-thread capped workers, retaining a 30-minute research checkpoint and shorter resumable admissions as needed. From the successor directory:

```sh
sha256sum -c SOURCE-MANIFEST.sha256
ulimit -v 3145728
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -c 'import resource; assert resource.getrlimit(resource.RLIMIT_AS) == (3*2**30, 3*2**30)'
python successor.py --stage breadth --workers 3 --budget 540
python successor.py --stage breadth --status
```

The 3 GiB virtual-memory ceiling is inherited by every worker in addition to the cap set by the source MG2-01 routines. The ceiling has been verified as `(3221225472, 3221225472)` bytes at preflight. Repeat breadth until 204/204 branch histories have final breadth records. The scheduler records every completed observation and admits no new branch task after its budget. The maximum runtime of already admitted tasks can exceed that budget. If interrupted, the same command reconstructs deterministic growth and resumes checkpoints.

```sh
python audit.py --stage breadth
python successor.py --stage extension --workers 3 --budget 540
python successor.py --stage extension --status
```

Repeat extension until 204/204 branch histories have final extension records, then:

```sh
python summarize.py
python audit.py --stage extension
python depth.py --status
```

The independent audit verifies exact event-sequence stage prefixes, candidate/shuffle block counts, pure and identity root complement controls, active tag counts replayed from the edge-index stream without constructing research graphs, delta identity records, snapshot hashes, canonical edge counts, degrees, connectivity, actual switch fraction and bridge-cutoff agreement. It also compares every cheap extension gate against the frozen A1 implementation on the persisted rows and reconciles final status counts with `cheap-results.json`. This audit reads evidence and writes `audit-breadth.json` or `audit-extension.json`; it performs no spectral or diffusion solves. Perturbation blockage, unperformed cells and pending audits remain separately enumerated. The conditional depth plan is reviewed separately; invoking `depth.py --status` writes planning/coverage results without spectral or projector calculations.

Retain source hashes, stage logs, incomplete and blocked records, and any code correction with a dated revision note and evidence compatibility statement. Do not edit the frozen source manifest to conceal a code revision. No scientific measurements were performed in preparing the operational supplement.
