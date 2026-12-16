"""SIRA node K177: the flat discharge fit of discharge_full_fit.py extended with SPATIAL CURVATURE.

QUESTION. How much worse than CPL does the minimal global form of sequestering fit when Omega_K <= 0 (closed)?
Minimal global form = a thawing dark-energy density (w >= -1 at all a in (0, 1]; here the late step-down of the
repository, or CPL restricted to w >= -1) + a NEGATIVE constant Lambda_res + curvature Omega_K <= 0.

SIGN CONVENTION (used everywhere in this file and in docs/closed-fit.md):
    Omega_K > 0  is OPEN   (negative spatial curvature, k < 0), E^2 contains  + Omega_K (1+z)^2, transverse distance
                           D_M = (c/H0) sinh(sqrt(Omega_K) chi) / sqrt(Omega_K)
    Omega_K < 0  is CLOSED (positive spatial curvature, k > 0), D_M = (c/H0) sin(sqrt(|Omega_K|) chi) / sqrt(|Omega_K|)
    chi = int_0^z dz'/E(z').  rho_K / rho_crit,0 = Omega_K (1+z)^2, so Omega_K = -k c^2 / (a0 H0)^2.
The Chen-Huang-Wang definition is the same (sinn = sin, x, sinh for Omega_k < 0, = 0, > 0).

DARK ENERGY. E^2(z) = O_r (1+z)^4 + Om (1+z)^3 + Ok (1+z)^2 + O_res + O_de f(z), with E(0) = 1, so
    O_res = - EPS * (1 - Om - O_r - Ok)       (negative constant; EPS = 0 or 0.0042, the repository bound of docs H8,
                                               "0.42 percent of the observed Lambda"; the observed Lambda is taken as the
                                               total non-matter, non-curvature density today)
    O_de  = (1 - Om - O_r - Ok) - O_res        (the thawing field, f(0) = 1)
Shapes f(z): lcdm (f = 1), cpl, step (smooth step down, as in discharge_full_fit), thaw (CPL with w >= -1 for all
a in (0,1], i.e. w0 >= -1 and w0 + wa >= -1 because w is linear in a; parametrised w0 = -1 + p1^2, w0 + wa = -1 + p2^2).

CMB. Two blocks of Chen, Huang, Wang arXiv:1808.05724 Table 1 (Planck 2018 TT,TE,EE+lowE; read verbatim from the HTML,
see docs/closed-fit.md): block "A" = wCDM (the block the flat repository fit uses), block "B" = LCDM + Omega_k (the only
curved block in that table). R = sqrt(Om) D_M(z*)/(c/H0) with the CURVED D_M, l_A = pi D_M(z*)/r_s. The priors are defined
for a model class; they are used here for dynamical dark energy, which is an approximation (see the doc).

DATA (argv / dict, not stored): pp (pp.dat, pp.cov), des (hd.csv, cov.npz), union3 (mu.fits); loaders are those of
discharge_full_fit.py (imported, not copied). DESI DR2 rows from discharge_bao_fit.ROWS.

Run:  python analysis/closed_fit.py <pp dir> <des dir> <union3 dir> [block A|B|both] [outfile.json]
"""
import json
import os
import sys
import time

import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import discharge_full_fit as dff  # noqa: E402  (flat baseline: loaders, BAO rows, constants)
from discharge_full_fit import TCMB, NEFF, ZGRID, ZS_MIN, ROWS  # noqa: E402

EPS_BOUND = 0.0042          # |Lambda_res| < 0.42 % of the observed Lambda (docs H8)

