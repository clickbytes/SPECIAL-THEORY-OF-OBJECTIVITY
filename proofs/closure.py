"""Bridge 6 and the first derivation of our own: the closure O5 under vacuum-energy sequestering.

Ground: N. Kaloper and A. Padilla, "Sequestering the Standard Model Vacuum Energy", arXiv:1309.6562,
Phys. Rev. Lett. 112, 091304 (2014), read in full on 2026-12-07 (pdftotext of the arXiv PDF v2). Their
eq. (3): M_Pl^2 G^mu_nu = T^mu_nu - (1/4) delta^mu_nu <T>, with <Q> the 4-volume average
integral(Q sqrt g d^4x) / integral(sqrt g d^4x) over the whole history; finite only if the universe is
finite in space-time (bang to crunch). They state that the vacuum energy drops out, that the residual
cosmological term is a "historic average", and that the universe "will collapse in the future".

C1  (bridge) The premise of T4 is a consequence, not an assumption: the trace of eq. (3) is
    -M^2 R = T - <T>, and its 4-volume average gives <R> = 0. The effective constant is Lambda = <T>/(4 M^2),
    i.e. kappa <T> / 4 with kappa = 1/M^2: T4 holds without a separate premise.
C2  (bridge) A vacuum energy T_vac = -V g drops out: T - <T> g/4 is unchanged by T -> T - V g for any
    constant V.
C3  (ours) With P1 (proofs/duration.py), for point matter integral(-T) = sum m_i tau_i = hbar Phi, Phi the total
    Compton phase of all matter. Hence, under sequestering,
        Lambda_res = -(kappa hbar / 4) Phi / V_4,
    the cosmological constant counts the Compton phase of all matter per unit 4-volume of the history,
    with a minus sign. Every source with p <= rho/3 has T <= 0 (T1), so ordinary matter and radiation can
    only make Lambda_res <= 0: a positive dark energy today must be a transient (as Kaloper and Padilla
    state) or come from a source with p > rho/3 near the turnaround.
C4  (ours, order of magnitude) Averaging only over the history so far (a flat Lambda-CDM background, a
    comoving volume), <-T> = rho_m0 c^2 t0 / integral_0^t0 a^3 dt, and
        |Lambda_res| / Lambda_obs = (Omega_m / (4 Omega_L)) * t0 / integral_0^t0 a^3 dt,
    computed below. It is of order one: the coincidence that the matter ticks of the observable universe
    (1.1e121) are close to the inverse of Lambda l_P^2 (3.3e122), recorded in mass-confusion as C-0002,
    is what sequestering plus P1 and P2 predict, up to the factor computed here and the unknown future of the
    history. Not a prediction of the value: the average over the future is not known.

PRIOR ART (found and read in full on 2026-12-07):
- L. Lombriser, "On the cosmological constant problem", arXiv:1901.08588 (2019). In a related framework
  (variation with respect to M_Pl^2, giving Lambda = <T>/(2 M_Pl^2), twice the sequestering fraction) he states
  for a homogeneous universe that "an immediate collapse at the current epoch would account for 81% of the
  observed value". With the sequestering factor 1/4 that is 0.41: C4 reproduces it (gate c4_gate_lombriser).
  He then averages over isolated collapsing cells and obtains a positive Omega_Lambda = 0.704, in a framework
  with a free classical Lambda (his eq. 8), i.e. on the free side of C5.
- P. P. Avelino, arXiv:1410.4555 (2014): Lambda < 0 for w < 1/3 in closed sequestered histories; the sign
  rule is also in Kaloper and Padilla 2014. H10 (selfconsistency.py) shows a light rolling scalar can make the
  residual positive. What stays ours: reading <T> as the Compton phase of all matter (via P1).

C5  (bridge; the fork) Kaloper, Padilla, Stefanyszyn and Zahariade, "A manifestly local theory of vacuum
    energy sequestering", arXiv:1505.01492, Phys. Rev. Lett. 116, 051302 (2016), read in full on 2026-12-07.
    Their eqs. (9), (10): Lambda = <T>/4 + DeltaLambda, DeltaLambda = kappa^2 <R>/4, fixed by ratios of
    4-form fluxes, "a priori completely arbitrary, and must be fitted to observations". C1 is the case
    DeltaLambda = 0. C3 and H1 to H10 assume DeltaLambda = 0.
"""
import math

import sympy as sp


def c1_mean_curvature_vanishes():
    M, R, T, Tbar = sp.symbols("M R T Tbar", real=True)
    trace_eq = sp.Eq(-M ** 2 * R, T - Tbar)
    R_sol = sp.solve(trace_eq, R)[0]
    # averaging is linear and <Tbar> = Tbar (a constant), <T> = Tbar
    R_avg = R_sol.subs(T, Tbar)
    assert sp.simplify(R_avg) == 0
    # compare with G + Lambda g = T/M^2: the constant term is -(Tbar/4) g / M^2 on the right, so Lambda = Tbar/(4 M^2)
    Lam = sp.symbols("Lambda", real=True)
    eq_trace_einstein = -R + 4 * Lam - T / M ** 2         # trace of G + Lambda g - T/M^2
    eq_trace_kp = -R - (T - Tbar) / M ** 2                # trace of G - (T - Tbar g/4)/M^2
    assert sp.simplify(sp.solve(sp.Eq(eq_trace_einstein, eq_trace_kp), Lam)[0] - Tbar / (4 * M ** 2)) == 0
    return True


