"""Joint fit: DESI DR2 BAO + Pantheon+ (fast code of discharge_full_fit.py) + the Planck 2018 low-l TT/EE, plik-lite and lensing
likelihoods (Cobaya native, CAMB; discharge_planck_cobaya.py) with the late-time parameters free INSIDE the CMB likelihood.
Run: python analysis/discharge_joint_fit.py <packages dir> <dir with pp.dat, pp.cov> [maxiter]"""
import sys
import numpy as np
from scipy.optimize import minimize
import discharge_planck_cobaya as PC
import discharge_full_fit as FF
from discharge_planck_cobaya import camb, get_model

if __name__ == "__main__":
    pk, sn = sys.argv[1], sys.argv[2]
    maxiter = int(sys.argv[3]) if len(sys.argv) > 3 else 400
    np.seterr(all="ignore")
    D = FF.Data(sn)
    res = {}
    for name, (om0, h0, wb0, p0) in PC.FITS.items():
        PC.STEP["on"] = None
        # the Cobaya model is built once with every late-time parameter sampled
        params = {"logA": {"prior": {"min": 2.5, "max": 3.6}, "ref": 3.05, "drop": True},
                  "As": {"value": "lambda logA: 1e-10*np.exp(logA)"},
                  "ns": {"prior": {"min": 0.9, "max": 1.03}, "ref": 0.966},
                  "tau": {"prior": {"min": 0.01, "max": 0.15}, "ref": 0.055},
                  "A_planck": {"prior": {"dist": "norm", "loc": 1.0, "scale": 0.0025}, "ref": 1.0},
                  "H0": {"prior": {"min": 55, "max": 80}, "ref": 100 * h0},
                  "ombh2": {"prior": {"min": 0.018, "max": 0.027}, "ref": wb0},
                  "omch2": {"prior": {"min": 0.08, "max": 0.16}, "ref": om0 * h0 * h0 - wb0},
                  "mnu": 0.0, "nnu": 3.044, "omk": 0.0}
        if name == "cpl":
            params["w"] = {"prior": {"min": -2, "max": 0}, "ref": p0[0]}
            params["wa"] = {"prior": {"min": -4, "max": 2}, "ref": p0[1]}
        info = {"packages_path": pk, "likelihood": {"planck_2018_lowl.TT": None, "planck_2018_lowl.EE": None,
                "planck_2018_highl_plik.TTTEEE_lite_native": None, "planck_2018_lensing.native": None},
                "theory": {"camb": {"extra_args": {"lens_potential_accuracy": 1, "dark_energy_model": "ppf"}}}, "params": params}
        m = get_model(info)

        def total(x):
            lnA, ns, tau, ap, H0, wb, wc = x[:7]
            de = x[7:]
            h = H0 / 100
            om = (wb + wc) / h ** 2
            if not (0.01 < tau < 0.15 and 0.9 < ns < 1.03 and 55 < H0 < 80 and 0.05 < om < 0.7):
                return 1e9
            if name == "step":
                if not (0 <= de[0] <= 3 and 0.1 <= de[1] <= 1.5):
                    return 1e9
                PC.STEP["on"] = (de[0], de[1])
            pt = {"logA": lnA, "ns": ns, "tau": tau, "A_planck": ap, "H0": H0, "ombh2": wb, "omch2": wc}
            if name == "cpl":
                pt["w"], pt["wa"] = de
            lp = m.logposterior(pt)
            if not np.isfinite(lp.loglike):
                return 1e9
            c_cmb = -2 * lp.loglike + ((ap - 1) / 0.0025) ** 2
            model = "lcdm" if name == "lcdm" else name
            E = FF.make_E(model, om, h, tuple(de))
            c_bao = FF.bao_chi2(E, om, h, wb)
            c_sn = D.chi2(E)
            return c_cmb + c_bao + c_sn
        x0 = [3.05, 0.966, 0.055, 1.0, 100 * h0, wb0, om0 * h0 * h0 - wb0] + list(p0)
        r = minimize(total, x0, method="Nelder-Mead", options={"xatol": 1e-4, "fatol": 0.02, "maxiter": maxiter, "adaptive": True})
        res[name] = r.fun
        print(f"{name:5s} total chi2 = {r.fun:9.2f}  x = {np.round(r.x, 4)}", flush=True)
    for k in ("cpl", "step"):
        print(f"delta chi2 ({k} vs lcdm) = {res['lcdm'] - res[k]:.2f}")
