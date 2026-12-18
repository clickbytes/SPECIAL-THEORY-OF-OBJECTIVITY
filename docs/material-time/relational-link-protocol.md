# Link valency in a causal sprinkling — locality control
2026-12-18 · Frozen after prior graph studies, before simulation. Known causal-set locality issue; no physical derivation.

In 1+1 Minkowski null rectangle 0<u<U and 0<w<W, an event linked directly to the origin has no intervening point in its causal interval. Homogeneous Poisson density rho with mean lambda=rho U W/2 gives link expectation:
E K = integral_0^1 integral_0^1 lambda exp(-lambda x y) dx dy
= integral_0^lambda (1-exp(-z))/z dz
= log(lambda)+EulerGamma+E1(lambda).
Conditional on N events, sorting u and counting successive record-low w is equivalent to counting minimal elements (future links of origin). E[K|N]=H_N (H_0=0). This expectation diverges logarithmically as lambda grows; known continuum causal sets have infinite future link valency in the infinite region. No causal link is spacelike; graph adjacency and finite spatial-neighbor dynamics are distinct. A finite rectangular cutoff with fixed proper volume and boosted axes preserves Poisson statistics, while a generic coordinate radius cutoff can select a frame.

Freeze mean events lambda in {10,100,1000,10000,100000}, 300 independent trials for each, seed 20261223. Compute number of record lows in random order given Poisson N, report means and SE, expected value via analytic expression, compare to prior scale-free fixed-neighbor intuition. No sampling-based claim of almost-sure divergence; the infinite valency theorem is established separately in Surya (2019), section on manifold-like order links. A growth in expectation does not by itself prove almost-sure infinitude. Distinguish algorithmic finite-domain truncation from a physical graph with uniformly bounded degree. Include exact conditional H_N checks for deterministic small permutations by enumeration, n=1..6.
