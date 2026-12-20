# D01-R1 scratch correction protocol

2026-12-20. Input N01/D01/D02 commit 31c12fcd5e5d43d13a013e8ed6fb9da725e3da69.
The following prototype is isolated. It does not modify scaling.py, a
worker, stored observations, task ledger, or release. No family 51/52 data.

Use the frozen normalized symmetric Laplacian and existing time settings,
kappa values and integrator steps. Heat probabilities at observation t
are sqrt(degree)*x divided by the observed mass. Verify finite values,
relative mass error <=1e-10 against initial mass, and total negative mass
<=1e-12 of expected mass. Clip only tiny negative values passing both
checks and renormalize; retain unclipped mass and clipped amount.
Report probability radii 50/90/99% and mass tails at thresholds 1e-3,
1e-4, 1e-5, with amplitude-squared metrics and amplitude thresholds
independently retained. Never silently interpret legacy L2 radii as
probability. Use the same leapfrog field recurrence and the centered
velocity v_n = (u_n-u_(n-1))/dt - dt*kappa L u_n/2 at observed time,
plus original backwards difference for parity. Report centered energy,
local energy radii and amplitude radii. Include t=0 and interval-detected
arrival counts, explicitly right-censored at last sample. Discrete
sampling cannot certify first continuous crossing between observations;
label sampled detection interval accordingly.

Uniform source: one independently drawn uniform vertex from a recorded
nonnegative seed word sequence in namespace 0x4e303152, stream 0.
Keep the existing deterministic central/peripheral ranking for parity,
explicitly label it as such. Permit explicit source mapping only for
isolated parity controls. A graph-size or relabeling change changes the
meaning of a sampled ID. Do not equate one draw to cohort mean.

Exact small checks:
- K2, path17 and star32 with prescribed endpoints and central roots,
  full grid times .25,.5,1,2 plus 0; all native kappa and dt values.
- Reproduce path17 source0 t1 probability radii (1,2,3) and L2 radii
  (0,1,2). Compare all heat fields to dense exact incidence solution
  within 1e-12; mass and nonnegativity tests must pass.
- Compare centered wave fields and velocities to exact dense solutions
  with fixed times and both steps. Fine-step worst errors should reduce
  by at least 3.5 times for each graph/source/kappa when coarse error
  is above 1e-12. Verify local energy sums equal centered global energy
  within 1e-10 relative. Verify field, backwards velocity and old
  amplitude summaries against frozen output using identical source
  controls; max field and old-velocity errors <=1e-12.
- Failure injection: wrong mass, negative mass above tolerance, nonfinite
  field, zero degree, invalid time grid and disconnected graph are
  rejected; tiny negative mass is surfaced. True initial detection at
  t=0 and no observed detection preserved in arrival counts.
- Source draw: over 4096 independently keyed synthetic seed words for
  n=17 check equal to independent NumPy SeedSequence reference and report
  counts. This deterministic verification of mapping is not a statistical
  test of PRNG quality.

Benchmark synthetic paired inputs g3, g4, g5, both first motif tags,
using frozen source IDs for equal workload. Compare complete legacy
propagation plus existing summary computations against the prototype.
One process per method, one BLAS thread, 3 GiB VM, nice 10. Run 2
repetitions per size/root/method in alternating order and record
wall time, process peak RSS and serialized output bytes. No production
speed claim beyond those measured fixtures. All sources, growth and
benchmark code are synthetic; new outputs use immutable manifests.
