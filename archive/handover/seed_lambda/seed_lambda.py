#!/usr/bin/env python3
"""SEED + foundation(lambda): a hypothetical generator of physical scales, written as code.

STATUS: a construction, not a derivation. It strings together pieces that each have a status of
their own (see STATUS below). Nothing here is a confirmed law.

Sections, in the order the hypothesis is stated:

    INPUTS       what is put in: measured numbers and the new particles of a non-empty desert
    CODE         the foundation F1-F4: conditions at the mirror point mu = M_Pl
    DECODER      the renormalisation-group flow from M_t to M_Pl, with thresholds
    SOLVE        find the unknown couplings for which the foundation holds
    STRUCTURE    scales of atoms, planets, stars and black holes from alpha, beta, alpha_G
    CLOCK        matter as a clock: Compton ticks, and the cap set by Lambda
    CLOSURE      a report of how well each condition is met

Physics conventions
    V = lambda |H|^4 + (kappa/2)|H|^2 S^2 + (lambda_S/4) S^4,  S a real Z2-odd singlet (dark-matter candidate)
    one heavy neutrino N with Yukawa y_N (L H N) and Majorana mass M_N (seesaw: m_nu = y_N^2 v^2 / (2 M_N))
    Standard Model running: three loops, from sm3loop.py (copied unchanged from clickbytes/seed,
    experiments/2026-12-07-iter134/rge134.py at commit 6f871ee; Buttazzo et al. 2013, arXiv 1307.3536)
    matching at M_t: Buttazzo et al. eqs. 55-60, as in seed experiments/2026-12-07-iter146/match146.py
    new physics: one loop, derived from the Coleman-Weinberg potential, step-function thresholds

Run:  python seed_lambda.py            (two worked examples; about a minute on one CPU core)
Needs: Python 3.8+, numpy.
"""
from __future__ import annotations

import math
import os
import sys
from dataclasses import dataclass, replace
from typing import Optional

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sm3loop as sm  # noqa: E402

# ---------------------------------------------------------------------------------------------
# Constants (CODATA 2022; astronomy and cosmology rounded, Planck 2018)
# ---------------------------------------------------------------------------------------------
C = 299792458.0
H_PLANCK = 6.62607015e-34
HBAR = H_PLANCK / (2 * math.pi)
G_N = 6.67430e-11
M_E = 9.1093837139e-31
M_P = 1.67262192595e-27
ALPHA = 7.2973525643e-3
E_CHARGE = 1.602176634e-19
M_SUN = 1.989e30
YEAR = 3.156e7
M_PL_GEV = 1.22e19                  # as in seed (match146.py)
V_HIGGS = 246.22                    # GeV
K = 1 / (16 * math.pi ** 2)

STATUS = {
    "F1 lambda(M_Pl) = 0": "hypothesis; about 2 sigma from the measured top in the pure Standard Model",
    "F2 beta_lambda(M_Pl) = 0": "met almost by itself in the Standard Model; with S it needs N",
    "F3 CPT mirror": "hypothesis (Boyle, Finn and Turok 2018), not used numerically here",
    "F4 Lambda from the history of matter": "hypothesis (Kaloper and Padilla 2014), structural only",
    "S and N one-loop terms": "derived here from the Coleman-Weinberg potential; thresholds as steps",
    "E_Omega relic abundance": "NOT implemented: the next step",
}


# =============================================================================================
# INPUTS
# =============================================================================================
@dataclass
class Inputs:
    """Everything the generator is given. Masses in GeV.

    None marks an unknown that SOLVE determines from the foundation."""
    # measured (Standard Model)
    m_t: Optional[float] = 172.57           # top pole mass
    M_h: float = 125.20                      # Higgs mass
    alpha_s: float = 0.1180                  # alpha_s(M_Z)
    M_W: float = 80.3692                     # W mass
    m_nu: float = 0.05e-9                    # heaviest light-neutrino mass, GeV (0.05 eV)
    # the non-empty desert: a scalar S and a heavy neutrino N
    M_S: Optional[float] = None              # scalar mass; None = no scalar
    kappa: Optional[float] = 0.0             # Higgs portal coupling at M_S
    lambda_S: float = 0.1                    # scalar self-coupling at M_S
    y_N: Optional[float] = 0.0               # neutrino Yukawa at M_N
    M_N: Optional[float] = None              # None = fixed by the seesaw from y_N and m_nu
    vev_jump: float = 0.0                    # tree-level threshold kappa^2/(4 lambda_S) if S has a vacuum value
    steps: int = 800                         # RK4 steps from M_t to M_Pl


# =============================================================================================
# CODE: the foundation, conditions at the mirror point mu = M_Pl
# =============================================================================================
def foundation_residuals(state_pl: np.ndarray, beta_lambda_pl: float) -> dict:
    """F1 and F2 as numbers that vanish when the foundation holds.
    F3 (CPT mirror) constrains the state, not the couplings; F4 (Lambda) is reported in CLOCK."""
    return {"F1: lambda(M_Pl)": float(state_pl[4]), "F2: beta_lambda(M_Pl)": float(beta_lambda_pl)}


