"""Stage 3, full version: DESI DR2 BAO + Planck 2018 distance priors (R, l_A, omega_b) + Pantheon+ (no Cepheid
calibration, z > 0.01, M marginalised), flat space, for LCDM, CPL and a smooth step-down of the dark-energy density.

DATA (not stored here; the covariance is 32 MB). Give the directory as argv[1], holding:
  pp.dat  = https://github.com/PantheonPlusSH0ES/DataRelease  .../4_DISTANCES_AND_COVAR/Pantheon+SH0ES.dat
  pp.cov  = same folder, Pantheon+SH0ES_STAT+SYS.cov
BAO: DESI DR2, arXiv:2503.14738 Table IV (from a model summary of the page; checked, see discharge_bao_fit.py).
CMB: Chen, Huang, Wang, arXiv:1808.05724 Table 1, Planck 2018 TT,TE,EE+lowE, wCDM block (R, l_A, omega_b h^2 and their
     correlations; read verbatim from the HTML). z* by Hu-Sugiyama with g1 = 0.0783 (the text of the paper prints
     0.0738, its code 0.0783: the code is used); r_s with baryon loading, as defined there.
r_d (BAO) from the fit r_d = 147.05 (omega_m/0.1432)^-0.23 (N_eff/3.04)^-0.1 (omega_b/0.02236)^-0.13 Mpc [memory:
     the DESI form of Brieden et al.; not re-read here].
"""
import sys
import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize

sys.path.insert(0, __file__.rsplit("analysis", 1)[0] + "analysis")
from discharge_bao_fit import ROWS  # noqa: E402

TCMB, NEFF = 2.7255, 3.044
ZGRID = np.linspace(0, 2.5, 5001)
ZS_MIN = 0.1                                             # lower bound of the step redshift


def make_E(model, om, h, p):
    wm = om * h * h
    zeq = 2.5e4 * wm * (TCMB / 2.7) ** -4
    orad = om / (1 + zeq)
    ode = 1 - om - orad                                   # flat
    if model == "lcdm":
        f = lambda z: 1.0 + 0 * z
    elif model == "cpl":
        w0, wa = p
        f = lambda z: (1 + z) ** (3 * (1 + w0 + wa)) * np.exp(-3 * wa * z / (1 + z))
    elif model == "step":
        d, zs = p
        S = lambda z: 1 / (1 + np.exp(-np.clip((z - zs) / 0.05, -60, 60)))
        f = lambda z: (1 + d * S(z)) / (1 + d * S(0.0))
    return lambda z: np.sqrt(orad * (1 + z) ** 4 + om * (1 + z) ** 3 + ode * f(z))


def cmb_pred(E, om, h, wb):
    wm = om * h * h
    g1 = 0.0783 * wb ** -0.238 / (1 + 39.5 * wb ** 0.763)
    g2 = 0.560 / (1 + 21.1 * wb ** 1.81)
    zs = 1048 * (1 + 0.00124 * wb ** -0.738) * (1 + g1 * wm ** g2)
    dm = quad(lambda lz: np.exp(lz) / E(np.exp(lz) - 1), 0, np.log(1 + zs), limit=200)[0]   # int dz/E
    R = np.sqrt(om) * dm
    fac = 31500 * wb * (TCMB / 2.7) ** -4
    # r_s H0/c = int_{z*}^inf dz / (E sqrt(3 (1 + fac/(1+z))))
    rs = quad(lambda lz: np.exp(lz) / (E(np.exp(lz) - 1) * np.sqrt(3 * (1 + fac / np.exp(lz)))), np.log(1 + zs), np.log(1e8), limit=300)[0]
    lA = np.pi * dm / rs
    return R, lA


CMB_MEAN = np.array([1.7493, 301.462, 0.02239])
CMB_SIG = np.array([0.00465, 0.0895, 0.00015])
CMB_CORR = np.array([[1, 0.47, -0.66], [0.47, 1, -0.34], [-0.66, -0.34, 1]])
CMB_ICOV = np.linalg.inv(CMB_CORR * np.outer(CMB_SIG, CMB_SIG))


class Data:
    def __init__(self, d):
        lines = open(d + "/pp.dat").read().split("\n")
        hdr = lines[0].split()
        ix = {k: i for i, k in enumerate(hdr)}
        rows = [l.split() for l in lines[1:] if l.strip()]
        zhd = np.array([float(r[ix["zHD"]]) for r in rows]); zhel = np.array([float(r[ix["zHEL"]]) for r in rows])
        mb = np.array([float(r[ix["m_b_corr"]]) for r in rows])
        raw = np.loadtxt(d + "/pp.cov", skiprows=1)
        n = len(rows)
        C = raw.reshape(n, n)
        keep = zhd > 0.01
        self.z, self.zh, self.m = zhd[keep], zhel[keep], mb[keep]
        Ck = C[np.ix_(keep, keep)]
        self.Ci = np.linalg.inv(Ck)
        self.A = self.Ci.sum()

    def chi2(self, E):
        I = np.concatenate([[0], np.cumsum(0.5 * (1 / E(ZGRID[1:]) + 1 / E(ZGRID[:-1])) * np.diff(ZGRID))])
        dl = (1 + self.zh) * (1 + 0) * np.interp(self.z, ZGRID, I) * (1 + 0)
        mu = 5 * np.log10(np.maximum(dl, 1e-12))                 # up to M (absorbs c/H0 and the zero point)
        dv = self.m - mu
        b = (self.Ci @ dv).sum()
        return dv @ self.Ci @ dv - b * b / self.A


