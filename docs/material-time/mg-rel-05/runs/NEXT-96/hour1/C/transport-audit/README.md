# Direct full-graph verification of ancestral transport

20 December 2026. A separate [implementation](direct.py) verified the
[coordinator's reduction](../../Q/ancestral-transport/README.md) for all
256 passive REC05 graphs at g3 and g4. It does not import the reduction.
It constructs the full unit-edge incidence Laplacian, grounds original
vertex 173 and solves for all 173 other original unit-current sources.
The original-vertex block gives each distinct pair's effective resistance.
An unweighted full-graph traversal checks distances from all 174 sources.
Every graph contributes 15,051 unordered pairs to the means. Comparisons
use the aggregate and terminal entries in [levels.csv](../../Q/ancestral-transport/levels.csv).

[Observed differences](full.json) in mean and terminal distances were zero.
Maximum relative errors were below 1.92e−13 for mean resistance and
mean commute time and 2.56e−13 for terminal resistance. The largest
absolute current residual was below 5.69e−14. The commute comparison
uses 2M times resistance and does not simulate walks. These checks cover
the published means and terminal values on the same inputs. They do
not independently validate g5, g6 or the individual descendant weights.

```bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
python direct.py | cmp - full.json
sha256sum -c EVIDENCE.sha256
```
