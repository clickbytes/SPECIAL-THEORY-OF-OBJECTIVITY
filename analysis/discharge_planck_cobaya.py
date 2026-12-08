"""Fuller check of the CMB side: Planck 2018 low-l TT, low-l EE, plik-lite TTTEEE and lensing (Cobaya's native Python
versions of the Planck likelihoods, data from CobayaSampler/planck_native_data) with CAMB, at the best-fit late-time
parameters of discharge_full_fit.py (Pantheon+) for LCDM, CPL and the step-down. A_s, n_s, tau and A_planck are minimised;
omega_b, omega_m, h and the dark-energy parameters are held. The step-down enters CAMB as a tabulated w(a) (PPF).

Needs: pip install cobaya camb;  cobaya-install planck_2018_lowl.TT planck_2018_lowl.EE planck_2018_lensing.native
       planck_2018_highl_plik.TTTEEE_lite_native -p <packages>.     Run: python analysis/discharge_planck_cobaya.py <packages>
"""
import sys
import numpy as np
import camb
from scipy.optimize import minimize
from cobaya.model import get_model

FITS = {"lcdm": (0.3017, 0.6852, 0.0225, ()), "cpl": (0.3111, 0.6772, 0.0225, (-0.8566, -0.5023)), "step": (0.3082, 0.6766, 0.0226, (0.0818, 0.304))}
STEP = {"on": None}
_orig = camb.set_params


def _patched(*a, **k):
    if STEP.get("carrier") and "w" in k:                  # the step-down parameters (delta, z_s) travel as (w, wa)
        STEP["on"] = (float(k.pop("w")), float(k.pop("wa")))
    p = _orig(*a, **k)
    if STEP["on"] is not None:
        d, zs = STEP["on"]
        aa = np.concatenate([np.geomspace(1e-5, 0.02, 40), np.linspace(0.02, 1.0, 2000)[1:]])
        z = 1 / aa - 1
        S = lambda zz: 1 / (1 + np.exp(-np.clip((zz - zs) / 0.05, -60, 60)))
        w = -1 - np.gradient(np.log((1 + d * S(z)) / (1 + d * S(0.0))), np.log(aa)) / 3
        p.DarkEnergy.set_w_a_table(aa, w)
    return p


camb.set_params = _patched


def make_model(pk, om, h, wb, p, model):
    params = {"logA": {"prior": {"min": 2.5, "max": 3.6}, "ref": 3.05, "drop": True},
              "As": {"value": "lambda logA: 1e-10*np.exp(logA)"},
              "ns": {"prior": {"min": 0.9, "max": 1.03}, "ref": 0.966},
              "tau": {"prior": {"min": 0.01, "max": 0.15}, "ref": 0.055},
              "A_planck": {"prior": {"dist": "norm", "loc": 1.0, "scale": 0.0025}, "ref": 1.0},
              "H0": 100 * h, "ombh2": wb, "omch2": om * h * h - wb, "mnu": 0.0, "nnu": 3.044, "omk": 0.0}
    if model == "cpl":
        params["w"], params["wa"] = p
    extra = {"lens_potential_accuracy": 1, "dark_energy_model": "ppf"}
    info = {"packages_path": pk, "debug": False,
            "likelihood": {"planck_2018_lowl.TT": None, "planck_2018_lowl.EE": None,
                           "planck_2018_highl_plik.TTTEEE_lite_native": None, "planck_2018_lensing.native": None},
            "theory": {"camb": {"extra_args": extra}}, "params": params}
    return get_model(info)


if __name__ == "__main__":
    pk = sys.argv[1]
    out = {}
    for name, (om, h, wb, p) in FITS.items():
        STEP["on"] = p if name == "step" else None
        m = make_model(pk, om, h, wb, p, name)
        def chi2(x):
            pt = {"logA": x[0], "ns": x[1], "tau": x[2], "A_planck": x[3]}
            if not (0.01 < x[2] < 0.15 and 0.9 < x[1] < 1.03):
                return 1e9
            lp = m.logposterior(pt)
            return -2 * (lp.loglike if np.isfinite(lp.loglike) else -1e9) + ((x[3] - 1) / 0.0025) ** 2     # the A_planck prior is not in loglike
        r = minimize(chi2, [3.05, 0.966, 0.055, 1.0], method="Nelder-Mead", options={"xatol": 1e-4, "fatol": 0.02, "maxiter": 300})
        lp = m.logposterior({"logA": r.x[0], "ns": r.x[1], "tau": r.x[2], "A_planck": r.x[3]}, as_dict=True)
        out[name] = r.fun
        print(f"{name:5s} -2 loglike = {r.fun:9.2f}  (lnA, ns, tau, A_planck) = {np.round(r.x, 4)}  per-likelihood chi2: " +
              ", ".join(f"{k.split('.')[-1][:14]}={-2 * v:.1f}" for k, v in lp["loglikes"].items()), flush=True)
    for k in ("cpl", "step"):
        print(f"delta chi2 ({k} - lcdm) = {out[k] - out['lcdm']:+.2f}")
