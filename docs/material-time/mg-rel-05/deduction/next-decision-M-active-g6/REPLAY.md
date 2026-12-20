# Replay and coupling-bound receipt

The full off-ledger g6 run reproduced all 65 artifacts (32 history receipts, 32 integer telemetry files and one summary) byte-for-byte, including both primary intervals and the finite scaling estimates. [Replay log](replay.log). An additional exact integer audit of the recorded active motif disagreement count verifies all 1,188,864 paired kernel events against the observable coupling bounds. [Bound receipt](bound-check.log). The previous four-cohort mismatch analysis remains unchanged.

To reproduce the bound check from this directory:

```bash
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
ulimit -v 3145728
python - <<'PY'
import sys
from pathlib import Path
sys.path.insert(0,str(Path.cwd().parent/'next-decision-M-active-mismatch'))
from analyze import study
rows,events=study(Path.cwd())
assert len(rows)==128 and events==1188864
print('All',events,'paired kernel events satisfy the exact observable coupling inequalities.')
PY
sha256sum -c REPLAY.sha256
```

The original evidence manifest remains immutable.
