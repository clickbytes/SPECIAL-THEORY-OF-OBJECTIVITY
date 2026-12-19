# MG2-08 — review

The native test fails on system NumPy/SciPy and passes with the exact locked numerical versions. The archive's 68 candidates and all 100 rows are reproduced with locked dependencies. Direct candidate recomputation and the original source implementation verify the current inference rule. This is a numerical environment reproduction, and the shared-probability control isolates the deviation to NumPy distribution sampling, with identical first 20 raw generator outputs. The physical calibration design is conditional and lacks actual matched acquisitions. Independent cross-review of the acquisition design is pending.

## Coordinator follow-up on the numerical source

The two NumPy versions receive identical arrays of rest probabilities and radial bin probabilities. Raw generator outputs agree for the first 20 draws. The distribution calls still give 277 differing binomial counts and seven differing multinomial counts. The binomial outputs exactly reproduce the respective original frequencies. This rules out changed input probabilities as a necessary cause of the archived discrepancy and establishes an environment-dependent distribution-sampling change within NumPy. [Reproduction script](rng_check.py) retains the fixed input and both outputs.

## Independent quantum-agent audit of shared observation samples

**REPRODUCED** for the stored trace arithmetic. The independent [review script](independent-rng-review.py) and [results](independent-rng-review-results.json) confirm all 20 raw generator outputs match, 277/327 binomial counts differ, and 7/7 multinomial counts differ. Both binomial frequency streams are reconstructed exactly; converting multinomial counts into radial tails agrees with the corresponding recorded observations to 5.55e-17. Both count totals equal 300000. The inference thresholds are identical. The archived and environment-specific candidate sizes are 68 and 70, while aggregate eligibility and wins agree. This checks stored data independently; the existing main review provides the actual environment-dependent reproduction. No externally acquired physical calibration data are implied.
