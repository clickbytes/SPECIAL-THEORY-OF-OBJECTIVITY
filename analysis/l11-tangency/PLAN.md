# L11 under tangency: plan and prediction (2026-12-09)

Node F1 of the lab run of 2026-12-09 (clickbytes `lab/RUN-PLAN.md`): do two residents still fix y_N when FOUNDATION is read as tangency?

## Setup (fixed before the run)

- Tool: `archive/handover/seed_lambda/seed_lambda.py`, imported, not edited (SEED's three-loop Standard Model flow, one-loop S and N terms with step thresholds).
- L11's inputs (`proofs/theory_space.py`, `l11_vev_singlet_plus_seesaw`): m_t = 172.60 GeV, singlet with a vacuum value (jump kappa^2/(4 lambda_S)), lambda_S = 0.1, M_S = 1e9 GeV (also 1e3 GeV), one seesaw neutrino, m_nu = 0.05 eV.
- Forms of FOUNDATION used (RUN-PLAN rule 2): F1-end + F2-end (lambda(mu_end) = 0 and beta_lambda(mu_end) = 0), and TAN (min over M_t <= mu <= mu_end of lambda = 0). The desert here is not empty: two residents.
- End scales: M_Pl = 1.22e19 GeV, M_Pl/sqrt(2) = 8.63e18 GeV, reduced M_Pl = 2.43e18 GeV (set through the module constant `M_PL_GEV` from the script).

## Gate

Before any new run: F1 + F2 at M_Pl with the inputs above gives y_N = 0.273 +- 0.003 and M_N = 4.5e13 GeV (L11). If not, stop.

## Runs

1. TAN: for a grid of y_N in [0, 0.35], solve kappa so that min lambda over [M_t, mu_end] = 0; record kappa, the touching scale mu*, and whether the minimum is interior or at the end point.
2. F1 + F2 at the three end scales: y_N, kappa, M_N.

## Prediction (written before computing)

- TAN is one condition; with two couplings (kappa, y_N) it leaves a one-parameter family. **No y_N is fixed under tangency.**
- Along the family the touching scale mu* rises with y_N. For y_N below the F1+F2 value the minimum is interior (mu* < M_Pl, near 1e17 to 1e18 GeV at small y_N, close to the Standard Model's 4.8e17 GeV); at y_N = 0.27 it reaches the end point (that is exactly the F1+F2 point: lambda = 0 and beta_lambda = 0 at mu_end); above it the minimum sits at the end point with beta_lambda < 0, so the end scale returns. L11's y_N is the edge of the interior-tangency family, not a value selected by it.
- End-scale variants of F1 + F2: y_N scales roughly as beta_lambda(end)^(1/4) of the singlet-only trajectory: about 0.27 at M_Pl/sqrt(2) and about 0.23 at the reduced Planck mass; M_N about 4.2e13 and 3.3e13 GeV.
