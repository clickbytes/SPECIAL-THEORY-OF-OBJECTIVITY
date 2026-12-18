# Gravity boundary control — vacuum inside a spherical shell

2026-12-18 · Supplemental exact GR calculation, distinct from stochastic graph tests. Known result, no new physical law. It addresses whether pressure, local matter density or local curvature alone can determine clock rate relative to a distant standard.

Take an idealized static, nonrotating thin shell with total Schwarzschild mass M, areal radius R>2GM/c² and whatever surface stresses are needed to maintain the chosen static solution. Assume zero cosmological constant, vacuum interior and exterior, regular center, asymptotic flatness. Use the same time coordinate t normalized by an ideal clock at infinity. Birkhoff's theorem fixes the two vacuum geometries; regularity sets the interior mass parameter to zero and continuity of the induced metric at the shell fixes the constant interior lapse.

    inside: ds² = −(1−2GM/(Rc²))c² dt² + dr² + r² dΩ²
    outside: ds² = −(1−2GM/(rc²))c² dt² + dr²/(1−2GM/(rc²)) + r² dΩ².

In the interior, local T_{μν}=0, Riemann curvature vanishes, and static observers have zero proper acceleration. With the common asymptotic normalization, their clock rate is dτ/dt=sqrt(1−u), u=2GM/(Rc²). Light from an ideal static clock inside is redshifted to a distant static observer: ν_infinity/ν_local=sqrt(1−u). Locally all interior clocks agree and the substitution t'=sqrt(1−u)t makes the interior metric Minkowski. No detectable local slowdown for an isolated interior laboratory follows. The comparison uses a clock and signal path outside the interior.

| Compactness u | Clock rate relative to infinity | Accumulated difference for 3600 s at infinity |
|---:|---:|---:|
|0|1|0 s|
|.001|.999499875|1.800450 s|
|.1|.948683298|184.740127 s|
|.5|.707106781|1054.415588 s|

An idealized shell with Earth mass 5.9722e24 kg and radius 6.371e6 m gives u≈1.3922623e−9, fractional difference 6.9613113e−10 or 60.14573 microseconds per day relative to infinity, neglecting rotation and any other masses. This is a hypothetical shell, not Earth's interior clock model or a proposal to construct one. Numerical values from the displayed formula with G=6.67430e−11 SI, c=299792458 m/s; precision illustrative.

Consequences: local curvature, local density and local pressure all vanish for infinitely many such interiors with different asymptotically referenced rates. A scalar made solely from these local variables cannot distinguish the cases. A relational theory must account for boundary/normalization information and propagation to comparison standards. An interior-only comparison cannot distinguish the shell from flat space. SIRA's static inference tools may continue to use pressure in their stated domains; pressure alone supplies no universal clock law. This is a read-only relevance note, no SIRA change. In a conformal or variable-standard representation, compare invariant dimensionless frequencies and matched boundary calibrations instead of interpreting coordinate lapse as a locally measurable material effect.

Sources: [The Cosmic Causal Mass, Universe 3, 38 (2017)](https://www.mdpi.com/2218-1997/3/2/38), targeted extract on the shell geometry, not adopting its cosmology. [Schwarzschild redshift, Introduction to General Relativity, Black Holes, and Cosmology, §V.9](https://academic.oup.com/book/56195/chapter/443487490), targeted extract on redshift relation. Derivation above follows directly from regular vacuum geometry plus lapse matching. No novelty or empirical claim.