# Chen, Huang, Wang 2018, Table 1 (R, l_A, omega_b h^2 means, sigmas, correlations)
CMB_BLOCKS = {
    "A": dict(name="wCDM", mean=[1.7493, 301.462, 0.02239], sig=[0.00465, 0.0895, 0.00015],
              corr=[[1, 0.47, -0.66], [0.47, 1, -0.34], [-0.66, -0.34, 1]]),
    "B": dict(name="LCDM+Omega_k", mean=[1.7429, 301.409, 0.02260], sig=[0.0051, 0.091, 0.00017],
              corr=[[1, 0.54, -0.75], [0.54, 1, -0.42], [-0.75, -0.42, 1]]),
}
for _b in CMB_BLOCKS.values():
    _b["mean"] = np.array(_b["mean"])
    _b["icov"] = np.linalg.inv(np.array(_b["corr"]) * np.outer(_b["sig"], _b["sig"]))


# ---------------------------------------------------------------- geometry
def sinn(x, ok, swap=False):
    """Transverse comoving distance in units of c/H0 from chi = x = int dz/E.  ok > 0 open (sinh), ok < 0 closed (sin).
    swap=True is the deliberately WRONG convention used by the failure test (sin for open, sinh for closed)."""
    x = np.asarray(x, dtype=float)
    if ok == 0:
        return x
    s = np.sqrt(abs(ok))
    closed = (ok < 0) != swap
    return (np.sin(s * x) if closed else np.sinh(s * x)) / s


def make_E(shape, om, h, ok, p, eps=0.0):
    wm = om * h * h
    zeq = 2.5e4 * wm * (TCMB / 2.7) ** -4
    orad = om / (1 + zeq)
    tot = 1 - om - orad - ok                         # all of the non-matter, non-curvature density today
    ores = -eps * tot
    ode = tot - ores
    if shape == "lcdm":
        f = lambda z: 1.0 + 0 * z
    elif shape in ("cpl", "thaw"):
        w0, wa = p
        f = lambda z: (1 + z) ** (3 * (1 + w0 + wa)) * np.exp(-3 * wa * z / (1 + z))
    elif shape == "step":
        d, zs = p
        S = lambda z: 1 / (1 + np.exp(-np.clip((z - zs) / 0.05, -60, 60)))
        f = lambda z: (1 + d * S(z)) / (1 + d * S(0.0))
    else:
        raise ValueError(shape)
    return lambda z: np.sqrt(orad * (1 + z) ** 4 + om * (1 + z) ** 3 + ok * (1 + z) ** 2 + ores + ode * f(z))


def cmb_pred(E, om, h, wb, ok, swap=False):
    wm = om * h * h
    g1 = 0.0783 * wb ** -0.238 / (1 + 39.5 * wb ** 0.763)
    g2 = 0.560 / (1 + 21.1 * wb ** 1.81)
    zs = 1048 * (1 + 0.00124 * wb ** -0.738) * (1 + g1 * wm ** g2)
    chi = quad(lambda lz: np.exp(lz) / E(np.exp(lz) - 1), 0, np.log(1 + zs), limit=200)[0]
    dm = sinn(chi, ok, swap)
    R = np.sqrt(om) * dm
    fac = 31500 * wb * (TCMB / 2.7) ** -4
    rs = quad(lambda lz: np.exp(lz) / (E(np.exp(lz) - 1) * np.sqrt(3 * (1 + fac / np.exp(lz)))), np.log(1 + zs), np.log(1e8), limit=300)[0]
    return R, np.pi * dm / rs


def sn_chi2(data, E, ok, swap=False):
    """Same as discharge_full_fit.Data.chi2 (trapezoid on ZGRID, M marginalised) with the curved D_M."""
    I = np.concatenate([[0], np.cumsum(0.5 * (1 / E(ZGRID[1:]) + 1 / E(ZGRID[:-1])) * np.diff(ZGRID))])
    dl = (1 + data.zh) * sinn(np.interp(data.z, ZGRID, I), ok, swap)
    mu = 5 * np.log10(np.maximum(dl, 1e-12))
    dv = data.m - mu
    b = (data.Ci @ dv).sum()
    return dv @ data.Ci @ dv - b * b / data.A


