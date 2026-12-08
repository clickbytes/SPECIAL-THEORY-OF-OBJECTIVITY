"""Direction test for the discharge (docs/discharge-plan.md, D3d): is there a dipole in the low-redshift Hubble
diagram of Pantheon+ beyond flat LCDM?  GLS fit of residual distance moduli, z in (zmin, zmax), to a + b.n (4 parameters)
with the full STAT+SYS covariance of that subset.  Run: python analysis/discharge_dipole.py <dir with pp.dat, pp.cov>"""
import sys
import numpy as np


def run(d, zmin, zmax, om=0.302, h=0.685, zcol="zHD"):
    lines = open(d + "/pp.dat").read().split("\n")
    ix = {k: i for i, k in enumerate(lines[0].split())}
    rows = [l.split() for l in lines[1:] if l.strip()]
    g = lambda k: np.array([float(r[ix[k]]) for r in rows])
    z, zh, mb, ra, dec = g(zcol), g("zHEL"), g("m_b_corr"), np.radians(g("RA")), np.radians(g("DEC"))
    n = len(rows)
    C = np.loadtxt(d + "/pp.cov", skiprows=1).reshape(n, n)
    k = (z > zmin) & (z < zmax)
    zz = np.linspace(0, 0.3, 3001)
    E = np.sqrt(om * (1 + zz) ** 3 + 1 - om)
    I = np.concatenate([[0], np.cumsum(0.5 * (1 / E[1:] + 1 / E[:-1]) * np.diff(zz))])
    mu = 5 * np.log10((1 + zh[k]) * np.interp(z[k], zz, I))
    r = mb[k] - mu
    Ci = np.linalg.inv(C[np.ix_(k, k)])
    nvec = np.stack([np.cos(dec[k]) * np.cos(ra[k]), np.cos(dec[k]) * np.sin(ra[k]), np.sin(dec[k])], 1)
    X0 = np.ones((k.sum(), 1)); X1 = np.hstack([X0, nvec])
    def gls(X):
        F = X.T @ Ci @ X
        b = np.linalg.solve(F, X.T @ Ci @ r)
        return b, np.linalg.inv(F), r @ Ci @ r - 2 * b @ X.T @ Ci @ r + b @ F @ b
    b0, _, c0 = gls(X0); b1, cov1, c1 = gls(X1)
    amp = np.linalg.norm(b1[1:])
    # dipole of mu -> dipole of H0: dmu = -5 log10(1 + dH/H) ~ -2.17 dH/H  => dH/H = amp / 2.17 (low z limit)
    l = np.degrees(np.arctan2(b1[2], b1[1])) % 360; bb = np.degrees(np.arcsin(b1[3] / amp))
    return k.sum(), c0 - c1, amp, amp / 2.1715, (l, bb), np.sqrt(np.diag(cov1))[1:]


if __name__ == "__main__":
    # zHD = CMB-frame redshift WITH the Pantheon+ peculiar-velocity correction (Carr et al. 2022, from the 2M++ reconstruction);
    # zCMB = the same without it. Their difference is what the reconstruction removes.
    for zcol in ("zCMB", "zHD"):
        for zmin, zmax in ((0.01, 0.06), (0.01, 0.1), (0.01, 0.15), (0.01, 0.3)):
            N, dchi, amp, dh, (ra, dec), se = run(sys.argv[1], zmin, zmax, zcol=zcol)
            print(f"{zcol:4s} {zmin}<z<{zmax}: N={N:4d}  dchi2(3 dof)={dchi:6.2f}  |dipole in mu|={amp:.4f} mag  (dH/H~{dh*100:.1f} %)  dir RA={ra:5.1f} Dec={dec:5.1f}")
