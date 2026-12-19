# MG2-04 review record

Independent-agent review pending. This record identifies the implementation controls and limitations for the assigned reviewer.

- Protocol and execution supplement precede implementation. The numerical continuation changed only the sparse eigenvalue residual check's target and convergence settings; the interrupted implementation and completed result remain available.
- The independent block implementation (verify.py) reconstructs the energy table through separately written scalar edge-energy expressions, and uses dense matrix exponentials instead of diagonalization. Review its zero-hopping trace comparisons against the sparse main run.
- The main code builds all labelled graph realizations, not an orbit-reduced truncation. All 16 terminal configurations are checked through global spin flips and four representatives retained.
- Graph–matter mutual information is a statistic of the measured graph class and internal configuration. The mixed population estimator has finite-sample error; its nonlinear mutual information is a plug-in estimate.
- Graph-class probability differences may correlate with different initial energies. The experiment is not an equal-energy preparation comparison.
- A signed four-edge loop distinguishes the signed Hamiltonian from the unsigned Hamiltonian under diagonal basis rephasing. The gauge W control compares transformed operators and states. Exact similarity establishes spectral equality; the sparse numerical comparison tests only one eigenvalue.
- No geometry or propagation gate is decided by these finite-gadget results.

Independent Agent A review completed for enumeration, Gamma=0 conservation, cycle frustration and the gauge-similarity identity. See [independent derivation and numerical comparison](review-geometry.md). All four exact class-probability controls agree with the computed artifact to within 3.35e-13. This review does not certify every statistical estimate.
