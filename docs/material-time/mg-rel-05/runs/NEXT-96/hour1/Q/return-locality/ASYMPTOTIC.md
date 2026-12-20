# A fixed number of edits becomes invisible to most local probes

The [finite support identity](PROTOCOL.md) extends to any connected equal-degree graph pair of maximum degree three, on N labeled vertices, with at most s vertices incident to an edited edge. Assume s stays bounded as N grows. In REC05 passive continuation s≤40.

A radius R ball in the common graph has at most 1+3(2^R−1) vertices, even when some vertices have smaller degree. Consequently the fraction of vertices at common-edge distance at most R from the changed endpoints is bounded by

    s [1+3(2^R−1)] / N.

A uniform source outside that set has r≥R+1. Its closed adjacency walks agree through length 2R+2. The same holds for lazy transition returns at those integer steps. Fix 0<ε<1 and take R=floor((1−ε)log₂ N). The exceptional fraction is O(N^−ε), while the exact time window grows logarithmically. The same exceptional bound up to the factor 3N/(2M) holds for a stationary degree-weighted source. Thus agreement of averages over short local probes becomes inevitable for bounded edits and bounded degree even when the changed edges span large original distances.

A stronger locality statement holds for full discrete trajectories up to step R. Before crossing an edited edge, any walk stays within the common graph and must first reach an edited endpoint. For a source with r≥R+1, the transition weights and full endpoint distributions at every step up to R agree. Using common random choices along shared edges couples the trajectories exactly up to that time. The return-polynomial window is approximately twice as long because a closed path needs to get back.

For continuous-time simple random walk, one can couple the same Poisson jump counts and discrete transitions. The probability of a disagreement by time t is at most Pr(Poisson(t)≥r+1). For t=o(log N) and R chosen as above, this tends to zero for all but the exceptional fraction. An explicit bound follows from Markov's inequality, Pr(Poisson(t)≥r+1)≤t/(r+1). The mean total variation distance between transition rows therefore tends to zero for a uniform source. The stronger return bound in the protocol uses 2r instead.

These are graph-unit statements for fixed finite edits, including the special matched passive REC05 coupling. They do not bound slow-mode relaxation, the late-time relative return difference, long-range wave energy, active feedback or an intervention that replaces a nonvanishing proportion of edges. They demonstrate why a short-time clock match at factor one can coexist with persistent geometry-dependent global dynamics. A growing probe-time window and control sources near the edits are essential for a test which seeks sensitivity to both.

No additional data or inference enter these bounds. Proof uses only the bounded-degree ball count and the finite support argument. Numerical coverage and the source-specific checks remain in [the recorded secondary analysis](README.md).
