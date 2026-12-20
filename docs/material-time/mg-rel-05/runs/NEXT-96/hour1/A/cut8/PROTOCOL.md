# Eight-slot exact-length intervention · archival feasibility only

Use the 64 untreated REC05 g3 controls only. Retain the previous four-slot failures. Reuse the [R2b cut bank](../../Q/cut-matching-r2/PROTOCOL.md), eligibility bands, 50,000 four-slot proposal cap, graph and band order, PCG64 stream and deterministic modal priority unchanged. Compute the untreated reference gap independently from the control edges. No treated outcomes, fresh histories, responses or blind data. This is a new bounded algorithm, without a claim of exhaustive support.

For every block with four distinct oriented slots and eight distinct vertices, compare its baseline pairing and each of the two allowed crossed pairings. Require every inserted length in the band, measured on the untreated graph. Encode the integer length histogram difference. Exclude zero differences to isolate the new cancellation mechanism. Orient each difference so its first nonzero coefficient is positive. Group blocks by this canonical vector. Within a group, two blocks with unequal canonical changes in crossing count give an exact cancellation by reversing one block. The eight slots must jointly have sixteen distinct vertices. Require different total crossing counts of the same untreated cut.

Within each eligible mode, scan source proposals in ascending order, first crossed pairing before second. Join each block against previously seen blocks of the same key and differing crossing change, in insertion order by crossing change and then proposal. Cap at 50,000 attempted joins per mode including overlaps. For each disjoint candidate, concatenate the earlier block's two swaps and the later block's two swaps for each arm. Try the forward order then reverse if needed. Require simplicity and connectivity after each switch. Stop at first legal witness, otherwise continue in modal order. Retain all cells, counts, modes, failures and witness details. Recompute lengths by unweighted Dijkstra on the untreated graph and verify every prefix independently by full BFS. Verify common deletion, orientation, degrees, tag identities and the final total crossing count. Report Z span descriptively only, normalized by untreated Z. No Z filtering. Report numbers with legal witnesses for each band, separately by root and complete paired history.

From MG5 execute under a 3 GiB virtual memory limit with one BLAS thread.

~~~bash
dir=runs/NEXT-96/hour1/A/cut8
sha256sum -c "$dir/FREEZE.sha256"
python "$dir/cancel.py"
~~~
