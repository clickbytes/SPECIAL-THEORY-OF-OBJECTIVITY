# NEXT-96 · Replaying the independent matched-distance study

The [replication protocol](PROTOCOL.md), [plan hashes](FREEZE.sha256), [power model](power.py) and [code](replicate.py) were frozen at d562defe. The [Q decision](../../Q/Q1-r2/receipt.json) releases exactly the assigned family. The unused validation namespace stays closed.

## Reproduce or resume

From MG5, use the same environment as in the protocol. A completed record has a filename such as `history/h001.json`. Its inner hash covers the entire sorted record, including the SHA-256 of the freeze manifest. The program accepts intact records without repeating the simulation. It quarantines corrupt or mismatched records and recomputes the original history under the frozen rule. It never replaces a technically failed history with a different seed. An interruption before the atomic rename leaves no recognized partial history. An interruption during analysis does not invalidate completed histories.

~~~bash
set -euo pipefail
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
ulimit -v 3145728
dir=runs/NEXT-96/hour1/A/A4r2
sha256sum -c "$dir/FREEZE.sha256"
python "$dir/replicate.py"
python "$dir/verify_replication.py"
~~~

The first Python command resumes. The second independently reconstructs a fixed subset and checks every history's support decision and the sample statistics. For a complete recomputation in a separate clean checkout, copy the frozen sources without the generated A4r2 history files, receipt or results. Run the same commands. The recorded runtime and resource fields vary between runs. Compare graph, tag and birth hashes exactly and allow numerical precision in iterative eigenpairs. The per-history records include the entropy word and history index. These and the frozen streams regenerate all parent slots. Graph hashes use C-order arrays of little-endian 32-bit endpoint integers. Binary tag and birth hashes use one byte per bit.

## Why terminal ancestry suffices in passive replay

The g3 exchange changes only the second endpoint of each selected oriented slot. For a replacement with input (x,y), the fresh internal vertices have the same indices in every arm. Exactly one child contains y. This is the second child for T and the sixth for D. Every other child is identical across arms. Move the last slot into the selected slot as in REC05, then move the old label to the unique child carrying y. A never-selected label stays attached to its original edge under any slot relocation. The 216 original labels therefore remain unique. Swapping the twenty marked second endpoints on the resulting terminal leads reconstructs exactly the effect of replaying every graph independently. This argument depends on shared slots and shared births. It does not apply to active feedback.

The [independent checker](verify_replication.py) instead grows all four graphs by literal replacements with the native REC generator, using shared control births. The audit set is h1, h32, h64, h96 and h128, fixed before examining outcomes. It compares all graph, birth and tag digests for both roots at g3, g5 and g6. At g6 it recomputes every bridge volume by fundamental-cycle boundary counters and the gap by degree-weighted deflated block inverse iteration. Relative gap disagreement at or above 10⁻⁷ fails the audit. On all histories the checker recomputes support, the binomial interval, root effects, raw and adjusted t probabilities, simultaneous intervals, bootstrap intervals using resample multiplicities, and forecast errors. These checks are independent of the primary analysis implementation. They use the same archived sample.
