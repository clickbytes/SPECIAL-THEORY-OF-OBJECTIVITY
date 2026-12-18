# Scale dependence of one random graph order — fixed-calibration follow-up
2026-12-18 · Frozen after prior STO PR #33, before additional simulation. Conditional theoretical control, no physical theory or empirical claim.

Question: can an n-dependent ensemble of forward-edge random orders preserve multiple order statistics across size without fitting more than the previously frozen p0=.044 at n0=256? Here n-dependent p describes separate finite-size ensembles; it is not automatically a projectively consistent birth dynamics (a larger graph restricted to its first n labels will not generally have the n-ensemble law). Do not interpret size or birth label as physical time.

Three candidate scaling rules:
- inverse: p(n)=p0*n0/n;
- logarithmic: p(n)=p0*(n0/n)*ln(n)/ln(n0);
- square-root: p(n)=p0*sqrt(n0/n).

No additional fit. Independent seed 20261222. For each n in {128,512,1024,2048}, make 60 permutation reference realizations, and 60 forward-edge/transitively closed realizations for each rule. Same metrics r, 3-chain fraction t, and L/sqrt(n), and same tolerance as previous protocol: |delta| <= max([.02,.02,.10],3*pooled SE), for all cells. Compare 12 cells per rule and report all. One shared reference per size means model-to-reference comparisons are correlated; do not interpret counts of passes as independent tests.

Analytic checks: for labels separated by m>=1, expected number of directed paths is p(1+p)^(m−1). Markov's inequality bounds the probability of comparability by the minimum of one and that expectation. A no-direct/no-two-hop probability is (1−p)(1−p²)^(m−1), giving a lower bound on comparability. Weighted by n−m pairs at each m, these give bounds on expected r. For fixed p>0, the lower bound tends to 1; for p=k/n, the upper bound tends to zero. For p=k log(n)/n with k>1, for normalized gaps below 1/k the path bound tends to zero, yielding limsup r <= (1−1/k)^2; for k<=1 the limsup is zero. At k=p0*n0/ln(n0)≈2.03, this asymptotic upper bound is about .26, excluding a limit r=.5 for that scaling. This bound gives necessary k>=1/(1−sqrt(.5))≈3.414 for any logarithmic family with target .5, not a sufficient condition. No extrapolation of finite n simulations to physical spacetime.

Report and decision: if no rule meets all frozen metrics, keep exclusions confined to these families, calibration, scales, and tolerance. If a rule passes, test additional independently fixed invariants and quantum propagation later. No parameter retuning in this checkpoint. The known precedent includes Rideout–Sorkin's varying-coupling continuum tests reviewed by Surya 2019; our finite test is neither a novelty claim nor a refutation of that broader programme.