# =============================================================================================
# DECODER: couplings at M_t, then the flow to M_Pl
# =============================================================================================
def match_at_mt(m_t: float, M_h: float, alpha_s: float, M_W: float) -> np.ndarray:
    """MS-bar couplings at mu = M_t (Buttazzo et al. 2013, eqs. 55-60). Returns (g1^2, g2^2, g3^2, y_t^2, lambda)."""
    dt, dh, d3, dw = m_t - 173.34, M_h - 125.15, (alpha_s - 0.1184) / 0.0007, (M_W - 80.384) / 0.014
    lam = 0.12604 + 0.00206 * dh - 0.00004 * dt
    yt = 0.93690 + 0.00556 * dt - 0.00042 * d3
    g2 = 0.64779 + 0.00004 * dt + 0.00011 * dw
    gY = 0.35830 + 0.00011 * dt - 0.00020 * dw
    g3 = 1.1666 + 0.00314 * d3 - 0.00046 * dt
    return np.array([5 / 3 * gY ** 2, g2 ** 2, g3 ** 2, yt ** 2, lam])


def seesaw_mass(y_N: float, m_nu: float) -> float:
    return y_N ** 2 * V_HIGGS ** 2 / (2 * m_nu)


def beta_full(z: np.ndarray, t: float, tS: float, tN: float) -> np.ndarray:
    """d z / d ln(mu^2) for z = (g1^2, g2^2, g3^2, y_t^2, lambda, kappa, lambda_S, y_N)."""
    G1, G2, G3, Y, L, k, lS, y = z
    b = np.zeros(8)
    b[:5] = sm.beta(z[:5], 3)
    aS = 1.0 if t >= tS else 0.0
    aN = 1.0 if t >= tN else 0.0
    y2 = aN * y * y
    # one-loop terms in d/d ln mu, halved for d/d ln mu^2
    b[4] += K * (aS * k * k / 2 - 2 * y2 * y2 + 4 * L * y2) / 2
    b[3] += K * (2 * Y * y2) / 2
    b[5] = aS * K * k * (12 * L + 6 * lS + 4 * k + 6 * Y + 2 * y2 - 4.5 * G2 - 0.9 * G1) / 2
    b[6] = aS * K * (18 * lS * lS + 2 * k * k) / 2
    b[7] = aN * K * y * (2.5 * y * y + 3 * Y - 2.25 * G2 - 0.45 * G1) / 2
    return b


def decode(inp: Inputs) -> dict:
    """Run from M_t to M_Pl. Returns the state at M_Pl, beta_lambda there (d/d ln mu) and the thresholds used."""
    M_S = inp.M_S if inp.M_S else 1e40
    M_N = (inp.M_N if inp.M_N else (seesaw_mass(inp.y_N, inp.m_nu) if inp.y_N else 1e40))
    z = np.concatenate([match_at_mt(inp.m_t, inp.M_h, inp.alpha_s, inp.M_W),
                        [inp.kappa or 0.0, inp.lambda_S, inp.y_N or 0.0]])
    t0, t1 = 2 * math.log(inp.m_t), 2 * math.log(M_PL_GEV)
    tS, tN = 2 * math.log(M_S), 2 * math.log(M_N)
    h = (t1 - t0) / inp.steps
    t, jumped = t0, False
    for _ in range(inp.steps):
        if not jumped and t >= tS:
            z[4] += inp.vev_jump
            jumped = True
        k1 = beta_full(z, t, tS, tN)
        k2 = beta_full(z + h / 2 * k1, t + h / 2, tS, tN)
        k3 = beta_full(z + h / 2 * k2, t + h / 2, tS, tN)
        k4 = beta_full(z + h * k3, t + h, tS, tN)
        z = z + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        t += h
    y2 = z[7] ** 2 if M_N < M_PL_GEV else 0.0
    k2pl = z[5] ** 2 if M_S < M_PL_GEV else 0.0
    beta_l = 2 * sm.beta(z[:5], 3)[4] + K * (k2pl / 2 - 2 * y2 * y2 + 4 * z[4] * y2)
    return {"state": z, "beta_lambda": beta_l, "M_S": M_S, "M_N": M_N}


# =============================================================================================
# SOLVE: the unknowns for which the foundation holds
# =============================================================================================
def solve(inp: Inputs, unknowns: tuple, start: tuple, conditions=("F1", "F2"), iters=12, eps=1e-3) -> Inputs:
    """Newton's method on the unknown fields of Inputs (for example ('kappa', 'y_N') or ('m_t',))."""
    x = np.array(start, dtype=float)

    def F(xv):
        out = decode(replace(inp, **dict(zip(unknowns, xv))))
        res = foundation_residuals(out["state"], out["beta_lambda"])
        vals = {"F1": res["F1: lambda(M_Pl)"], "F2": res["F2: beta_lambda(M_Pl)"]}
        return np.array([vals[c] for c in conditions])

    for _ in range(iters):
        f0 = F(x)
        J = np.column_stack([(F(x + eps * e) - f0) / eps for e in np.eye(len(x))])
        x = x - np.linalg.solve(J, f0)
    return replace(inp, **dict(zip(unknowns, x)))


