"""Freeze-out of a real scalar singlet S with a Higgs portal, V > (kappa/2)|H|^2 S^2,
and the joint solution of F1 + F2 (seed_lambda.solve) with Omega_S h^2 = 0.120.

Convention: kappa is the portal of seed_lambda.py (checked against its beta functions:
16 pi^2 beta_lambda > kappa^2/2, beta_lambda_S = 18 lambda_S^2 + 2 kappa^2).
Leading order: tree-level sigma(s) for S S -> W W, Z Z, f f (s-channel h) and S S -> h h
(contact, s-channel h, t/u-channel S); Gondolo-Gelmini thermal average; Boltzmann equation
with g*(T), g*s(T) from free-gas integrals (valid above the QCD transition).
Check: a constant <sigma v> = 2.2e-26 cm^3/s at 100 GeV gives Omega h^2 = 0.1095.

Results of the run of 2026-12-07 (cloud session):
  M_S = 1000 GeV, kappa = 0.3046 -> Omega_S h^2 = 0.1235
  crossing of kappa(F1+F2) and kappa(relic): M_S = 981 GeV, kappa = 0.3044, y_N = 0.5712,
  M_N = 1.98e14 GeV, Omega_S h^2 = 0.1194, sigma_SI = 8.47e-46 cm^2 (f_N = 0.30)
  -> excluded by LZ 2024 (Escudero and Hambye 2025, arXiv 2505.02408: thermal real singlet >~ 20 TeV at NLO).
Run: python s_relic.py            (about 2 minutes)
"""
import math, sys, os
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.special import kve
from scipy.optimize import brentq
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import seed_lambda as SL

PART = [(0, 2, 0), (0, 16, 0), (80.37, 6, 0), (91.19, 3, 0), (125.2, 1, 0),
        (0.000511, 4, 1), (0.1057, 4, 1), (1.777, 4, 1), (0, 6, 1),
        (0.0022, 12, 1), (0.0047, 12, 1), (0.095, 12, 1), (1.27, 12, 1), (4.18, 12, 1), (172.6, 12, 1)]
zg = np.logspace(-4, np.log10(60), 400)


def _int(z, f, kind):
    sg = 1 if f else -1
    a = quad(lambda u: u*u*math.sqrt(max(u*u-z*z, 0))/(math.exp(u)+sg), z, z+80, limit=200)[0]
    if kind == "rho":
        return 15/np.pi**4*a
    b = quad(lambda u: max(u*u-z*z, 0)**1.5/(math.exp(u)+sg), z, z+80, limit=200)[0]
    return 45/(4*np.pi**4)*(a + b/3)


TAB = {f: (np.array([_int(z, f, "rho") for z in zg]), np.array([_int(z, f, "s") for z in zg])) for f in (0, 1)}


def gstar(T):
    gr = gs = 0.0
    for m, g, f in PART:
        z = max(m/T, 1e-4)
        if z < 60:
            gr += g*np.interp(np.log(z), np.log(zg), TAB[f][0])
            gs += g*np.interp(np.log(z), np.log(zg), TAB[f][1])
    return gr, gs


v, mh, Gh, mW, mZ, mt, mb = 246.22, 125.2, 4.1e-3, 80.37, 91.19, 160.0, 2.9


def Gam_h(m):
    g = 0.0
    for mv, c in ((mW, 1/(16*np.pi)), (mZ, 1/(32*np.pi))):
        x = 4*mv*mv/(m*m)
        if x < 1:
            g += c*m**3/v**2*math.sqrt(1-x)*(1-x+0.75*x*x)
    for mf, nc in ((mt, 3), (mb, 3), (1.777, 1)):
        x = 4*mf*mf/(m*m)
        if x < 1:
            g += nc*mf*mf*m/(8*np.pi*v*v)*(1-x)**1.5
    return g


GL_x, GL_w = np.polynomial.legendre.leggauss(24)


