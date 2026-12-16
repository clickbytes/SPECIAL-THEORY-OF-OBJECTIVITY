# K177: the closed-space fit of the minimal global form

Code: [`analysis/closed_fit.py`](../analysis/closed_fit.py). Tests: [`tests/test_closed_fit.py`](../tests/test_closed_fit.py). Status: **partly done, stopped early on request**. The run was cut before the last rows (see "Not done"). No JSON was saved; the numbers below are read from the run log.

## Question

Extending the flat fit of [discharge-plan.md](discharge-plan.md) (rows D3, D3b, D3c) with spatial curvature: how much worse than CPL does the minimal global form of sequestering fit when Omega_K <= 0 (closed)? Minimal global form: a thawing dark energy (w >= -1; the late step-down of the repository, or CPL restricted to w >= -1 at all a in (0, 1]) + a negative constant Lambda_res (0, or the H8 bound 0.42 % of the observed Lambda) + Omega_K <= 0.

## Registered prediction (verbatim)

'The restriction to closed space removes the curvature rescue: the best fit sits at Omega_K = 0 (the boundary) and the cost against CPL is 3 or more in chi^2 on all three samples (the flat step-down gave 3.6, 6.2, 8.5). Kill: a closed-space fit within 2 of CPL on at least two samples.'

