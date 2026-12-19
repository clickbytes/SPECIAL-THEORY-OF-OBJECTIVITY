# MG2-08 — time and scale identifiability

**DERIVED / CONDITIONAL.** Prior [clock/volume tomography](../../clock-volume-tomography-readout.md) gives ranks 3/6 for whole parallel trajectories, 6/6 for partitioned trajectories, 6/7 with unknown common gain, 12/13 with unknown density and gain, and 13/13 with an additional independent calibration. The present analysis retains those model assumptions.

## Variables and observations

| Variable | Model meaning | Direct observation and calibration |
| --- | --- | --- |
| Integer growth counter | Count of accepted substitutions | Event log and independent sequence indexing |
| Hamiltonian parameter tau | Parameter in dimensionless evolution equations | Phase as a function of tau for a specified Hamiltonian; a calibrated frequency standard is needed to infer seconds |
| Diffusion parameter t | Parameter of the graph Markov semigroup | Return probability or exit count; rate calibration and a separately defined path metric are needed |
| Clock indication C | Accumulated physical process phase or ticks | Count phase cycles or estimate process survival; establish independent rest frequency and detector response |
| Physical proper duration | Integral constrained by a calibrated spacetime measurement model | Independently timed and positioned trajectory with synchronized reference clocks |

For an observation model in which clock readings are C_a = g_a tau times a known process rate, the following equivalences apply.

| Transformation | Invariant measurements | Required discriminator |
| --- | --- | --- |
| g_metric -> Omega² g_metric | Null cones and causal order | Absolute length/time standard |
| rho -> rho/Omega² concurrently in 1+1 | Event counts | Independent density or volume calibration |
| tau -> Omega tau and g_a -> g_a/Omega | Clock readings and their ratios | Independent gain or reference process |
| Hamiltonian -> k H and tau -> tau/k | Dimensionless unitary evolution | Independent energy or frequency standard |
| Diffusion generator -> k L and t -> t/k | Heat operator and return curve | Independent attempt rate |

For two processes on the same path, a dimensionless ratio C_1/C_2 cancels common duration under the shared-rate model. Unknown relative gain g_1/g_2 remains. A comparison of this ratio at two speeds cancels constant relative gain but cannot distinguish speed-dependent readout bias from a process-dependent physical rate without independent detector calibration.

## Matched acquisition design

Use two distinct internal processes on the same transported system with separately measured rest rates f_1 and f_2. At two preselected speeds v_1 and v_2, plus rest, acquire phase or survival as appropriate to each process. Measure position and time independently using two synchronized reference detectors with calibrated baseline B. Estimate flight time T directly, speed v=B/T, and independently reconstruct the trajectory integral using path segments, including acceleration where present. For straight uniform motion the special-relativistic comparator is tau=T sqrt(1-v²/c²), conditional on the metric model.

For each process a, fit a dimensionless ratio R_a=C_a/(f_a tau_ref), where C_a is its counted phase in cycles and tau_ref is the independently inferred trajectory duration. For survival data use the likelihood for observed events under separately measured detector efficiency and competing loss rates. Independently estimate the same run's phase, speed, path, loss and detection-efficiency nuisance parameters. Report covariance between phase and trajectory estimates.

A design target of 1% relative process-ratio precision at two-sided 95% confidence requires an approximately 0.0051 standard error on the log ratio, under a Gaussian approximation. For two independent equal Poisson event counts with no nuisance uncertainty, this requires at least 76,832 effective events per process per setting (2/(0.01/1.96)^2). Phase measurements need a separate variance calculation from their instrument resolution. The target is illustrative and cannot establish actual feasibility without measured rates, losses, efficiency and trajectory uncertainty. Use held-out rest and moving controls to estimate systematic effects. A ratio consistent with unity would be a scoped two-process comparison.

**OPEN:** no actual independently measured common trajectory, two process phases, relative gains, loss model, or synchronized acquisition are supplied for MG-REL-02. Physical time/length calibration and the Lorentz gate remain unavailable on this evidence.

## Calibration-transfer audit

**REPRODUCED in the repository's locked numerical environment.** The system Python 3.13.5 environment (NumPy 2.2.4 and SciPy 1.15.3) fails the native regression at seed 30, producing 70 rather than the archived 68 candidates. Both the original 4c6e1ff implementation and the current InferenceGrid produce the same 70 in this environment. A direct, candidate-by-candidate recomputation agrees with the vectorized membership for all 775 candidates.

I installed the versions in the repository lockfile, NumPy 2.5.5 and SciPy 1.18.1, into an isolated temporary package directory. The same code and all 100 records reproduce within the existing tolerance. The locked environment native test passes. The recorded raw observation values and hashes are preserved in [default results](results.json) and [locked results](locked-results.json). The source evidence, archive, inference implementation and test tolerances are preserved.

Both environments use er=0.018413751026131835 and es=0.003207747419374416. The generated inputs differ: 277 of 327 rest frequencies (maximum difference .015667) and all six radial tails (maximum difference .00213). The underlying fixed rest values differ only by at most 1.69e-14, and all caps agree. The observed library-environment effect occurs before candidate classification. A further independent control supplied byte-identical probability arrays to both NumPy versions. The first 20 raw bit-generator outputs agree exactly, but the binomial sampler returns different counts at 277/327 settings, reproducing the respective original observation frequencies exactly; all seven multinomial bin counts differ. The discrepancy is isolated to the distribution sampling implementation or its numerical implementation within NumPy, rather than the input probability arrays, bit-generator seed or inference thresholds. See [shared probabilities](shared-probabilities.json), [RNG check](rng_check.py), and the outputs for [2.2.4](rng-2.2.4.json) and [2.5.5](rng-2.5.5.json).

| Warp | Tilts | System rest margin er-error | Locked rest margin | System included | Locked included |
| ---: | --- | ---: | ---: | --- | --- |
| -.04 | ±.15 | -3.8722e-5 | +6.8122e-5 | No | Yes |
| .06 | ±.35 | +5.5328e-5 | -4.1740e-5 | Yes | No |
| .12 | ±.35 | +2.4647e-5 | -9.2104e-6 | Yes | No |

All six changed memberships have positive radial margins in both environments. [Candidate differences](candidate-differences.json) records the exact indices and both direct and vectorized evaluations.

Seed 30 min265 is .059573824524 versus .059572270094 archived, min538 is .021473864236 versus .021473695269, and gain is -.038099960287 versus -.038098574825. Both environments produce 100 eligible cases, 67 wins, zero ties, and the same exact confidence interval to displayed precision. Only seed 30 differs beyond the test tolerance in the system environment. No correction to the archived numerical results is necessary.

### Reproduction

From the Time Matters root, the default command is recorded in [pytest.log](pytest.log). For the locked check:

~~~bash
python -m pip install --target /tmp/mg2-locked-numerics --no-deps numpy==2.5.5 scipy==1.18.1
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=/tmp/mg2-locked-numerics:src python -m pytest -q tests/test_calibration_transfer.py
~~~

[Locked test output](pytest-locked.log). To regenerate the independent seed and candidate diagnostics, execute [run.py](run.py) with the corresponding package path. The full native Time Matters suite is a separate release requirement and remains unverified here.
