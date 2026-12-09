#!/usr/bin/env python3
"""L11 under tangency (2026-12-09). Imports archive/handover/seed_lambda/seed_lambda.py unchanged.

Forms of FOUNDATION: F1-end + F2-end (lambda = 0 and beta_lambda = 0 at mu_end) and TAN (min over
M_t <= mu <= mu_end of lambda = 0). The end scale is set through the module constant SL.M_PL_GEV.
Flow: SEED's three-loop Standard Model, one-loop singlet and seesaw neutrino, step thresholds.
Run: python analysis/l11-tangency/run.py > analysis/l11-tangency/output.txt
"""
import math
import os
import sys
import warnings
from dataclasses import replace

import numpy as np
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "archive", "handover", "seed_lambda"))
import seed_lambda as SL  # noqa: E402

warnings.simplefilter("ignore")
np.seterr(all="ignore")

M_PL = 1.22e19
END_SCALES = {"M_Pl": M_PL, "M_Pl/sqrt(2)": M_PL / math.sqrt(2), "reduced M_Pl": 2.43e18}
M_T, LAM_S, M_NU = 172.60, 0.1, 0.05e-9


def inputs(M_S, k, y):
    return SL.Inputs(m_t=M_T, M_S=M_S, lambda_S=LAM_S, kappa=k, y_N=y, m_nu=M_NU, vev_jump=k * k / (4 * LAM_S))


def trajectory(inp):
    """The same RK4 flow as SL.decode, but keeping lambda and beta_lambda (d/d ln mu) at every step."""
    M_S = inp.M_S if inp.M_S else 1e40
    M_N = inp.M_N if inp.M_N else (SL.seesaw_mass(inp.y_N, inp.m_nu) if inp.y_N else 1e40)
    z = np.concatenate([SL.match_at_mt(inp.m_t, inp.M_h, inp.alpha_s, inp.M_W),
                        [inp.kappa or 0.0, inp.lambda_S, inp.y_N or 0.0]])
    t0, t1 = 2 * math.log(inp.m_t), 2 * math.log(SL.M_PL_GEV)
    tS, tN = 2 * math.log(M_S), 2 * math.log(M_N)
    h = (t1 - t0) / inp.steps
    t, jumped, jstep = t0, False, -10
    ts, lams, betas = [t], [z[4]], [2 * SL.beta_full(z, t, tS, tN)[4]]
    for _ in range(inp.steps):
        if not jumped and t >= tS:
            z[4] += inp.vev_jump
            jumped, jstep = True, len(ts) - 1
        k1 = SL.beta_full(z, t, tS, tN)
        k2 = SL.beta_full(z + h / 2 * k1, t + h / 2, tS, tN)
        k3 = SL.beta_full(z + h / 2 * k2, t + h / 2, tS, tN)
        k4 = SL.beta_full(z + h * k3, t + h, tS, tN)
        z = z + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        t += h
        ts.append(t); lams.append(z[4]); betas.append(2 * SL.beta_full(z, t, tS, tN)[4])
    return np.array(ts), np.array(lams), np.array(betas), M_N, jstep


def minimum(inp):
    """min lambda over the range; mu at the minimum; whether it is interior (parabola through three points,
    except next to the step of the vacuum-value jump, where lambda is discontinuous and the grid value is kept;
    there the minimum is the value of lambda just below the singlet's threshold)."""
    ts, lams, betas, M_N, jstep = trajectory(inp)
    i = int(np.argmin(lams))
    if abs(i - jstep) <= 1:
        return lams[i], math.exp(ts[i] / 2), "threshold", betas[i], M_N
    if 0 < i < len(lams) - 1:
        a, b, c = lams[i - 1], lams[i], lams[i + 1]
        den = a - 2 * b + c
        s = 0.5 * (a - c) / den if den > 0 else 0.0
        lmin = b - 0.25 * (a - c) * s
        tmin = ts[i] + s * (ts[1] - ts[0])
        return lmin, math.exp(tmin / 2), "interior", betas[i], M_N
    return lams[i], math.exp(ts[i] / 2), ("end" if i else "start"), betas[i], M_N