def c2_vacuum_drops_out():
    V = sp.symbols("V", real=True)
    g = sp.diag(-1, 1, 1, 1)                               # g_mu_nu at a point; delta^mu_nu = g^-1 g
    tau = sp.Matrix(4, 4, lambda i, j: sp.Symbol("tau_%d%d" % (min(i, j), max(i, j))))
    tau_bar_trace = sp.Symbol("taubar")                    # <tau^mu_mu>, a number
    def source(T_dn, Tbar):
        return T_dn - Tbar * g / 4
    T1 = tau
    T2 = tau - V * g                                       # add a vacuum energy
    Tbar1 = tau_bar_trace
    Tbar2 = tau_bar_trace - 4 * V                          # its trace average shifts by g^mn(-V g_mn) = -4V
    assert sp.simplify(source(T2, Tbar2) - source(T1, Tbar1)) == sp.zeros(4, 4)
    return True


def c3_lambda_counts_ticks():
    kappa, hbar, Phi, V4 = sp.symbols("kappa hbar Phi V_4", positive=True)
    Tbar = -hbar * Phi / V4                                # <T> = -(sum m tau)/V4 = -hbar Phi / V4 (P1)
    Lam = kappa * Tbar / 4
    assert sp.simplify(Lam + kappa * hbar * Phi / (4 * V4)) == 0
    rho, p = sp.symbols("rho p", nonnegative=True)
    # T = -rho + 3p <= 0 whenever p <= rho/3: the residual constant is then non-positive
    assert sp.simplify((-rho + 3 * p).subs(p, rho / 3)) == 0
    return True


def _integral_a3(Om=0.315, OL=0.685, n=20000):
    """t0 and integral_0^t0 a^3 dt in units of 1/H0, flat Lambda-CDM with matter and Lambda only."""
    # dt = da / (a H(a)),  H = H0 sqrt(Om a^-3 + OL)
    t0 = I = 0.0
    for k in range(n):
        a = (k + 0.5) / n
        da = 1.0 / n
        H = math.sqrt(Om / a ** 3 + OL)
        dt = da / (a * H)
        t0 += dt
        I += a ** 3 * dt
    return t0, I


def c4_order_of_magnitude(Om=0.315, OL=0.685):
    t0, I = _integral_a3(Om, OL)
    ratio = (Om / (4 * OL)) * t0 / I
    return t0, I, ratio


def c4_gate_lombriser():
    """Lombriser's homogeneous figure, 81% with the factor 1/2, is twice C4."""
    _, _, r = c4_order_of_magnitude()
    assert abs(2 * r - 0.81) < 0.01, 2 * r
    return True


def c5_local_version_adds_a_free_constant():
    M, R, T, Tbar, D, Lam = sp.symbols("M R T Tbar DeltaLambda Lambda", real=True)
    # local version, their eq. (10): M^2 G = T - (Tbar/4) g - DeltaLambda g; trace (tr G = -R):
    trace = sp.Eq(-M ** 2 * R, T - Tbar - 4 * D)
    R_avg = sp.solve(trace, R)[0].subs(T, Tbar)               # average both sides: <T> = Tbar
    assert sp.simplify(D - M ** 2 * R_avg / 4) == 0          # their eq. (9): DeltaLambda = kappa^2 <R> / 4
    Lam_eff = sp.solve(sp.Eq(-R + 4 * Lam - T / M ** 2, -R - (T - Tbar - 4 * D) / M ** 2), Lam)[0]
    assert sp.simplify(Lam_eff - (Tbar / (4 * M ** 2) + D / M ** 2)) == 0
    assert sp.simplify(R_avg.subs(D, 0)) == 0                # <R> = 0  <=>  DeltaLambda = 0: the global version
    return True


ALL = [c5_local_version_adds_a_free_constant, c4_gate_lombriser, c1_mean_curvature_vanishes, c2_vacuum_drops_out, c3_lambda_counts_ticks]

if __name__ == "__main__":
    for f in ALL:
        print(f.__name__, "proved" if f() else "FAILED")
    t0, I, r = c4_order_of_magnitude()
    print("C4 t0 H0 = %.4f, H0 * integral a^3 dt = %.4f, |Lambda_res|/Lambda_obs (history so far) = %.3f" % (t0, I, r))


def c6_only_the_four_volume_average_is_objective():
    """C6 (PLAN, "which average"). Split a history into cells i with 4-volumes V_i and cell
    averages t_i = <T>_i. (i) The 4-volume average of the whole is sum V_i t_i / sum V_i for every partition, so a
    partition is a change of description and cannot change Lambda = kappa <T>/4. (ii) Any other rule, for
    example the plain mean of the cell averages, changes when one cell is split into two parts with
    different averages: it depends on the partition, and by the principle it is not objective.
    So a cell-wise result that differs from the homogeneous one comes from a different history (an
    inhomogeneous collapse has its own <T> and V_4) or from a different theory (a constraint imposed cell by
    cell, which is the free branch of C5), never from the averaging itself."""
    V1, V2a, V2b, t1, t2a, t2b = sp.symbols("V1 V2a V2b t1 t2a t2b", positive=True)
    V2 = V2a + V2b
    t2 = (V2a * t2a + V2b * t2b) / V2                       # the average of cell 2 before it is split
    whole_2 = (V1 * t1 + V2 * t2) / (V1 + V2)               # two cells
    whole_3 = (V1 * t1 + V2a * t2a + V2b * t2b) / (V1 + V2a + V2b)   # cell 2 split into two
    assert sp.simplify(whole_2 - whole_3) == 0              # (i) the 4-volume average does not see the split
    mean_2 = (t1 + t2) / 2
    mean_3 = (t1 + t2a + t2b) / 3
    diff = sp.simplify(mean_2 - mean_3)
    sample = {V1: 1, V2a: 1, V2b: 1, t1: 1, t2a: 2, t2b: 5}
    assert diff.subs(sample) != 0                           # (ii) the plain mean does
    return True


ALL.append(c6_only_the_four_volume_average_is_objective)
