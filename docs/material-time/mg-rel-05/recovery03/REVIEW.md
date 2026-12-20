# REC03 independent statistical review

2026-12-20. The [audit](independent.py) reads the [trial records](observations.json)
and checks the [reported estimates](analysis.json) without importing the
simulation, solver or analysis implementation. Run from this directory.

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
python independent.py
```

The [prespecified design](PROTOCOL.md) compares marginal features of each
arm. Dependence across arms can change uncertainty and observed estimates,
while their population mean difference depends only on the two marginals.
This argument assumes preservation of each arm's transition law. Both
roots share streams, so there are 32 independent histories. The signed
tests additionally assume symmetry under the null. The sign-flip p-values
use Monte Carlo sampling and the percentile intervals have nominal coverage.

The rewiring intervention preserves degrees while selecting for connected
graphs. It can introduce long-range shortcuts directly. A gap shift may
persist through passive inheritance alone. F64 has a fixed threshold even
as graph size increases. Neither endpoint identifies a general recovery
mechanism or an asymptotic universality class. Comparisons with passive
arms remain descriptive. The checks here use recorded diagnostics and
hash identities, without independently regenerating the graphs or solving
their spectra.

## Reconciliation

The first analysis compared floating-point sign-flip sums directly.
It counted 8,725 topology F64 exceedances, giving raw p 0.087259 and
Holm p 0.174518. All g5 arms have 6,222 vertices. Multiplying F64 by
6,222 recovers integer vertex counts within 1e-10. Summing those counts
across the two roots gives integer differences with one common positive
scale. The independent audit included exact ties using those integers
and found 8,737 exceedances, raw p 0.087379 and Holm p 0.174758.
The other three exceedance counts were unchanged. This numerical
correction leaves all four decisions intact.

Two exploratory shifts cleared the joint criteria. The topology gap
geometric mean ratio was 3.4012 (98.75% interval 2.9722–3.9102, Holm
p 0.000040). All 32 history contrasts were positive. Passive topology
replay yielded a descriptive ratio of 3.3651, consistent with persistence
of inherited shortcuts. The memory F64 shift was +0.012154 (0.005552
to 0.018990, Holm p 0.000150). Topology F64 and the memory gap ratio
remained unresolved. These claims are restricted to g5 and the specified
interventions. The smallest raw Monte Carlo p-value is 1/100001.

After correction, all 960 records passed the checks above. Independent
bootstrap multiplicities for 20,000 draws and a single 100,000-row sign
matrix reproduced the stored intervals, p-values, adjusted values and
decisions. All g3–g5 descriptive contrasts and g5 root means agreed
within absolute tolerance 1e-12.
