"""MCMC version of discharge_joint_camspec.py (same likelihoods and parameters; Cobaya mcmc, chains in <out>).
Run: python discharge_joint_mcmc.py <packages> <sn dir> <model> <lcdm_min.json|none> <out prefix>

Joint fit with the unbinned Planck NPIPE CamSpec TTTEEE likelihood and its foreground nuisance parameters (Cobaya native
Python; data from the Planck/CamSpec release), plus Planck 2018 low-l TT and EE and lensing, DESI DR2 BAO and Pantheon+.
Every late-time parameter and every nuisance parameter is free in one minimisation (Cobaya `minimize`, BOBYQA).
LCDM, CPL (w, wa) and the step-down (delta, z_s passed through CAMB's w, wa slots; see discharge_planck_cobaya._patched).
Run: python analysis/discharge_joint_camspec.py <packages dir> <dir with pp.dat, pp.cov> <model: lcdm|cpl|step>"""
import sys
import numpy as np
import discharge_planck_cobaya as PC
import discharge_full_fit as FF
from cobaya.run import run

# priors of the CamSpec NPIPE nuisance parameters (cobaya/likelihoods/planck_NPIPE_highl_CamSpec/params_*_CamSpec.yaml)
NUIS = {"amp_143": {"prior": {"min": 0, "max": 50}}, "amp_217": {"prior": {"min": 0, "max": 50}}, "amp_143x217": {"prior": {"min": 0, "max": 50}},
        "n_143": {"prior": {"min": 0, "max": 5}}, "n_217": {"prior": {"min": 0, "max": 5}}, "n_143x217": {"prior": {"min": 0, "max": 5}},
        "calTE": {"prior": {"dist": "norm", "loc": 1, "scale": 0.01}}, "calEE": {"prior": {"dist": "norm", "loc": 1, "scale": 0.01}},
        "A_planck": {"prior": {"dist": "norm", "loc": 1, "scale": 0.0025}}}

if __name__ == "__main__":
    pk, sn, model = sys.argv[1], sys.argv[2], sys.argv[3]
    import json, os
    start = json.load(open(sys.argv[4])) if len(sys.argv) > 4 and os.path.exists(sys.argv[4]) else {}   # LCDM minimum, for the nested models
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
    for k, v in start.items():                      # nested models start exactly at the LCDM minimum
        if k in params and isinstance(params[k], dict):
            params[k]["ref"] = v
        elif k in NUIS and k not in params:
            params[k] = dict(NUIS[k], ref={"dist": "norm", "loc": v, "scale": 1e-5})   # the likelihood's nuisance parameter, its own prior, our start
    if model == "cpl" and start:
        params["w"]["ref"], params["wa"]["ref"] = start.get("w_start", -1.0), start.get("wa_start", 0.0)
    if model == "step" and start:
        params["w"]["ref"], params["wa"]["ref"] = start.get("w_start", 0.01), start.get("wa_start", 0.3)
    out = sys.argv[5]
    for k in list(params):                      # sampling needs proposal scales, not point starts
        if isinstance(params[k], dict) and "ref" in params[k] and not isinstance(params[k]["ref"], dict):
            params[k]["proposal"] = abs(params[k]["ref"]) * 0.01 + 0.002
    PROP = {"w": {"cpl": 0.05, "step": 0.03}, "wa": {"cpl": 0.2, "step": 0.1}}      # physical scales of the dark-energy parameters
    for k in ("w", "wa"):
        if k in params and model in PROP[k]:
            params[k]["proposal"] = PROP[k][model]
    info = {"packages_path": pk, "force": True, "output": out,
            "likelihood": {"planck_NPIPE_highl_CamSpec.TTTEEE": None, "planck_2018_lowl.TT": None, "planck_2018_lowl.EE": None,
                           "planck_2018_lensing.native": None, "late": {"external": late}},
            "theory": {"camb": {"extra_args": {"lens_potential_accuracy": 1, "dark_energy_model": "ppf"}}},
            "params": params, "sampler": {"mcmc": {"Rminus1_stop": 0.05, "max_samples": 40000, "learn_proposal": True, "burn_in": 200}}}
    run(info)