def bao_chi2(E, om, h, wb, ok, swap=False):
    wm = om * h * h
    rd = 147.05 * (wm / 0.1432) ** -0.23 * (NEFF / 3.04) ** -0.1 * (wb / 0.02236) ** -0.13
    ch = 2997.92458 / h / rd
    tot = 0.0
    for n, z, dv, sdv, dm, sdm, dh, sdh, r in ROWS:
        chi = quad(lambda x: 1 / E(x), 0, z)[0]
        DM, DH = ch * sinn(chi, ok, swap), ch / E(z)
        if dm is None:
            tot += (((z * DM ** 2 * DH) ** (1 / 3) - dv) / sdv) ** 2
        else:
            a = np.array([DM - dm, DH - dh]); cov = np.array([[sdm ** 2, r * sdm * sdh], [r * sdm * sdh, sdh ** 2]])
            tot += a @ np.linalg.solve(cov, a)
    return tot


# ---------------------------------------------------------------- parameter vector
# x = [om, h, wb] + ([ok-parameter] if curv != flat) + shape parameters
#   curv "flat"  : ok = 0
#   curv "free"  : ok = x[3]                  (|ok| < 0.3)
#   curv "closed": ok = -x[3]^2               (ok <= 0 by construction; x[3] = 0 is the boundary)
SHAPE_N = {"lcdm": 0, "cpl": 2, "step": 2, "thaw": 2}


def unpack(shape, curv, x):
    om, h, wb = x[0], x[1], x[2]
    k = 3
    ok = 0.0
    if curv == "free":
        ok = x[3]; k = 4
    elif curv == "closed":
        ok = -x[3] ** 2; k = 4
    p = np.array(x[k:])
    if shape == "thaw":                      # w0 = -1 + a^2, w(a->0) = -1 + b^2, wa = w(a->0) - w0
        a, b = p
        p = np.array([-1 + a * a, b * b - a * a])
    return om, h, wb, ok, p


def total(shape, curv, x, data, block="B", eps=0.0, swap=False, parts=False):
    om, h, wb, ok, p = unpack(shape, curv, x)
    if not (0.05 < om < 0.7 and 0.4 < h < 0.9 and 0.018 < wb < 0.027 and abs(ok) < 0.3):
        return 1e9
    if curv == "closed" and abs(x[3]) > 0.55:
        return 1e9
    if shape == "step" and not (0 <= p[0] <= 3 and ZS_MIN <= p[1] <= 1.5):
        return 1e9
    if shape == "cpl" and not (-3 < p[0] < 1 and -5 < p[1] < 2):
        return 1e9
    if shape == "thaw" and not (abs(x[-2]) < 1.2 and abs(x[-1]) < 2.5):
        return 1e9
    try:
        E = make_E(shape, om, h, ok, p, eps)
        zz = np.linspace(0, 1100, 4000)
        e2 = E(zz)
        if not np.all(np.isfinite(e2)):
            return 1e9
        R, lA = cmb_pred(E, om, h, wb, ok, swap)
        blk = CMB_BLOCKS[block]
        d = np.array([R, lA, wb]) - blk["mean"]
        c_cmb = d @ blk["icov"] @ d
        c_bao = bao_chi2(E, om, h, wb, ok, swap)
        c_sn = sn_chi2(data, E, ok, swap)
    except (FloatingPointError, ValueError, ZeroDivisionError):
        return 1e9
    out = (c_bao, c_cmb, c_sn)
    if not np.all(np.isfinite(out)):
        return 1e9
    return out if parts else float(sum(out))


def fit(shape, curv, data, starts, block="B", eps=0.0, restarts=1):
    """Nelder-Mead (adaptive) as in the repository, from several starts, each restarted `restarts` times at its optimum."""
    best = None
    for s in starts:
        x = np.array(s, dtype=float)
        for _ in range(1 + restarts):
            r = minimize(lambda y: total(shape, curv, y, data, block, eps), x, method="Nelder-Mead",
                         options={"xatol": 1e-4, "fatol": 1e-3, "maxiter": 2500, "adaptive": True})
            x = r.x
            if best is None or r.fun < best.fun:
                best = r
    return best


