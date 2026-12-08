"""Check of the compressed CMB priors: Planck 2018 plik-lite (TTTEEE, l >= 30, with the two low-l TT bins) evaluated with
CAMB spectra at the best-fit late-time parameters of discharge_full_fit.py, for LCDM, CPL and the step-down.
As, n_s, tau (Gaussian prior 0.054 +- 0.007, standing in for the low-l EE) and A_planck (prior 1 +- 0.0025) are minimised;
omega_b, omega_m, h and the dark-energy parameters are held at the fit values. No lensing likelihood, no low-l EE.

Needs: pip install camb;  git clone https://github.com/heatherprince/planck-lite-py  (argv[1] = its directory).
Run:   python analysis/discharge_planck_lite.py <planck-lite-py dir>
"""
import os
import sys
import numpy as np
import camb
from scipy.optimize import minimize

sys.path.insert(0, sys.argv[1])
from planck_lite_py import PlanckLitePy  # noqa: E402

# late-time best fits of discharge_full_fit.py with Pantheon+ (om, h, omega_b, [w0, wa] or [delta, z_s])
FITS = {"lcdm": (0.3017, 0.6852, 0.0225, ()), "cpl": (0.3111, 0.6772, 0.0225, (-0.8566, -0.5023)), "step": (0.3082, 0.6766, 0.0226, (0.0818, 0.304))}


def w_table_step(delta, zs, width=0.05):
    a = np.concatenate([np.geomspace(1e-5, 0.02, 40), np.linspace(0.02, 1.0, 2000)[1:]])
    z = 1 / a - 1
    S = lambda zz: 1 / (1 + np.exp(-np.clip((zz - zs) / width, -60, 60)))
    lnrho = np.log((1 + delta * S(z)) / (1 + delta * S(0.0)))
    w = -1 - np.gradient(lnrho, np.log(a)) / 3
    return a, w


def spectra(model, om, h, wb, p, As, ns, tau):
    pars = camb.CAMBparams()
    wm = om * h * h
    pars.set_cosmology(H0=100 * h, ombh2=wb, omch2=wm - wb, mnu=0, omk=0, tau=tau, nnu=3.044)
    pars.InitPower.set_params(As=As, ns=ns)
    pars.set_for_lmax(2600, lens_potential_accuracy=0)
    pars.DarkEnergy = camb.dark_energy.DarkEnergyPPF()
    if model == "cpl":
        pars.DarkEnergy.set_params(w=p[0], wa=p[1])
    elif model == "step":
        a, w = w_table_step(*p)
        pars.DarkEnergy.set_w_a_table(a, w)
    r = camb.get_results(pars)
    c = r.get_cmb_power_spectra(pars, CMB_unit="muK", raw_cl=False)["total"]       # TT, EE, BB, TE; D_l from l = 0
    return c[2:2601, 0], c[2:2601, 3], c[2:2601, 1]


if __name__ == "__main__":
    P = PlanckLitePy(data_directory=os.path.join(sys.argv[1], "data"), year=2018, spectra="TTTEEE", use_low_ell_bins=True)
    out = {}
    for model, (om, h, wb, p) in FITS.items():
        def chi2(x):
            lnAs, ns, tau, ap = x
            if not (0.01 < tau < 0.15 and 0.9 < ns < 1.03):
                return 1e9
            tt, te, ee = spectra(model, om, h, wb, p, np.exp(lnAs) * 1e-10, ns, tau)
            P.calPlanck = ap
            return -2 * P.loglike(tt, te, ee, 2) + ((tau - 0.054) / 0.007) ** 2 + ((ap - 1) / 0.0025) ** 2
        r = minimize(chi2, [3.045, 0.965, 0.054, 1.0], method="Nelder-Mead", options={"xatol": 1e-4, "fatol": 0.02, "maxiter": 120})
        out[model] = r.fun
        print(f"{model:5s} chi2_planck-lite = {r.fun:8.2f}   (lnAs, ns, tau, A_planck) = {np.round(r.x, 4)}", flush=True)
    for m in ("cpl", "step"):
        print(f"delta chi2_planck({m} - lcdm) = {out[m] - out['lcdm']:+.2f}   (the compressed priors gave {'-1.8' if m == 'cpl' else '+1.6'})")
