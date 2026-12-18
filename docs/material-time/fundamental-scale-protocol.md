# Fundamental scale and Lorentz symmetry — frozen protocol (2026-12-18)

Status: exploratory analytic and synthetic study; no empirical fit, new physical law, or change to accepted claims. Companion to relational-scale-readout.md.

## Questions and preregistered gates

P1: Can one scalar scale determine a spacetime's causal signature or its Lorentz group? Construct equal-scale counterexamples. Conditional theorem: a linear transformation preserving a Lorentzian cone and an independently normalized volume must preserve the associated metric (dimension >= 3). Identify explicitly which inputs already contain Lorentzian information.

P2: Can a positive, local oscillator Hamiltonian produce both a rest-frequency scale and a shared relativistic continuum dispersion? Compare nearest-neighbor and fourth-order spatial stencils in a cubic lattice; fixed dimensionless gaps 0.1, 0.3, 0.7, 1.0; |ka| = 0.01, 0.1, 0.25, 0.5, 1.0. Directions [1,0,0], [1,1,0]/sqrt(2), [1,1,1]/sqrt(3). Record invariant-mass-squared deviation normalized to rest gap squared, directional spread, group velocity and comoving phase along group velocity. Continuum gate: at |ka|=0.01, relative dispersion residual < 1e-4 for each gap/direction; exact microscopic Lorentz invariance rejected if nonzero at finite k. Improved stencil should suppress leading quartic correction; compare at every nonzero k, not just favorable values. No fitting.

P3: For n=3 coupled fields with positive kinetic matrix and positive mass matrix, test a common spatial stiffness vs generic stiffness. In canonically normalized coordinates compare B=c²I (c=1), and B rotated diag(0.64,1,1.44), M rotated diag(0.01,0.09,0.49), deterministic RNG 20261218; 100 draws of independently rotated B and M. Test eigenfrequencies squared at k = 0, 0.01, 0.1, 0.5, 1.0. Shared limiting speed gate: maximum residual to m_i²+k² less than 1e-10 for all draws, and failure of generic model. Report low-k eigenvalue slopes (Hellmann-Feynman) and high-k limiting eigenvalues; identify needed symmetry rather than selecting B after testing.

P4: Does an illustrative IR flow erase unequal velocities? Use two toy beta functions d(delta)/d ln(mu/UV) = A delta and d(delta)/d ln(mu/UV) = A delta/(1+b ln(UV/mu)), with A in {0.01,0.1,0.5,1}, b=0.1, initial delta=0.1; scale separations 3, 6, 12, 19, 30 decades. Record residual relative speed and exponent needed to reach illustrative 1e-15 at 19 decades. These are sensitivity models, not measured physical beta functions or claims about a specific sector; mass thresholds may stop the running early. Check analytic formula, not fit.

P5: Demonstrate one-loop dimensional transmutation, with illustrative b=1/(16*pi²), g(UV) in {0.5,0.8,1,1.2,1.5,2}, and ratio sensitivity to ±1% g. Compute log10(Lambda/UV), compare common unit rescaling invariance, and distinguish physical dimensionless ratios from a unit choice. No assertion that this is a measured coupling or QCD's actual beta coefficient.

P6: Derive a conformal compensator construction, specify its observable content and the remaining unsolved cone/scale selection. Rank conditional routes by assumptions, independent predictions and falsifiability. No promotion to accepted hypothesis without an independent physical model and empirical test.

Numerical acceptance: deterministic JSON; two identical executions; analytic controls checked in unit tests. Preserve every negative outcome, including lattice anisotropy, unequal sectors, insufficient running, and absolute-scale ambiguity. No protocol changes after seeing outcomes; any additional test is a dated addendum.
