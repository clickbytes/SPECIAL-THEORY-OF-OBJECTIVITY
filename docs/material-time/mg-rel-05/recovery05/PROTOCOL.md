# REC05 · Matched deletion challenge

After [REC04](../recovery04/PROTOCOL.md) showed a large far/local gap
ratio, check whether the result depended on the choice of deleted edges.
Exploratory follow-up, frozen before new outcomes. All other growth
parameters, five arms, stream roles, measurements, timing and passive
replay rules follow REC04. Use 32 new histories, namespace 0x52564335,
both roots. Do not select or replace histories.

At g3 select the same twenty original oriented slots in both arms. Five
blocks of four slots allow two local pairs and two crossed far pairs
per block. A single pair cannot span both distance ranges by exchanging
orientation. Each slot keeps its original first endpoint, tag and position.
Only second endpoints are exchanged. Each block has eight different
vertices, slots never repeat across blocks, and every intermediate switch
must produce a connected simple graph. All local insertions span 2–4 hops
in the untreated g3 graph. Both far pairs must span at least ten hops
for both insertions. Use stream 5 to shuffle lexicographically enumerated
locally eligible pairs once. Scan two disjoint pairs in priority order,
trying cross pairing AC/BD before AD/BC. Accept the first feasible block
at each stage. Preserve all rejections as counts and record the slot
blocks. No spectral filter. Infeasibility blocks the complete analysis.

Use REC04's five g5 log-gap contrasts, decision rules and intervals verbatim
with bootstrap seed 202612208 and sign-flip seed 202612209. Same shape,
ordering, 20,000 bootstrap rows, 100,000 sign rows, plus-one p and Holm
over five, absolute tie tolerance 1e-14. Test the same predictions on
these new histories. The far/local and far/control ratios must both
exceed one with 99% intervals above one and Holm p <= .05 to retain the
long-link signal. Report local/control and both feedback effects even
when unresolved. The count differs from REC04 to permit whole blocks.
Compare direction across designs, never pool trials. This controls the
set of deleted edges and endpoint roles. Pairing itself still changes
cycles and bottlenecks. Neither procedure isolates path length as the
only possible explanation.