class DataDES(Data):
    """DES-SN5YR Dovekie reanalysis (github.com/des-science/DES-SN5YR, 4_DISTANCES_COVMAT): hd.csv = DES-Dovekie_HD.csv,
    cov.npz = STAT+SYS.npz (the packed upper triangle of the INVERSE covariance, unpacked as in the official code)."""

    def __init__(self, d):
        rows = [l.split() for l in open(d + "/hd.csv") if l.startswith("SN:")]
        self.z = np.array([float(r[3]) for r in rows]); self.zh = np.array([float(r[4]) for r in rows])
        self.m = np.array([float(r[5]) for r in rows])
        f = np.load(d + "/cov.npz", allow_pickle=True)
        n = len(rows)
        ci = np.zeros((n, n))
        ci[np.triu_indices(n)] = f[f.files[1]]
        low = np.tril_indices(n, -1)
        ci[low] = ci.T[low]
        self.Ci = ci
        self.A = ci.sum()


class DataUnion3(Data):
    """Union3 + UNITY1.5, compressed to 22 distance-modulus nodes (github.com/rubind/union3_release,
    mu_mat_union3_cosmo=2_mu.fits saved as mu.fits): first row = redshifts, first column = mu, the rest = INVERSE covariance."""

    def __init__(self, d):
        import astropy.io.fits as fits
        a = fits.open(d + "/mu.fits")[0].data
        self.z = a[0, 1:].copy(); self.zh = self.z.copy(); self.m = a[1:, 0].copy()
        self.Ci = a[1:, 1:].copy()
        self.A = self.Ci.sum()


def bao_chi2(E, om, h, wb):
    wm = om * h * h
    rd = 147.05 * (wm / 0.1432) ** -0.23 * (NEFF / 3.04) ** -0.1 * (wb / 0.02236) ** -0.13
    ch = 2997.92458 / (100 * h * 1.0) / rd * 100 * h / (100 * h)   # c/(H0 rd) with H0 = 100 h: 2997.92458/h Mpc / rd
    ch = 2997.92458 / h / rd
    tot = 0.0
    for n, z, dv, sdv, dm, sdm, dh, sdh, r in ROWS:
        I = quad(lambda x: 1 / E(x), 0, z)[0]
        DM, DH = ch * I, ch / E(z)
        if dm is None:
            tot += (((z * DM ** 2 * DH) ** (1 / 3) - dv) / sdv) ** 2
        else:
            a = np.array([DM - dm, DH - dh]); cov = np.array([[sdm ** 2, r * sdm * sdh], [r * sdm * sdh, sdh ** 2]])
            tot += a @ np.linalg.solve(cov, a)
    return tot


def total(model, x, data, parts=False):
    om, h, wb = x[0], x[1], x[2]
    p = x[3:]
    if not (0.05 < om < 0.7 and 0.4 < h < 0.9 and 0.018 < wb < 0.027):
        return 1e9
    if model == "step" and not (0 <= p[0] <= 3 and ZS_MIN <= p[1] <= 1.5):
        return 1e9
    if model == "cpl" and not (-3 < p[0] < 1 and -5 < p[1] < 2):
        return 1e9
    try:
        E = make_E(model, om, h, p)
        R, lA = cmb_pred(E, om, h, wb)
        d = np.array([R, lA, wb]) - CMB_MEAN
        c_cmb = d @ CMB_ICOV @ d
        c_bao = bao_chi2(E, om, h, wb)
        c_sn = data.chi2(E)
    except (FloatingPointError, ValueError, ZeroDivisionError):
        return 1e9
    return (c_bao, c_cmb, c_sn) if parts else c_bao + c_cmb + c_sn


def fit(model, starts, data):
    best = None
    for s in starts:
        r = minimize(lambda x: total(model, x, data), s, method="Nelder-Mead", options={"xatol": 1e-4, "fatol": 1e-3, "maxiter": 2500, "adaptive": True})
        if best is None or r.fun < best.fun:
            best = r
    return best


if __name__ == "__main__":
    np.seterr(all="ignore")
    D = {"des": DataDES, "union3": DataUnion3}.get(sys.argv[2] if len(sys.argv) > 2 else "", Data)(sys.argv[1])
    print("SNe kept:", len(D.z))
    res = {}
    res["lcdm"] = fit("lcdm", [[0.31, 0.68, 0.0224]], D)
    res["cpl"] = fit("cpl", [[0.32, 0.67, 0.0224, -0.8, -0.8], [0.30, 0.68, 0.0224, -0.9, -0.2]], D)
    res["step"] = fit("step", [[0.31, 0.68, 0.0224, d, z] for d in (0.1, 0.5) for z in (0.3, 0.8)], D)
    for k, r in res.items():
        print(k, "total chi2 = %.2f" % r.fun, "(BAO, CMB, SN) =", np.round(total(k, r.x, D, parts=True), 2), "params", np.round(r.x, 4))
    base = res["lcdm"].fun
    print("delta chi2 vs LCDM:", {k: round(base - r.fun, 2) for k, r in res.items()})
