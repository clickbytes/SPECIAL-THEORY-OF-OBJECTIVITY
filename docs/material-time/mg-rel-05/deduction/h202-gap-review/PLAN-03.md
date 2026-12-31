# MG5-H203-OFFLINE-03 · second pilot history and sampling sensitivity

2026-12-31 UTC. Frozen locally after h202. Only route eligibility metadata
was checked for later pilot histories. No h203 graph bytes, statistics or
outcomes were inspected before this follow-up plan. No production dispatch.

Select the smallest history strictly above 202 in the 201–208 pilot with
all eight g7 candidate cells DEFERRED_G7_REVIEW and computed growth in the
pinned closed-100 census. This is h203. Same domains, labels, tags, graph
integrity, g6/g7 pairing and four prescribed radii as PLAN-02. Keep h203
if any input or test fails. Do not select alternative histories. Leave the
confirmation and blind pools closed.

Primary diagnostic. Replicate the g6-to-g7 transition count and 32-source
disagreement check for h203. Use exact bit-frontier sums and the native
32-source implementation. Expect more eligible cells at g7, but require
eight fail/pass pairs to reproduce the complete h202 pattern. Report all
exceptions. Evaluate each graph separately using the same inclusive ball
threshold. Hold at 180 seconds per graph on the bit stage.

Secondary diagnostic. For each of these 32 fixed graphs (h202 and h203,
g6 and g7, eight arms), count the per-source V64 array in original vertex
order and require its sum to match the aggregate. Compare the selected
32-source sum to the native algorithm. Use fresh simple random samples of
32, 128 and 512 distinct sources separately, 10,000 draws each. Generate
one NumPy default_rng stream for each (20261231, 603, history, generation,
grammar index B=0 or TD=1, root, tag index base=0 or 10=1, sample size).
Call choice(N,size,replace=False) once per draw. Record the count of
disagreements with exact eligibility by graph and sample size, with
pointwise 95% Wilson Monte Carlo intervals. Expect lower aggregate
misclassification at larger sizes. No claim about other graphs, independent
history count, universal error rate, or changing the native rule.

Run h203 first, then h202, each in increasing generation, B then TD, root
0 then 1, base then 10. For h202 require exact equality to all existing
bit sums. If the time budget expires retain complete cells, flag missing
ones, and do not claim a complete replication. The follow-up addresses
finite-radius eligibility only. No scaling fit or solver benchmark.