(The 3.6, 6.2, 8.5 are Delta chi^2 against LCDM; the cost against CPL of the flat step is 3.6, 4.2, 4.8 in the repository's CMB block, computed below.)

## Sign convention

**Omega_K > 0 is OPEN (k < 0), Omega_K < 0 is CLOSED (k > 0).** E^2 contains + Omega_K (1+z)^2. D_M = (c/H0) sinh(sqrt(Omega_K) chi)/sqrt(Omega_K) for open, sin(sqrt|Omega_K| chi)/sqrt|Omega_K| for closed, chi = int dz/E. Same as Chen, Huang, Wang (sinn = sin, x, sinh for Omega_k <, =, > 0).

## Method

- Data, BAO rows, loaders, constants, optimiser (Nelder-Mead, adaptive, several starts) are the repository's (`discharge_full_fit.py` is imported, not copied). Supernova chi^2 uses the same trapezoid on the same grid and marginalises M; only D_M is curved. Data were downloaded to a separate directory (Pantheon+ from PantheonPlusSH0ES/DataRelease, DES-Dovekie from des-science/DES-SN5YR, Union3 from rubind/union3_release) and read with the repository loaders.
- Closed fits use Omega_K = -u^2, so the boundary u = 0 is smooth. Fits are started from the nested flat optimum, so a closed fit can never be worse than the flat one.
- Thawing: w0 = -1 + p1^2, w(a->0) = -1 + p2^2 (w is linear in a, so the two endpoints give w >= -1 on all of (0, 1]).
- Lambda_res = -eps (1 - Om - Orad - Ok), eps = 0 or 0.0042; the field density is the rest, E(0) = 1.
- CMB: Chen, Huang, Wang arXiv:1808.05724 Table 1, **read verbatim from the arXiv HTML** (a text extraction, not a model summary). It has four blocks: LCDM, wCDM, **LCDM + Omega_k** (R = 1.7429 +- 0.0051, l_A = 301.409 +- 0.091, omega_b = 0.02260 +- 0.00017, correlations R-l_A 0.54, R-omega_b -0.75, l_A-omega_b -0.42), LCDM + A_L. No owCDM block. R uses the curved D_M (their eq. 2 has no sinn; curvature enters through D_A). Two runs: **block A** = wCDM (the repository's, used for the regression), **block B** = LCDM + Omega_k (the only curved one). Both are summaries of the Planck likelihood for a model class; using either for dynamical dark energy is an approximation. Block B's mean is shifted from A (R by -1.4 sigma, omega_b by +1.6 sigma): it carries Planck's own pull toward closed space and the lensing-anomaly, which the flat models cannot follow, so B penalises flat models in a way A does not. The truth for a full likelihood lies somewhere between; it was not computed.

## Regression (step 1)

Flat fits with the repository's own code, this session: Delta chi^2 against LCDM, CPL 7.23, 10.38, 13.31; step-down 3.63, 6.23, 8.49 (Pantheon+, DES-Dovekie, Union3). Expected 7.2, 10.4, 13.3 and 3.6, 6.2, 8.5: **match to 0.1**. The new module in block A reproduces the same chi^2 (CPL 1412.97, 1639.15, 29.52; step 1416.57, 1643.30, 34.34; LCDM 1420.20, 1649.53, 42.83), and at fixed parameters its total equals the repository's `total` to 1e-6 on a synthetic sample (a test).

## Results (chi^2; "cost" = chi^2 minus flat-CPL chi^2 in the same block; Omega_K at the best fit)

LCDM, CPL, LCDM + Omega_K free, thawing and step were all done on all three samples in both blocks.

| model | block | Pantheon+ | DES-Dovekie | Union3 |
|---|---|---|---|---|
| LCDM flat | A | 1420.20 | 1649.53 | 42.83 |
| CPL flat | A | 1412.97 | 1639.15 | 29.52 |
| LCDM + Omega_K free | A | 1416.33, 10^3 Omega_K = +2.32 (open) | 1645.46, +2.37 | 39.03, +2.28 |
| CPL + Omega_K free | A | 1411.78, +1.43 (open) | 1638.34, +1.18 | 29.07, +0.91 |
| CPL + Omega_K <= 0 | A | 1412.97, 0 | 1639.15, 0 | 29.52, 0 |
| step-down + Omega_K <= 0 | A | 1416.57 (cost 3.60), 0 | 1643.30 (4.15), 0 | 34.34 (4.82), 0 |
| thawing + Omega_K <= 0 | A | 1418.22 (cost 5.25), 0 | 1646.43 (7.28), 0 | 40.37 (10.85), 0 |
| LCDM flat | B | 1417.48 | 1647.01 | 40.04 |
| CPL flat | B | 1411.69 | 1638.41 | 29.28 |
| LCDM + Omega_K free | B | 1416.63, +1.12 (open) | 1646.03, +1.22 | 39.25, +1.11 |
| CPL + Omega_K free | B | 1411.61, +0.39 | 1638.40, +0.14 | 29.26, -0.17 |
| CPL + Omega_K <= 0 | B | 1411.69, 0 | 1638.41, 0 | 29.26, -0.17 |
| step-down + Omega_K <= 0 | B | 1412.23 (cost 0.54), 0 | 1639.58 (1.17), 0 | 30.38 (1.10), 0 |
| thawing + Omega_K <= 0 | B | 1413.82 (cost 2.13), 0 | 1641.84 (3.43), 0 | 35.42 (6.14), 0 |

Reading:
- **Every closed-restricted fit sits on the boundary** (|Omega_K| < 2e-4; "0" above means below 1e-5, the one exception is the Union3 CPL in block B at -1.7e-4 with a chi^2 gain of 0.02). The closed step-down and thawing chi^2 equal the flat ones. Curvature adds nothing when it must be closed.
- Where Omega_K is free it goes **open** in all 12 cases but one (Union3 CPL, B: -1.7e-4, gain 0.02), small (1 to 2.4 x 10^-3), and the gain over flat CPL is at most 1.2 (A) or 0.1 (B). That agrees in sign with the repository's P0 (10^3 Omega_K = +0.6 to +1.1 +- 1.3, imported) and with the open-leaning prior art below.
- **Lambda_res = -0.42 %**: chi^2 changes by less than 0.01 in every row that finished (CPL, step, thawing on Union3; CPL and thawing on Pantheon+ and DES; step on Pantheon+). A residual that small is absorbed by the field parameters. Not a lever.

## Did the prediction hold?

**Partly; it depends on the CMB block, and the curvature half held in both.**
- "Best fit at Omega_K = 0": **held** in both blocks, all models, all samples.
- "Cost against CPL >= 3 on all three samples": **held in block A** (the repository's) for the step-down (3.60, 4.15, 4.82) and for the thawing CPL (5.25, 7.28, 10.85). **Failed in block B** for the step-down (0.54, 1.17, 1.10), and for the thawing CPL on Pantheon+ (2.13; 3.43 and 6.14 on the other two hold).
- "Kill: within 2 of CPL on at least two samples": **triggered for the step-down in block B** (all three samples); not triggered in block A.
- Why the cost is what it is: it is not a curvature effect at all. The closed fit equals the flat fit, so the cost is the cost of the step-down or the w >= -1 restriction, and it moves by 3 to 4 units between the two CMB blocks. The honest statement is that "the restriction to closed space removes the curvature rescue" is true (there is no rescue to remove: the data want Omega_K >= 0, not < 0), while the size of the remaining cost is not settled by compressed priors. A full curved CMB likelihood (plik or CamSpec with Omega_K) would be needed to choose between A and B. Note the repository's own D3k found that with the unbinned CamSpec likelihood the flat step gains about 0 over LCDM, so even block A may overstate the step.
- Also: the thawing CPL (w >= -1) is a worse stand-in for the global form than the step on all samples (flat, no curvature involved): it gains only 2.0, 3.1, 2.5 over LCDM in block A.

## Failure test

Swapping sin and sinh (the wrong sign convention) at fixed parameters, Omega_K = -0.005, LCDM: total chi^2 changes by about 161 on each of the three real samples (CMB part 881.7 to 1041.4, BAO 20.9 to 22.2, supernova part by only 0.15 to 0.24, because M absorbs it). Test `test_failure_wrong_sign_convention...` (synthetic) and the real-sample version (set `CLOSED_FIT_DATA`). All 17 tests pass with data (about 4 minutes), 15 pass and 2 skip without.

## Not done and limits

- Not finished (run stopped on request): Lambda_res = -0.42 % rows for the DES step-down and thawing closed fits, and the flat-with-Lambda_res rows for DES and Pantheon+ step and thawing. The finished rows show no effect, so these are expected to be equal to the Lambda_res = 0 rows, but that is an expectation, not a result.
- `closed_fit.py` writes a JSON and a table (`summary`) at the end of a full run; the interrupted run wrote none, so the numbers above come from its log (chi^2 and Omega_K only, not the BAO/CMB/SN split).
- CMB priors are compressed and for models they were not derived for (above). Only the two blocks were tried. The |Omega_K| <= 0.005 restricted range was not run separately: the curved block exists, and every closed fit is at 0 anyway.
- Supernova calibration: Pantheon+ without Cepheid calibrators, M marginalised, Union3 compressed to 22 nodes; r_d from a fitting formula (as in the repository). Single optimiser, a few starts, one restart; the step-down in particular has a flat chi^2 surface (z_s at the bound 0.1 on DES and Union3). The chi^2 values are reproducible to about 0.01 across the blocks' repeated rows (e.g. CPL flat with and without Lambda_res).
- Thawing is CPL with w >= -1, not a potential; a scalar-field solution (Dinda and Maartens do this) was not fitted.

## Is this already known?

Blunt answer: **the data side is known, the closed-space restriction as a test is not something I found.** Nothing found fits a closed universe, a thawing field and a negative constant together. Search was not exhaustive (web search plus page reads this session).

| paper | what it found | sign of Omega_K | read level |
|---|---|---|---|
| Gomez-Valent, Gonzalez-Fuentes, arXiv:2508.00621 | Planck + DESI DR2 + DES-Y5: standard plus **negative quintessence** (a field with negative energy density and positive pressure, not a negative constant), positive Lambda, **flat, no curvature**; chi^2 gain 18.3 against CPL 18.7 (3.26 vs 3.93 sigma) | none (not fitted) | full text of the HTML v2 as extracted by a fetch tool (tables as text; figures not read) |
| Mukherjee, Kumar, Sen, arXiv:2501.18335 | negative constant (AdS) + CPL evolving part opens a non-phantom region compatible with DESI + DES-Y5 + P-ACT; finite cosmic lifetime | abstract does not say; curvature apparently not included | abstract only |
| Dinda, Maartens, arXiv:2504.15190 | thawing quintessence **in a curved background** (their oTQ models, the realistic one called "open") fits DESI DR2 + CMB + Pantheon+ as well as flat w0wa: log-likelihood differences to w0wa +0.47, +0.37, -0.03; quotes 10^3 Omega_K = 2.3 +- 1.1 from the DESI DR2 paper | open (Omega_K > 0; positive term in E^2, models named "open"); fitted values in a figure I could not read | body text read (no tables or figures) |
| arXiv:2512.09486 (wCDM + curvature, DESI DR1 and DR2 + BBN + OHD + Pantheon+, **no CMB**) | mild preference for open space, below 2 sigma; DR2+BBN+OHD+PP Omega_K = 0.012 (+0.015/-0.025) | open (their Omega_k0 = -ck/H0^2, sinh for > 0) | text and Table 1 as extracted by a fetch tool |
| Turner et al., arXiv:2609.22470 ("Stress-testing the spatially flat Universe") | nonparametric curvature from SNe + BAO: Omega_K = +0.22 (Pantheon+), +0.33 (DES Dovekie), +0.26 (Union3), "mildly favour an open Universe" | open (inferred from the abstract; convention not stated there) | abstract only |
| DESI DR2 paper arXiv:2503.14738, Table V | with w0, wa free: 10^3 Omega_K = 1.1, 0.6, 0.8 +- 1.3 (as recorded in discharge-plan.md P0) | open-leaning, within 1 sigma of flat | imported from the repository; this session read only its abstract and introduction |

Search snippets only (not read): Planck-alone plik fits are said to prefer a closed universe at over 3 sigma, which is the opposite sign to every low-redshift result above; arXiv:2602.21169 reports that CPL extensions with an early negative dark-energy phase are disfavoured against CPL; arXiv:2505.10662 argues negative extrema of scalar potentials.

What this means for K177: (1) with dynamical dark energy the low-redshift data give Omega_K >= 0 or flat, never significantly closed, in every source and in this fit; the "curvature rescue" in the literature (Dinda and Maartens) is an **open** one, so a global form that needs closed space gets no help from it. (2) A negative cosmological constant with a non-phantom field is already published (2501.18335, flat or unstated). (3) Correction to a premise: 2508.00621 is negative quintessence, not a negative constant, so it is prior art for "negative-energy field", not for H13 as stated. (4) What I could not find is a fit of exactly this combination with the closed restriction; that is a small, cheap result and not a literature claim.
