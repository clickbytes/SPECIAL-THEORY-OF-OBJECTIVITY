# Production queue checkpoint

20 December 2026, audit window ending approximately 20:59 CET. Both existing supervisors are active. The Q0 intake pinned the last fully archived windows at 6,138 MG5 pilot tasks and 1,561 MG4 depth tasks. The final coherent snapshot in commit 35d3222aa705065d9acba46a32b887bf2c4f0fc2 contains the corresponding raw output files and state records.

| Queue | Audited coverage | Outstanding |
|---|---:|---:|
| MG4 historical depth | 1,641 / 1,984 | 343 |
| MG5 pilot | 6,891 / 17,680 | 10,789 |

[MG4 window](../../../window-evidence/history-1797796443758418432.json) covers the original 324 focused tasks and 1,317 extension tasks, with 791 spectra and 1,052 verified ranks in the extension. [MG5 window](../../../window-evidence/pilot-1797796523114811547.json) reports no errors at 6,891 audited tasks. The E1 state-aligned readout checked 695 of 832 tasks, including 80 growth tasks and 615 of 752 depth tasks.

G1 pending-as-failure conservative one-sided lower success bounds are .52932 for T-root candidate, balanced and identity (7/8 passed and one pending), and .40031 for all five remaining branch/root combinations (6/8 passed and two pending). The required >2/3 bound is not met. The power calculation is unavailable pending completion. No confirmation or blind family was released. Reusing the same eight histories does not increase the sample size.

[Current E1 readout](Q/queue-readout/e1-6891.json) · [replay helper](Q/queue-readout/e1_checkpoint.py).

From the MG5 directory:

```bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
python runs/NEXT-96/hour1/Q/queue-readout/e1_checkpoint.py 35d3222aa705065d9acba46a32b887bf2c4f0fc2 /tmp/e1-6891.json
systemctl --user status mgrel839-{history,pilot}.service --no-pager
```

The helper restricts authorization to states present in the committed snapshot and verifies artifacts against those state manifests. It does not schedule computations. The supervisors continue according to [WINDOWS-839](../../../WINDOWS-839.md). Later results may reside locally before their next complete audit and publication. Never start overlapping production writers.