def f1f2(M_S, start):
    """Newton on (kappa, y_N) for lambda(mu_end) = 0 and beta_lambda(mu_end) = 0 (as L11 in proofs/theory_space.py)."""
    def F(k, y):
        o = SL.decode(inputs(M_S, k, y))
        return np.array([o["state"][4], o["beta_lambda"]])
    k, y = start
    for _ in range(25):
        f0, e = F(k, y), 1e-5
        J = np.column_stack([(F(k + e, y) - f0) / e, (F(k, y + e) - f0) / e])
        d = np.linalg.solve(J, -f0)
        k, y = k + d[0], y + d[1]
        if max(abs(d)) < 1e-10:
            break
    o = SL.decode(inputs(M_S, k, y))
    return k, y, o["M_N"], o["state"][4], o["beta_lambda"]


def tangency(M_S, y):
    """kappa for which min lambda over [M_t, mu_end] = 0, at fixed y_N."""
    g = lambda k: minimum(inputs(M_S, k, y))[0]
    grid = np.arange(0.0, 0.30001, 0.01)
    hi = next(i for i, k in enumerate(grid) if g(k) > 0)   # StopIteration if none
    k = brentq(g, grid[hi - 1], grid[hi], xtol=1e-9)
    lmin, mu, where, beta, M_N = minimum(inputs(M_S, k, y))
    return k, mu, where, beta, M_N


def main():
    SL.M_PL_GEV = M_PL
    print("GATE: F1 + F2 at M_Pl = 1.22e19 GeV, m_t = 172.60, lambda_S = 0.1, M_S = 1e9, m_nu = 0.05 eV")
    k, y, mn, l, b = f1f2(1e9, (0.0695, 0.27))
    print(f"  kappa = {k:.4f}  y_N = {y:.4f}  M_N = {mn:.3e} GeV  (residuals {l:+.1e}, {b:+.1e})")
    gate = abs(y - 0.273) < 0.003 and 4.3e13 < mn < 4.7e13
    print("  gate (L11: y_N = 0.273 +- 0.003, M_N = 4.5e13):", "PASS" if gate else "FAIL")
    if not gate:
        sys.exit(1)

    print("\nF1 + F2 at three end scales (forms F1-end + F2-end)")
    print(f"  {'end scale':14s} {'mu_end':>9s} {'M_S':>7s} {'kappa':>8s} {'y_N':>7s} {'M_N (GeV)':>10s}")
    start = {1e9: (0.0695, 0.27), 1e3: (0.061, 0.27)}
    for M_S in (1e9, 1e3):
        for name, mu in END_SCALES.items():
            SL.M_PL_GEV = mu
            k, y, mn, l, b = f1f2(M_S, start[M_S])
            ok = abs(l) < 1e-8 and abs(b) < 1e-8
            print(f"  {name:14s} {mu:9.3e} {M_S:7.0e} {k:8.4f} {y:7.4f} {mn:10.3e}" + ("" if ok else "  NOT CONVERGED"))
    SL.M_PL_GEV = M_PL

    print("\nTAN: min over M_t <= mu <= mu_end of lambda = 0, kappa solved at each y_N")
    for M_S in (1e9, 1e3):
        for name, mu_end in END_SCALES.items():
            SL.M_PL_GEV = mu_end
            print(f"  M_S = {M_S:.0e} GeV, end scale {name} = {mu_end:.3e} GeV")
            print(f"    {'y_N':>5s} {'kappa':>8s} {'mu* (GeV)':>10s} {'where':>9s} {'beta_lambda at mu*':>19s} {'M_N (GeV)':>10s}")
            for y in (0.0, 0.1, 0.15, 0.2, 0.22, 0.24, 0.25, 0.26, 0.27, 0.28, 0.30, 0.35):
                try:
                    k, mu, where, beta, M_N = tangency(M_S, y)
                    mn = f"{M_N:10.3e}" if y else f"{'-':>10s}"
                    print(f"    {y:5.2f} {k:8.4f} {mu:10.3e} {where:>9s} {beta:+19.2e} {mn}")
                except (ValueError, StopIteration):
                    print(f"    {y:5.2f}  no kappa in [0, 0.3] gives tangency")
    SL.M_PL_GEV = M_PL


if __name__ == "__main__":
    main()