def readable(shape, curv, x):
    om, h, wb, ok, p = unpack(shape, curv, x)
    d = dict(om=om, h=h, wb=wb, ok=ok)
    if shape in ("cpl", "thaw"):
        d.update(w0=p[0], wa=p[1])
    if shape == "step":
        d.update(delta=p[0], zs=p[1])
    return {k: round(float(v), 5) for k, v in d.items()}


# ---------------------------------------------------------------- the run
BASE = [0.31, 0.68, 0.0224]


def shape_starts(shape):
    return {"lcdm": [[]],
            "cpl": [[-0.8, -0.8], [-0.9, -0.2]],
            "step": [[d, z] for d in (0.1, 0.5) for z in (0.3, 0.8)],
            "thaw": [[0.3, 0.3], [0.1, 0.8], [0.0, 0.0]]}[shape]


def build_starts(shape, curv, seeds):
    """Starts: generic ones, plus the optima of nested fits (seeds) so that nesting is respected."""
    cs = {"flat": [[]], "free": [[-0.005], [0.005]], "closed": [[0.0], [0.05], [0.1]]}[curv]
    out = [BASE + c + s for c in cs for s in shape_starts(shape)]
    out += seeds
    return out


def run_sample(name, data, block):
    """All rows for one SN sample and one CMB block. Returns a list of dicts."""
    rows = []
    fits = {}

    def do(label, shape, curv, eps, seeds=()):
        t = time.time()
        r = fit(shape, curv, data, build_starts(shape, curv, [list(s) for s in seeds]), block, eps)
        fits[(shape, curv, eps)] = r
        parts = total(shape, curv, r.x, data, block, eps, parts=True)
        d = dict(sample=name, block=block, label=label, shape=shape, curv=curv, eps=eps, chi2=float(r.fun),
                 bao=float(parts[0]), cmb=float(parts[1]), sn=float(parts[2]), par=readable(shape, curv, r.x),
                 x=[float(v) for v in r.x], secs=round(time.time() - t, 1))
        rows.append(d)
        print(name, block, label, "eps=%g" % eps, "chi2=%.2f" % r.fun, d["par"], "%.0fs" % d["secs"], flush=True)
        return r

    def lift(r, curv_from, curv_to, extra=()):
        """nested seed: the optimum of a flat fit, with ok = 0 appended at the right place."""
        x = list(r.x)
        if curv_from == "flat" and curv_to in ("free", "closed"):
            x = x[:3] + [0.0] + x[3:]
        return [x]

    do("LCDM flat", "lcdm", "flat", 0.0)
    do("LCDM + OmK free", "lcdm", "free", 0.0, lift(fits[("lcdm", "flat", 0.0)], "flat", "free"))
    for shape in ("cpl", "step", "thaw"):
        do("%s flat" % shape, shape, "flat", 0.0)
    for shape in ("cpl",):
        do("CPL + OmK free", "cpl", "free", 0.0, lift(fits[("cpl", "flat", 0.0)], "flat", "free"))
    for eps in (0.0, EPS_BOUND):
        for shape in ("cpl", "step", "thaw"):
            seeds = lift(fits[(shape, "flat", 0.0)], "flat", "closed")
            if eps:
                seeds = seeds + [list(fits[(shape, "closed", 0.0)].x)]
            nm = {"cpl": "CPL", "step": "step-down", "thaw": "thawing (CPL, w>=-1)"}[shape]
            do("%s + OmK<=0" % nm, shape, "closed", eps, seeds)
        if eps:
            for shape in ("cpl", "step", "thaw"):    # the same with Lambda_res but flat, to separate the effects
                nm = {"cpl": "CPL", "step": "step-down", "thaw": "thawing (CPL, w>=-1)"}[shape]
                seed = [list(fits[(shape, "flat", 0.0)].x)]
                do("%s flat" % nm, shape, "flat", eps, seed)
    return rows