def sigma(s, M, k):
    bi = math.sqrt(max(1-4*M*M/s, 1e-300)); rs = math.sqrt(s)
    D2 = 1/((s-mh*mh)**2 + (mh*Gh)**2)
    sig = k*k*v*v*D2*Gam_h(rs)/(rs*bi)
    if s > 4*mh*mh:
        bf = math.sqrt(1-4*mh*mh/s); pi_, pf = rs*bi/2, rs*bf/2
        A = -k*(1 + 3*mh*mh/(s-mh*mh))
        t = M*M + mh*mh - s/2 + 2*pi_*pf*GL_x; u = M*M + mh*mh - s/2 - 2*pi_*pf*GL_x
        Msq = (A - k*k*v*v*(1/(t-M*M) + 1/(u-M*M)))**2
        sig += bf/(32*np.pi*s*bi)*0.5*np.sum(GL_w*Msq)
    return sig


def sv_avg(x, M, k):
    f = lambda w: sigma(4*M*M*(1+w)**2, M, k)*w*(2+w)*(1+w)**2*kve(1, 2*x*(1+w))*math.exp(-2*x*w)
    return 8*x/kve(2, x)**2*quad(f, 0, 40/x, limit=200, points=[1/x, 5/x])[0]


def relic(M, svfun, g=1, x0=3.0, x1=600.0):
    xs = np.logspace(np.log10(x0), np.log10(x1), 90)
    lsv = np.log([svfun(x) for x in xs]); MPL = 1.2209e19

    def rhs(x, W):
        T = M/x; gr, gs = gstar(T); _, gs2 = gstar(T*1.01)
        dlng = (math.log(gs2)-math.log(gs))/math.log(1.01)
        s_ent = 2*np.pi**2/45*gs*T**3; H = math.sqrt(4*np.pi**3*gr/45)*T*T/MPL
        Yeq = 45*g/(4*np.pi**4*gs)*x*x*kve(2, x)*math.exp(-x)
        Y = math.exp(W[0]); svx = math.exp(np.interp(math.log(x), np.log(xs), lsv))
        return [-(1+dlng/3)*s_ent*svx/(H*x)*(Y - Yeq*Yeq/Y)]
    gs0 = gstar(M/x0)[1]
    W0 = math.log(45*g/(4*np.pi**4*gs0)*x0*x0*kve(2, x0)*math.exp(-x0))
    sol = solve_ivp(rhs, (x0, x1), [W0], method="Radau", rtol=1e-8, atol=1e-10)
    return 2.7439e8*M*math.exp(sol.y[0, -1])


def sigma_SI(k, M, fN=0.30, mN=0.939):
    mu = mN*M/(mN+M)
    return k*k*fN**2*mu**2*mN**2/(4*np.pi*mh**4*M*M)*3.894e-28


def kappa_relic(M):
    g = lambda lk: math.log(relic(M, lambda x: sv_avg(x, M, math.exp(lk)))/0.120)
    return math.exp(brentq(g, math.log(0.02), math.log(5.0), xtol=1e-4))


if __name__ == "__main__":
    print("check: const 2.2e-26 cm3/s at 100 GeV ->", round(relic(100.0, lambda x: 2.2e-26/1.1673e-17), 4))
    rows, guess = [], (0.30, 0.57)
    for M in (300., 500., 700., 1000., 1500., 2000., 3000., 5000.):
        s = SL.solve(SL.Inputs(M_S=M, lambda_S=0.1), ("kappa", "y_N"), guess); guess = (s.kappa, s.y_N)
        Om = relic(M, lambda x: sv_avg(x, M, s.kappa)); kR = kappa_relic(M)
        rows.append((M, s.kappa, s.y_N, SL.seesaw_mass(s.y_N, s.m_nu), Om, kR))
        print(f"M_S={M:6.0f} kappa_F1F2={s.kappa:.4f} y_N={s.y_N:.4f} Omega(kappa_F1F2)={Om:.4f} kappa_relic={kR:.4f} "
              f"sigmaSI*f={sigma_SI(s.kappa, M)*min(Om/0.12, 1):.2e}")
    np.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "s_relic_scan.npy"), np.array(rows))
