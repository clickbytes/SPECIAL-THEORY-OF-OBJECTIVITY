"""Joint fit with the unbinned Planck NPIPE CamSpec TTTEEE likelihood and its foreground nuisance parameters (Cobaya native
Python; data from the Planck/CamSpec release), plus Planck 2018 low-l TT and EE and lensing, DESI DR2 BAO and Pantheon+.
Every late-time parameter and every nuisance parameter is free in one minimisation (Cobaya `minimize`, BOBYQA).
LCDM, CPL (w, wa) and the step-down (delta, z_s passed through CAMB's w, wa slots; see discharge_planck_cobaya._patched).
Run: python analysis/discharge_joint_camspec.py <packages dir> <dir with pp.dat, pp.cov> <model: lcdm|cpl|step>"""
import sys
import numpy as np
import discharge_planck_cobaya as PC
import discharge_full_fit as FF
from cobaya.run import run

if __name__ == "__main__":
    pk, sn, model = sys.argv[1], sys.argv[2], sys.argv[3]
    np.seterr(all="ignore")
    D = FF.Data(sn)
    PC.STEP["carrier"] = model == "step"

    def late_chi2(H0, ombh2, omch2, **de):
        h = H0 / 100
        om = (ombh2 + omch2) / h ** 2
        d = (de["w"], de["wa"]) if model != "lcdm" else ()
        E = FF.make_E({"lcdm": "lcdm", "cpl": "cpl", "step": "step"}[model], om, h, d)
        if model == "step" and not (0 <= d[0] <= 3 and 0.1 <= d[1] <= 1.5):
            return -1e9
        return -0.5 * (FF.bao_chi2(E, om, h, ombh2) + D.chi2(E))

    if model == "lcdm":
        late = lambda H0, ombh2, omch2: late_chi2(H0, ombh2, omch2)
    else:
        late = lambda H0, ombh2, omch2, w, wa: late_chi2(H0, ombh2, omch2, w=w, wa=wa)

    params = {"logA": {"prior": {"min": 2.5, "max": 3.6}, "ref": 3.05, "drop": True},
              "As": {"value": "lambda logA: 1e-10*np.exp(logA)"},
              "ns": {"prior": {"min": 0.9, "max": 1.03}, "ref": 0.966},
              "tau": {"prior": {"min": 0.01, "max": 0.15}, "ref": 0.055},
              "H0": {"prior": {"min": 55, "max": 80}, "ref": 68.0},
              "ombh2": {"prior": {"min": 0.018, "max": 0.027}, "ref": 0.0224},
              "omch2": {"prior": {"min": 0.08, "max": 0.16}, "ref": 0.120},
              "mnu": 0.0, "nnu": 3.044, "omk": 0.0}
    if model == "cpl":
        params["w"] = {"prior": {"min": -2, "max": 0}, "ref": -0.86}
        params["wa"] = {"prior": {"min": -4, "max": 2}, "ref": -0.5}
    if model == "step":
        params["w"] = {"prior": {"min": 0, "max": 3}, "ref": 0.08}       # = delta
        params["wa"] = {"prior": {"min": 0.1, "max": 1.5}, "ref": 0.3}   # = z_s
    info = {"packages_path": pk, "force": True,
            "likelihood": {"planck_NPIPE_highl_CamSpec.TTTEEE": None, "planck_2018_lowl.TT": None, "planck_2018_lowl.EE": None,
                           "planck_2018_lensing.native": None, "late": {"external": late}},
            "theory": {"camb": {"extra_args": {"lens_potential_accuracy": 1, "dark_energy_model": "ppf"}}},
            "params": params, "sampler": {"minimize": {"method": "scipy", "max_evals": 5000, "ignore_prior": False, "best_of": 4, "covmat": "auto"}}}
    upd, sampler = run(info)
    m = sampler.products()["minimum"]
    print(model, "-2 log(posterior) minimum =", float(m["chi2"]) if "chi2" in m else None)
    print({k: round(float(m[k]), 5) for k in m.columns if k in ("H0", "ombh2", "omch2", "ns", "tau", "w", "wa", "chi2")} if hasattr(m, "columns") else m)
