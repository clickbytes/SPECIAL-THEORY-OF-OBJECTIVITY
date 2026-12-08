"""Stage 3 of docs/discharge-plan.md: BAO-only fit of DESI DR2 distances to LCDM, CPL (w0wa), and a discharge
model (a smooth step down of the dark-energy density). Flat space, h*r_d free (so no CMB, no SNe).

DATA: DESI DR2 Results II, arXiv:2503.14738 v3, Table IV, as given by a model summary of the page; the rows were
NOT read verbatim. Internal check run below: D_V = (z D_M^2 D_H)^(1/3) reproduces the D_V column to <0.5 %.
Run: python analysis/discharge_bao_fit.py
"""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize

C = 299792.458
# tracer, z, DV, sDV, DM, sDM, DH, sDH, r_MH   (all in units of r_d)
ROWS = [("BGS", 0.295, 7.942, 0.075, None, None, None, None, None),
        ("LRG1", 0.510, 12.720, 0.099, 13.588, 0.167, 21.863, 0.425, -0.459),
        ("LRG2", 0.706, 16.050, 0.110, 17.351, 0.177, 19.455, 0.330, -0.404),
        ("LRG3+ELG1", 0.934, 19.721, 0.091, 21.576, 0.152, 17.641, 0.193, -0.416),
        ("ELG2", 1.321, 24.252, 0.174, 27.601, 0.318, 14.176, 0.221, -0.434),
        ("QSO", 1.484, 26.055, 0.398, 30.512, 0.760, 12.817, 0.516, -0.500),
        ("Lya", 2.330, 31.267, 0.256, 38.988, 0.531, 8.632, 0.101, -0.431)]


def consistency():
    out = []
    for n, z, dv, _, dm, _, dh, _, _ in ROWS:
        if dm:
            out.append(abs((z * dm ** 2 * dh) ** (1 / 3) / dv - 1))
    return max(out)


def make_E(model, p):
    om = p[0]
    if model == "lcdm":
        return lambda z: np.sqrt(om * (1 + z) ** 3 + 1 - om)
    if model == "cpl":
        w0, wa = p[2], p[3]
        return lambda z: np.sqrt(om * (1 + z) ** 3 + (1 - om) * (1 + z) ** (3 * (1 + w0 + wa)) * np.exp(-3 * wa * z / (1 + z)))
    if model == "step":                      # rho_DE(z) = rho_L * (1 + delta * S((z - zs)/width)), a step DOWN with time
        delta, zs = p[2], p[3]
        width = 0.05
        S = lambda z: 1 / (1 + np.exp(-(z - zs) / width))
        # normalise so that E(0) = 1: Omega_DE0 = 1 - om, rho_DE(z)/rho_DE(0) = (1+d S(z)) / (1 + d S(0))
        return lambda z: np.sqrt(om * (1 + z) ** 3 + (1 - om) * (1 + delta * S(z)) / (1 + delta * S(0.0)))


def chi2(model, p):
    om, hrd = p[0], p[1]                     # hrd = h * r_d in Mpc (so c/H0 / r_d = 2997.92458 / hrd)
    if not (0.05 < om < 0.8 and 80 < hrd < 130):
        return 1e9
    if model == "step" and not (0.0 <= p[2] <= 3.0 and 0.1 <= p[3] <= 1.5):    # physical window: a transient up to 4x today's DE, a late step
        return 1e9
    try:
        E = make_E(model, p)
        if model == "cpl" and not np.all(np.isfinite([E(z) for z in (0, 1, 3)])):
            return 1e9
        tot = 0.0
        for n, z, dv, sdv, dm, sdm, dh, sdh, r in ROWS:
            I = quad(lambda x: 1 / E(x), 0, z)[0]
            DM, DH = 2997.92458 / hrd * I, 2997.92458 / hrd / E(z)
            if dm is None:
                DV = (z * DM ** 2 * DH) ** (1 / 3)
                tot += ((DV - dv) / sdv) ** 2
            else:
                a, b = DM - dm, DH - dh
                cov = np.array([[sdm ** 2, r * sdm * sdh], [r * sdm * sdh, sdh ** 2]])
                tot += np.array([a, b]) @ np.linalg.solve(cov, np.array([a, b]))
        return tot
    except FloatingPointError:
        return 1e9


def best(model, starts):
    res = [minimize(lambda p: chi2(model, p), s, method="Nelder-Mead", options={"xatol": 1e-5, "fatol": 1e-6, "maxiter": 4000}) for s in starts]
    return min(res, key=lambda r: r.fun)


if __name__ == "__main__":
    np.seterr(all="raise")
    print("consistency of D_V column, max relative difference:", round(consistency(), 4))
    l = best("lcdm", [[0.3, 101.5]])
    c = best("cpl", [[0.35, 100, -0.5, -1.0], [0.3, 101, -0.9, -0.1], [0.4, 98, -0.3, -2.0]])
    s = min((best("step", [[0.3, 101.5, d, zs]]) for d in (0.1, 0.5, 1.5) for zs in (0.3, 0.6, 0.9, 1.2)), key=lambda r: r.fun)
    print("N data = 13 (6 pairs + BGS DV)")
    for name, r, k in (("LCDM (om, hrd)", l, 2), ("CPL (om, hrd, w0, wa)", c, 4), ("step-down (om, hrd, delta, zs)", s, 4)):
        print(f"{name:34s} chi2 = {r.fun:7.3f}  k = {k}  params = {np.round(r.x, 3)}")
    # profile over the step redshift: best chi2 for each fixed zs (delta, om, hrd free)
    print("profile over z_s (delta in [0, 3]):")
    for zs in (0.2, 0.4, 0.6, 0.8, 1.0, 1.3):
        r = min((minimize(lambda q: chi2("step", [q[0], q[1], q[2], zs]), [0.3, 101.5, d], method="Nelder-Mead") for d in (0.2, 1.0, 2.5)), key=lambda r: r.fun)
        print(f"  zs = {zs:.1f}: chi2 = {r.fun:6.3f}  delta = {r.x[2]:.3f}  om = {r.x[0]:.3f}")
    print("delta chi2 vs LCDM: CPL", round(l.fun - c.fun, 2), " step", round(l.fun - s.fun, 2))
