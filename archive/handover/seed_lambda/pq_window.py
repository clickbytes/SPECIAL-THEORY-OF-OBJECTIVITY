"""Peccei-Quinn branch of SEED + foundation(lambda): a complex PQ field Phi = (rho + i a)/sqrt2 with
V > kappa |H|^2 |Phi|^2 + lambda_S (|Phi|^2 - f_a^2/2)^2, plus the seesaw neutrino N.

Above the radial mass m_rho: two real scalars run with the portal kappa (nS = 2 in the one-loop terms);
at m_rho the tree-level threshold lambda -> lambda + kappa^2/(4 lambda_S) (Elias-Miro, Espinosa, Giudice,
Lee, Strumia 2012). Optional KSVZ quark: one Dirac colour triplet with Y = 0 above m_Q (b3: 7 -> 19/3).
F1 and F2 at M_Pl are solved for (kappa, y_N); stability = lambda >= -1e-4 below M_Pl/2.

THIS IS THE SMASH SETUP (Ballesteros, Redondo, Ringwald, Tamarit, arXiv 1608.05414 / 1610.01639),
already sealed in clickbytes/seed as row E12 (iteration 159, instability scale 4.5e10 GeV with seed.rgegpu).
What this script adds is F1 + F2 at M_Pl solved jointly with N, and the scan in lambda_S.

Results of the run of 2026-12-07 (cloud session, m_t 172.57, M_h 125.20, alpha_s 0.1180):
  SM lambda < 0 from 10^10.65 GeV
  m_rho_max = 10^10.64 GeV = 4.4e10 GeV for every lambda_S and every KSVZ variant
  lambda_S: 0.001 0.01 0.03 0.1 0.2 0.3 -> f_a_max 9.8e11 3.1e11 1.8e11 9.8e10 6.9e10 5.6e10 GeV
            m_a_min (5.69 ueV * 1e12/f_a) 5.8 18 32 58 82 101 micro-eV; kappa 0.007 ... 0.120
  lambda_S = 0.4: no solution (lambda_S runs non-perturbative before M_Pl)
  y_N 0.26 ... 0.38 (M_N 4e13 ... 9e13 GeV); the KSVZ quark raises y_N by 0.02-0.04 only.
Run: python pq_window.py          (about 6 minutes)
"""
import math, sys, os, warnings
import numpy as np
warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seed_lambda as SL
import sm3loop as sm
K = SL.K


def beta_pq(z, t, tS, tN, tQ, nS=2):
    G1, G2, G3, Y, L, k, lS, y = z
    b = np.zeros(8); b[:5] = sm.beta(z[:5], 3)
    aS = 1.0 if t >= tS else 0.0; aN = 1.0 if t >= tN else 0.0; y2 = aN*y*y
    if t >= tQ:
        b[2] += K*(4/3)*G3*G3/2
    b[4] += K*(aS*nS*k*k/2 - 2*y2*y2 + 4*L*y2)/2
    b[3] += K*(2*Y*y2)/2
    b[5] = aS*K*k*(12*L + 6*lS + 4*k + 6*Y + 2*y2 - 4.5*G2 - 0.9*G1)/2
    b[6] = aS*K*(18*lS*lS + 2*nS*k*k)/2
    b[7] = aN*K*y*(2.5*y*y + 3*Y - 2.25*G2 - 0.45*G1)/2
    return b


def decode_pq(m_rho, kappa, lS, y_N, mQ_ratio=None, steps=700, m_t=172.57):
    M_N = SL.seesaw_mass(y_N, 0.05e-9); mQ = m_rho*mQ_ratio if mQ_ratio else 1e40
    z = np.concatenate([SL.match_at_mt(m_t, 125.20, 0.1180, 80.3692), [kappa, lS, y_N]])
    t0, t1 = 2*math.log(m_t), 2*math.log(SL.M_PL_GEV)
    tS, tN, tQ = 2*math.log(m_rho), 2*math.log(M_N), 2*math.log(mQ)
    h = (t1-t0)/steps; t, jumped, lmin, lSmax = t0, False, 9.0, 0.0
    for _ in range(steps):
        if not jumped and t >= tS:
            z[4] += kappa**2/(4*lS); jumped = True
        f = lambda zz, tt: beta_pq(zz, tt, tS, tN, tQ)
        k1 = f(z, t); k2 = f(z+h/2*k1, t+h/2); k3 = f(z+h/2*k2, t+h/2); k4 = f(z+h*k3, t+h)
        z = z + h/6*(k1+2*k2+2*k3+k4); t += h
        if t < t1 - 2*math.log(2):
            lmin = min(lmin, z[4])
        lSmax = max(lSmax, z[6])
    bl = 2*sm.beta(z[:5], 3)[4] + K*(z[5]**2 - 2*z[7]**4 + 4*z[4]*z[7]**2)
    return z, bl, lmin, lSmax


def solve_pq(m_rho, lS, start, mQ_ratio=None, iters=10, eps=1e-4):
    x = np.array(start, float)

    def Fv(xv):
        z, bl, _, _ = decode_pq(m_rho, xv[0], lS, xv[1], mQ_ratio)
        return np.array([z[4], bl])
    for _ in range(iters):
        f0 = Fv(x)
        if not np.all(np.isfinite(f0)):
            return None
        J = np.column_stack([(Fv(x+eps*e)-f0)/eps for e in np.eye(2)])
        x = x - np.linalg.solve(J, f0)
    z, bl, lmin, lSmax = decode_pq(m_rho, x[0], lS, x[1], mQ_ratio)
    if not (np.isfinite(z[4]) and abs(z[4]) < 1e-8 and abs(bl) < 1e-8):
        return None
    return x, lmin, lSmax


if __name__ == "__main__":
    out = []
    for mQr, lab in ((None, "no KSVZ"), (1.0, "KSVZ m_Q=m_rho"), (0.01, "KSVZ m_Q=m_rho/100")):
        for lS in (0.001, 0.01, 0.03, 0.1, 0.2, 0.3, 0.4):
            start = (math.sqrt(4*lS*0.012), 0.288)
            lo, hi = 9.0, 12.5
            r = solve_pq(10**lo, lS, start, mQr)
            if r is None or r[1] < -1e-4:
                print(f"{lab:20s} lambda_S={lS:<5} no solution or unstable at 1e9"); continue
            best = (lo, r)
            for _ in range(7):
                mid = (lo+hi)/2; r = solve_pq(10**mid, lS, tuple(best[1][0]), mQr)
                if r is not None and r[1] >= -1e-4:
                    lo, best = mid, (mid, r)
                else:
                    hi = mid
            m_rho = 10**best[0]; fa = m_rho/math.sqrt(2*lS); ma = 5.69*(1e12/fa)
            (k, yN), lmin, lSmax = best[1]
            out.append((0 if mQr is None else mQr, lS, m_rho, fa, ma, k, yN, lSmax))
            print(f"{lab:20s} lambda_S={lS:<5} m_rho_max=10^{best[0]:.2f} f_a_max={fa:.2e} m_a_min={ma:7.1f} ueV "
                  f"kappa={k:.4f} y_N={yN:.4f} max lambda_S={lSmax:.2f}")
    np.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "pq_window.npy"), np.array(out))
