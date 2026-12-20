# NEXT-96 · First prospective geometry check

All eight paired histories met the frozen matching criterion. This supports reviewing the feasibility of a distance comparison. No gap or other transport outcome was measured.

[Protocol](PROTOCOL.md) and [input manifest](FREEZE.sha256) were frozen at b62f119d before generation. The [pilot](pilot.json) contains all 16 untreated g3 controls, slots, births, tags, witness exchanges, rejection counts and checks. The [receipt](receipt.json) uses the common Q0 baseline as source commit. The pilot freeze is identified by its separate manifest. Runtime was 11.81 s under the single-thread, 3 GiB limit.

| Maximum Z spread divided by untreated Z | Root cases / 16 | Complete history pairs / 8 |
|---|---:|---:|
| Exact agreement | 11 | 3 |
| 1% | 14 | 6 |
| 5% | 16 | 8 |
| 10% (registered) | 16 | 8 |

The greatest spread occurred in h5 T. Short, middle and far Z values were 142,232, 127,616 and 129,112. Their span of 14,616 divided by 311,608 is 4.69%. The smallest spread was zero. The two-sided 95% exact binomial interval on complete-pair success is [0.6306, 1]. Eight successes cannot establish a high success rate on future histories.

Secondary support is limited. Distinct Z at fixed slots and band occurred in 9/16 short, 10/16 middle and 11/16 far cases. Only 5/16 had variation in all three, and no history had it for both roots. This bounded search cannot establish that other legal alternatives are absent. Do not infer a role for Z from agreement in Z. Any distance comparison would still change the endpoint pairing and cycles.

Of 3,756 proposals, 1,463 were feasible. Rejections included 1,301 without a far matching, 443 with an isolated far slot, 57 without a legal far witness under the search cap, 378 failing the short prefix test, 113 failing the middle prefix test and one incomplete group. Prefix testing checks both simplicity and connectivity. [Trace](trace.json.gz) lists all attempted orders with their validity and each proposal's half-open range of order indices and status. Standalone prescreening and final refinement also produce logged orders outside proposal ranges.

[Independent witness checks](../A3/revision/recheck.py) recomputed all 96 primary and alternative witness records, including repeated alternatives, by direct bridge deletion, Dijkstra distances and 960 full connectivity checks. A [native replay](replay_controls.py) using REC growth reproduced all 16 controls and checked proposal accounting. Run it from MG5 with the environment in the protocol.

~~~bash
python runs/NEXT-96/hour1/A/A3r2/replay_controls.py
~~~

The pilot stops at g3. These histories remain excluded from future inference.