def load(which, d):
    return {"pp": dff.Data, "des": dff.DataDES, "union3": dff.DataUnion3}[which](d)


def _job(args):
    which, d, block = args
    np.seterr(all="ignore")
    return run_sample(which, load(which, d), block)


def regression(dirs):
    """Step 1: flat LCDM / CPL / step with the repository's own code path vs this module's, same optimiser starts."""
    np.seterr(all="ignore")
    out = {}
    for which, d in dirs.items():
        D = load(which, d)
        res = {"lcdm": dff.fit("lcdm", [[0.31, 0.68, 0.0224]], D),
               "cpl": dff.fit("cpl", [[0.32, 0.67, 0.0224, -0.8, -0.8], [0.30, 0.68, 0.0224, -0.9, -0.2]], D),
               "step": dff.fit("step", [[0.31, 0.68, 0.0224, dd, z] for dd in (0.1, 0.5) for z in (0.3, 0.8)], D)}
        out[which] = {k: round(float(r.fun), 2) for k, r in res.items()}
        out[which]["dchi2_cpl"] = round(out[which]["lcdm"] - out[which]["cpl"], 2)
        out[which]["dchi2_step"] = round(out[which]["lcdm"] - out[which]["step"], 2)
    return out


def summary(rows):
    """Markdown tables from the rows written by the run: chi2, delta chi2 against flat CPL and flat LCDM (same sample,
    same CMB block, Lambda_res = 0), best-fit Omega_K (10^3), sign, and whether it sits at the Omega_K = 0 boundary."""
    out = []
    for block in ("B", "A"):
        out.append("CMB block %s (%s)" % (block, CMB_BLOCKS[block]["name"]))
        out.append("| sample | model | Lres | chi2 | d vs CPL flat | d vs LCDM flat | 10^3 Omega_K | sign | at boundary |")
        out.append("|---|---|---|---|---|---|---|---|---|")
        for smp in ("pp", "des", "union3"):
            R = [r for r in rows if r["sample"] == smp and r["block"] == block]
            ref = {k: next(r["chi2"] for r in R if r["shape"] == k and r["curv"] == "flat" and r["eps"] == 0) for k in ("lcdm", "cpl")}
            for r in R:
                ok = r["par"]["ok"]
                sign = "flat" if r["curv"] == "flat" else ("open" if ok > 5e-6 else "closed" if ok < -5e-6 else "0")
                edge = "-" if r["curv"] == "flat" else ("yes" if abs(ok) < 5e-5 else "no")
                out.append("| %s | %s | %s | %.2f | %+.2f | %+.2f | %.2f | %s | %s |" % (
                    smp, r["label"], "0" if not r["eps"] else "-0.42%", r["chi2"], r["chi2"] - ref["cpl"], r["chi2"] - ref["lcdm"],
                    1e3 * ok, sign, edge))
    return "\n".join(out)


if __name__ == "__main__":
    import multiprocessing as mp
    dirs = {"pp": sys.argv[1], "des": sys.argv[2], "union3": sys.argv[3]}
    blocks = {"both": ["B", "A"]}.get(sys.argv[4] if len(sys.argv) > 4 else "both", [sys.argv[4]] if len(sys.argv) > 4 else ["B", "A"])
    outfile = sys.argv[5] if len(sys.argv) > 5 else "closed_fit_results.json"
    jobs = [(w, dirs[w], b) for b in blocks for w in ("pp", "des", "union3")]
    with mp.Pool(min(len(jobs), 12)) as pool:
        res = pool.map(_job, jobs, chunksize=1)
    allrows = [r for part in res for r in part]
    json.dump(allrows, open(outfile, "w"), indent=1)
    print("written", outfile, len(allrows), "rows")
    print(summary(allrows))
