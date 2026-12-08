"""Iteration 134: Standard Model renormalisation-group running of g1, g2, g3, y_t and lambda (MS-bar).

Beta functions transcribed from Buttazzo, Degrassi, Giardino, Giudice, Sala, Salvio and Strumia,
arXiv 1307.3536, appendix B (eqs. 96-101), read from the LaTeX alt-text of the ar5iv HTML on 2026-12-07,
up to three loops; y_b and y_tau are dropped (their contributions are below the precision used here).
Variables are the squared couplings, x = (g1^2, g2^2, g3^2, yt^2, lambda), t = ln(mu^2); g1 in SU(5) normalisation.
Convention of the paper: V = lambda |H|^4 - m^2 |H|^2, so lambda = M_h^2 / (2 V^2) at tree level.
"""
from __future__ import annotations

import math

import numpy as np

K = 1 / (4 * math.pi) ** 2


def beta(x, loops=3):
    G1, G2, G3, Y, L = x
    # gauge
    b1 = G1 ** 2 * (K * 41 / 10)
    b2 = G2 ** 2 * (K * -19 / 6)
    b3 = G3 ** 2 * (K * -7)
    if loops >= 2:
        b1 += G1 ** 2 * K ** 2 * (44 * G3 / 5 + 27 * G2 / 10 + 199 * G1 / 50 - 17 * Y / 10)
        b2 += G2 ** 2 * K ** 2 * (12 * G3 + 35 * G2 / 6 + 9 * G1 / 10 - 3 * Y / 2)
        b3 += G3 ** 2 * K ** 2 * (-26 * G3 + 9 * G2 / 2 + 11 * G1 / 10 - 2 * Y)
    if loops >= 3:
        b1 += G1 ** 2 * K ** 3 * (Y * (189 * Y / 16 - 29 * G3 / 5 - 471 * G2 / 32 - 2827 * G1 / 800) + L * (-9 * L / 5 + 9 * G2 / 10 + 27 * G1 / 50)
                                  + 297 * G3 ** 2 / 5 + 789 * G2 ** 2 / 64 - 388613 * G1 ** 2 / 24000 - 3 * G3 * G2 / 5 - 137 * G3 * G1 / 75 + 123 * G2 * G1 / 160)
        b2 += G2 ** 2 * K ** 3 * (Y * (147 * Y / 16 - 7 * G3 - 729 * G2 / 32 - 593 * G1 / 160) + L * (-3 * L + 3 * G2 / 2 + 3 * G1 / 10)
                                  + 81 * G3 ** 2 + 324953 * G2 ** 2 / 1728 - 5597 * G1 ** 2 / 1600 + 39 * G3 * G2 - G3 * G1 / 5 + 873 * G2 * G1 / 160)
        b3 += G3 ** 2 * K ** 3 * (Y * (15 * Y - 40 * G3 - 93 * G2 / 8 - 101 * G1 / 40)
                                  + 65 * G3 ** 2 / 2 + 109 * G2 ** 2 / 8 - 523 * G1 ** 2 / 120 + 21 * G3 * G2 + 77 * G3 * G1 / 15 - 3 * G2 * G1 / 40)
        b3 += G3 ** 5 * K ** 4 * (-2472.28)
    # top Yukawa (squared)
    by = Y * K * (9 * Y / 2 - 8 * G3 - 9 * G2 / 4 - 17 * G1 / 20)
    if loops >= 2:
        by += Y * K ** 2 * (Y * (-12 * Y - 12 * L + 36 * G3 + 225 * G2 / 16 + 393 * G1 / 80)
                            + 6 * L ** 2 - 108 * G3 ** 2 - 23 * G2 ** 2 / 4 + 1187 * G1 ** 2 / 600 + 9 * G3 * G2 + 19 * G3 * G1 / 15 - 9 * G2 * G1 / 20)
    if loops >= 3:
        by += Y * K ** 3 * (Y ** 2 * (58.6028 * Y + 198 * L - 157 * G3 - 1593 * G2 / 16 - 2437 * G1 / 80) + L * Y * (15 * L / 4 + 16 * G3 - 135 * G2 / 2 - 127 * G1 / 10)
                            + Y * (363.764 * G3 ** 2 + 16.990 * G2 ** 2 - 24.422 * G1 ** 2 + 48.370 * G3 * G2 + 18.074 * G3 * G1 + 34.829 * G2 * G1)
                            + L ** 2 * (-36 * L + 45 * G2 + 9 * G1) + L * (-171 * G2 ** 2 / 16 - 1089 * G1 ** 2 / 400 + 117 * G2 * G1 / 40)
                            - 619.35 * G3 ** 3 + 169.829 * G2 ** 3 + 16.099 * G1 ** 3 + 73.654 * G3 ** 2 * G2 - 15.096 * G3 ** 2 * G1 - 21.072 * G3 * G2 ** 2
                            - 22.319 * G3 * G1 ** 2 - 321 / 20 * G3 * G2 * G1 - 4.743 * G2 ** 2 * G1 - 4.442 * G2 * G1 ** 2)
    # Higgs quartic
    bl = K * (L * (12 * L + 6 * Y - 9 * G2 / 2 - 9 * G1 / 10) - 3 * Y ** 2 + 9 * G2 ** 2 / 16 + 27 * G1 ** 2 / 400 + 9 * G2 * G1 / 40)
    if loops >= 2:
        bl += K ** 2 * (L ** 2 * (-156 * L - 72 * Y + 54 * G2 + 54 * G1 / 5) + L * Y * (-3 * Y / 2 + 40 * G3 + 45 * G2 / 4 + 17 * G1 / 4)
                        + L * (-73 * G2 ** 2 / 16 + 1887 * G1 ** 2 / 400 + 117 * G2 * G1 / 40) + Y ** 2 * (15 * Y - 16 * G3 - 4 * G1 / 5)
                        + Y * (-9 * G2 ** 2 / 8 - 171 * G1 ** 2 / 200 + 63 * G2 * G1 / 20)
                        + 305 * G2 ** 3 / 32 - 3411 * G1 ** 3 / 4000 - 289 * G2 ** 2 * G1 / 160 - 1677 * G2 * G1 ** 2 / 800)
    if loops >= 3:
        bl += K ** 3 * (L ** 3 * (6011.35 * L + 873 * Y - 387.452 * G2 - 77.490 * G1) + L ** 2 * Y * (1768.26 * Y + 160.77 * G3 - 359.539 * G2 - 63.869 * G1)
                        + L ** 2 * (-790.28 * G2 ** 2 - 185.532 * G1 ** 2 - 316.64 * G2 * G1) + L * Y ** 2 * (-223.382 * Y - 662.866 * G3 - 5.470 * G2 - 21.015 * G1)
                        + L * Y * (356.968 * G3 ** 2 - 319.664 * G2 ** 2 - 74.8599 * G1 ** 2 + 15.1443 * G3 * G2 + 17.454 * G3 * G1 + 5.615 * G2 * G1)
                        + L * G2 ** 2 * (-57.144 * G3 + 865.483 * G2 + 79.638 * G1) + L * G1 ** 2 * (-8.381 * G3 + 61.753 * G2 + 28.168 * G1)
                        + Y ** 3 * (-243.149 * Y + 250.494 * G3 + 74.138 * G2 + 33.930 * G1)
                        + Y ** 2 * (-50.201 * G3 ** 2 + 15.884 * G2 ** 2 + 15.948 * G1 ** 2 + 13.349 * G3 * G2 + 17.570 * G3 * G1 - 70.356 * G2 * G1)
                        + Y * G3 * (16.464 * G2 ** 2 + 1.016 * G1 ** 2 + 11.386 * G2 * G1) + Y * G2 ** 2 * (62.500 * G2 + 13.041 * G1)
                        + Y * G1 ** 2 * (10.627 * G2 + 11.117 * G1) + G3 * (7.536 * G2 ** 3 + 0.663 * G1 ** 3 + 1.507 * G2 ** 2 * G1 + 1.105 * G2 * G1 ** 2)
                        - 114.091 * G2 ** 4 - 1.508 * G1 ** 4 - 37.889 * G2 ** 3 * G1 + 6.500 * G2 ** 2 * G1 ** 2 - 1.543 * G2 * G1 ** 3)
    return np.array([b1, b2, b3, by, bl])


def run(x0, mu0, mu1, loops=3, steps=4000):
    """RK4 in t = ln(mu^2) from mu0 to mu1; returns the state at mu1."""
    x = np.array(x0, dtype=float)
    t0, t1 = 2 * math.log(mu0), 2 * math.log(mu1)
    h = (t1 - t0) / steps
    for _ in range(steps):
        k1 = beta(x, loops); k2 = beta(x + h / 2 * k1, loops); k3 = beta(x + h / 2 * k2, loops); k4 = beta(x + h * k3, loops)
        x = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return x


def couplings(g1, g2, g3, yt, lam):
    return [g1 ** 2, g2 ** 2, g3 ** 2, yt ** 2, lam]


def beta_lambda_dlnmu(x, loops=3):
    """d lambda / d ln mu (not ln mu^2), the usual normalisation for 'beta_lambda'."""
    return 2 * beta(x, loops)[4]