# =============================================================================================
# STRUCTURE: the scales of objects from the three numbers (bare products, no prefactors)
# =============================================================================================
def structure() -> dict:
    beta = M_E / M_P
    alpha_G = G_N * M_P ** 2 / (HBAR * C)
    lam_p = HBAR / (M_P * C)
    return {
        "alpha": ALPHA, "beta = m_e/m_p": beta, "alpha_G": alpha_G,
        "atom radius (m)": lam_p / (ALPHA * beta),
        "largest planet mass (kg)": (ALPHA / alpha_G) ** 1.5 * M_P,
        "largest planet radius (m)": ALPHA ** -0.5 * beta ** -1 * alpha_G ** -0.5 * lam_p,
        "star mass (kg)": alpha_G ** -1.5 * M_P,
        "white dwarf radius (m)": beta ** -1 * alpha_G ** -0.5 * lam_p,
        "neutron star radius (m)": alpha_G ** -0.5 * lam_p,
        "luminous black-hole limit (M_sun, King)": 5e10,
    }


# =============================================================================================
# CLOCK: matter as a clock, and the cap set by Lambda
# =============================================================================================
def clock(H0_km_s_Mpc=67.4, Omega_L=0.685, Omega_m=0.315, age_Gyr=13.8) -> dict:
    H0 = H0_km_s_Mpc * 1e3 / 3.0857e22
    l_P = math.sqrt(HBAR * G_N / C ** 3)
    Lam = 3 * H0 ** 2 * Omega_L / C ** 2
    rho_c = 3 * H0 ** 2 / (8 * math.pi * G_N)
    M = Omega_m * rho_c * 4 / 3 * math.pi * (C / H0) ** 3
    return {
        "electron tick (Hz)": M_E * C ** 2 / H_PLANCK,
        "proton tick (Hz)": M_P * C ** 2 / H_PLANCK,
        "epsilon = Lambda l_P^2": Lam * l_P ** 2,
        "clock cap 3 pi/epsilon": 3 * math.pi / (Lam * l_P ** 2),
        "matter ticks so far": M * C ** 2 * age_Gyr * 1e9 * YEAR / HBAR,
        "v/M_Pl (clock switch)": V_HIGGS / M_PL_GEV,
    }


# =============================================================================================
# CLOSURE: one report
# =============================================================================================
def report(title: str, inp: Inputs) -> None:
    out = decode(inp)
    z = out["state"]
    res = foundation_residuals(z, out["beta_lambda"])
    print(f"\n=== {title} ===")
    print(f"input : m_t={inp.m_t:.3f}  M_h={inp.M_h}  alpha_s={inp.alpha_s}  M_W={inp.M_W}  m_nu={inp.m_nu*1e9:.3f} eV")
    if inp.M_S:
        print(f"        S: M_S={inp.M_S:.3g} GeV  kappa={inp.kappa:.4f}  lambda_S={inp.lambda_S}")
    if inp.y_N:
        print(f"        N: y_N={inp.y_N:.4f}  M_N={out['M_N']:.3e} GeV" + ("  (seesaw)" if inp.M_N is None else ""))
    print(f"output at M_Pl: lambda={z[4]:+.2e}  beta_lambda={out['beta_lambda']:+.2e}  y_t={math.sqrt(z[3]):.4f}"
          + (f"  kappa={z[5]:.3f}  lambda_S={z[6]:.3f}" if inp.M_S else "") + (f"  y_N={z[7]:.3f}" if inp.y_N else ""))
    for name, val in res.items():
        print(f"   {name:24s} {val:+.2e}   {'met' if abs(val) < 1e-6 else 'not met'}")


if __name__ == "__main__":
    print("STATUS of the pieces:")
    for k, v in STATUS.items():
        print(f"  {k}: {v}")

    # Example 1: the pure Standard Model. Unknown: m_t. Condition: F1 only.
    sm_only = solve(Inputs(m_t=None), unknowns=("m_t",), start=(171.0,), conditions=("F1",))
    report("Example 1: Standard Model, the top mass that makes lambda(M_Pl) = 0", sm_only)

    # Example 2: measured top, non-empty desert. Unknowns: kappa and y_N. Conditions: F1 and F2.
    ex2 = Inputs(m_t=172.57, M_S=1e3, lambda_S=0.1, kappa=None, y_N=None)
    sol = solve(ex2, unknowns=("kappa", "y_N"), start=(0.30, 0.56))
    report("Example 2: measured top + scalar at 1 TeV + seesaw neutrino, both conditions", sol)

    print("\nSTRUCTURE (bare scalings from alpha, beta, alpha_G):")
    for k, v in structure().items():
        print(f"  {k:42s} {v:.4g}")
    print("\nCLOCK:")
    for k, v in clock().items():
        print(f"  {k:42s} {v:.4g}")
    print("\nNot implemented: E_Omega (relic abundance of S). With it, M_S would be an output too.")
