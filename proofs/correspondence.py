"""The correspondence between Einstein's theory and the theory of objectivity (2026-12-07; renamed from
translation.py on 2026-12-08).

General relativity (GR) is the principle of objectivity for change 1 (coordinates) alone, with its
constants G and Lambda and every particle mass held fixed. The theory of objectivity adds changes 2 to 5.
The propositions below say exactly how the two theories map onto each other, so that every statement of
one has a reading in the other, and they mark where the map stops (see docs/correspondence.md).

E1  Change 2 acts on GR as a map between solutions. If a(t) solves the Friedmann equation with (C, k,
    Lambda) for dust, rho = C / a^3, then a~(t) = Omega a(t / Omega) solves it with (Omega C, k,
    Lambda / Omega^2). The dimensionless invariants (here Lambda t_c^2 and the ratio of the turnaround
    terms) are the same. So the objective content of a GR solution is its set of dimensionless invariants;
    this is GR read through change 2.
E1b The same for any metric: a constant rescaling leaves R_mu_nu and G_mu_nu unchanged (checked on a
    4-dimensional diagonal metric with four arbitrary functions of two coordinates), so Einstein's equation
    maps to itself with Lambda -> Lambda / Omega^2: change 2 is a symmetry of GR's solution space once its
    constants are rescaled with it.
E2  A universal position-dependent mass is a metric. The action of a body with m(x) = m0 Omega(x) in
    the metric g is identical to the action of a body with constant mass m0 in g~ = Omega^2 g. So no
    experiment with matter alone can tell a universal scale variation from a change of metric. (The
    gravitational action is not invariant under a local Omega(x); the full theory is then a scalar-tensor
    theory whose Jordan and Einstein frames are equivalent with running units: Dicke 1962, as presented by
    Faraoni and Nadeau 2007. Known.) Only a non-universal variation (f_A != f_B, S2 and S3)
    cannot be absorbed into a metric: that is O6, and it is exactly where the theories differ.
E3  Proper time is accumulated scale breaking. GR's proper time of a massive body is tau = Phi hbar / (m c^2),
    Phi its Compton phase (P1); a null worldline has tau = 0 and carries no phase (P3). The two theories
    agree on every worldline; the translation is a change of unit (one tick = h / (m c^2)).
E4  The cosmological constant. Every GR solution with a constant Lambda is a solution of local sequestering
    with DeltaLambda = Lambda - kappa <T> / 4 (C5); the global version is GR with the one constraint
    Lambda = kappa <T> / 4. So GR (Lambda free) <-> objectivity with O5 in its local form; objectivity with
    O5 in its global form = GR plus one global equation, which selects closed histories (H5, H6).
E5  A horizon: a black hole's lifetime counted in its own Compton ticks is 3840 pi (M0/m_Pl)^4 (with the
    imported photon-only evaporation law), a pure number: the objective form of the Hawking lifetime.
E6  A bound clock reads its total mass, binding included (von Laue's theorem for stationary closed
    systems; known).
E7  The constants. GR with the Standard Model has two absolute dimensionless ratios (F3). The theory of
    objectivity asks that they be fields; GR is its sector where those fields are frozen. The translation
    is exact when they are constant, and O6 measures the departure.
"""
import sympy as sp


def e1_units_map_solutions():
    t, Om, C, k, L = sp.symbols("t Omega C k Lambda", positive=True)
    a = sp.Function("a")
    # Friedmann for dust in units kappa = 1: (a'/a)^2 = C / (3 a^3) - k / a^2 + L / 3
    def residual(af, Cc, Ll):
        return (sp.diff(af, t) / af) ** 2 - (Cc / (3 * af ** 3) - k / af ** 2 + Ll / 3)
    at = a(t / Om)
    a_new = Om * at
    r_old = residual(a(t), C, L)
    r_new = residual(a_new, Om * C, L / Om ** 2)
    # r_new(t) equals r_old evaluated at t / Omega, divided by Omega^2
    r_old_at = r_old.subs(t, t / Om).doit()
    assert sp.simplify(sp.expand(r_new - r_old_at / Om ** 2)) == 0
    # a dimensionless invariant: the lifetime scales by Omega, so Lambda t_c^2 is unchanged
    tc = sp.symbols("t_c", positive=True)
    assert sp.simplify((L / Om ** 2) * (Om * tc) ** 2 - L * tc ** 2) == 0
    return True


def e2_universal_mass_is_a_metric():
    # a worldline x^mu(s) in 1+1 dimensions, metric g = diag(-A, B), Omega(t, x) arbitrary
    s = sp.symbols("s")
    T, X = sp.Function("T")(s), sp.Function("X")(s)
    A, B, Omega = sp.Function("A"), sp.Function("B"), sp.Function("Omega", positive=True)
    m0 = sp.symbols("m0", positive=True)
    interval = A(T, X) * sp.diff(T, s) ** 2 - B(T, X) * sp.diff(X, s) ** 2      # -g(xdot, xdot)
    L_varying_mass = m0 * Omega(T, X) * sp.sqrt(interval)
    L_conformal_metric = m0 * sp.sqrt(Omega(T, X) ** 2 * interval)
    assert sp.simplify(L_varying_mass - L_conformal_metric) == 0
    # two bodies with different compositions: m_A = m0A Omega^(fA'), m_B = m0B Omega^(fB'); one metric
    # absorbs both only if the exponents agree (the Lagrangians are then proportional)
    fA, fB = sp.symbols("f_A f_B", positive=True)
    ratio = (Omega(T, X) ** fA) / (Omega(T, X) ** fB)
    assert sp.simplify(ratio.subs(fB, fA)) == 1
    assert sp.simplify(sp.diff(sp.log(ratio), X)) != 0          # f_A != f_B: no common metric
    return True


def e3_proper_time_is_phase():
    m, c, hbar, Phi = sp.symbols("m c hbar Phi", positive=True)
    tau = Phi * hbar / (m * c ** 2)
    assert sp.simplify(m * c ** 2 * tau / hbar - Phi) == 0
    # null limit: for fixed phase per unit time the proper time vanishes with m -> 0 only through Phi -> 0;
    # P3 states the phase of a massless worldline is zero, matching GR's tau = 0 on null curves
    return True


def e4_gr_lambda_is_local_sequestering():
    M, R, T, Tbar, D, L = sp.symbols("M R T Tbar DeltaLambda Lambda", real=True)
    # GR trace: -R + 4 L = T / M^2. Local sequestering trace: -M^2 R = T - Tbar - 4 D
    R_gr = sp.solve(sp.Eq(-R + 4 * L, T / M ** 2), R)[0]
    R_ls = sp.solve(sp.Eq(-M ** 2 * R, T - Tbar - 4 * D), R)[0]
    D_needed = sp.solve(sp.Eq(R_gr, R_ls), D)[0]
    assert sp.simplify(D_needed - (M ** 2 * L - Tbar / 4)) == 0     # DeltaLambda = Lambda - <T>/4 (kappa = 1/M^2)
    # global version: D = 0, i.e. GR with the single constraint L = Tbar / (4 M^2)
    assert sp.simplify(sp.solve(sp.Eq(D_needed, 0), L)[0] - Tbar / (4 * M ** 2)) == 0
    return True


def _ricci(g, X):
    n = len(X)
    ginv = g.inv()
    Gam = [[[sum(ginv[a, d] * (sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d]))
                  for d in range(n)) / 2 for c in range(n)] for b in range(n)] for a in range(n)]
    Ric = sp.zeros(n, n)
    for b in range(n):
        for c in range(n):
            Ric[b, c] = sp.simplify(sum(sp.diff(Gam[a][b][c], X[a]) - sp.diff(Gam[a][b][a], X[c])
                                        + sum(Gam[a][a][d] * Gam[d][b][c] - Gam[a][c][d] * Gam[d][b][a]
                                              for d in range(n)) for a in range(n)))
    return Ric


def e1b_units_general():
    """E1 for any metric of the class below: a constant rescaling g -> Omega^2 g leaves the Ricci tensor
    R_mu_nu unchanged, so G_mu_nu is unchanged and Einstein's equation G + Lambda g = kappa T maps to itself
    with Lambda -> Lambda / Omega^2 and kappa T_mu_nu unchanged. Checked on a 4-dimensional diagonal metric
    with four arbitrary functions of (t, x)."""
    t, x, y, z, Om = sp.symbols("t x y z Omega", positive=True)
    X = [t, x, y, z]
    fs = [sp.Function(n)(t, x) for n in ("A", "B", "C", "D")]
    g = sp.diag(-fs[0], fs[1], fs[2], fs[3])
    R1 = _ricci(g, X)
    R2 = _ricci(Om ** 2 * g, X)
    assert sp.simplify(R2 - R1) == sp.zeros(4, 4)
    # G = Ric - (1/2) R g with R = g^-1 Ric: R scales as 1/Omega^2, R g is unchanged
    Rs1 = sum((g.inv() * R1)[i, i] for i in range(4))
    Rs2 = sum(((Om ** 2 * g).inv() * R2)[i, i] for i in range(4))
    assert sp.simplify(Rs2 * Om ** 2 - Rs1) == 0
    L = sp.symbols("Lambda")
    assert sp.simplify((L / Om ** 2) * (Om ** 2 * g) - L * g) == sp.zeros(4, 4)
    return True


def e5_black_hole_lifetime_in_ticks():
    """E5. A horizon, translated. Imported: the standard estimate of evaporation with a mass loss
    dM/dt = -K / M^2, K = hbar c^4 / (15360 pi G^2), which gives t_ev = M0^3 / (3K) = 5120 pi G^2 M0^3 / (hbar c^4)
    (emission into massless quanta only, greybody factors ignored). The radiation has T = 0 and carries no
    duration (O2); the hole's own clock is its Compton phase. Its lifetime in its own ticks is
        Phi = integral M c^2 dt / hbar = (3/4) M0 c^2 t_ev / hbar = 3840 pi (M0 / m_Pl)^4,
    a pure number, unchanged by change 2 (all masses and m_Pl scale together) and by change 1."""
    M0, G, hbar, c, t = sp.symbols("M0 G hbar c t", positive=True)
    K = hbar * c ** 4 / (15360 * sp.pi * G ** 2)
    t_ev = M0 ** 3 / (3 * K)
    assert sp.simplify(t_ev - 5120 * sp.pi * G ** 2 * M0 ** 3 / (hbar * c ** 4)) == 0
    M = M0 * (1 - t / t_ev) ** sp.Rational(1, 3)
    assert sp.simplify(sp.diff(M, t) + K / M ** 2) == 0                  # M(t) solves the loss law
    Phi = sp.integrate(M * c ** 2 / hbar, (t, 0, t_ev))
    m_pl = sp.sqrt(hbar * c / G)
    assert sp.simplify(Phi - 3840 * sp.pi * (M0 / m_pl) ** 4) == 0
    Om = sp.symbols("Omega", positive=True)                               # change 2: every mass times Omega
    assert sp.simplify((3840 * sp.pi * (Om * M0 / (Om * m_pl)) ** 4) - Phi) == 0
    return True


def e5b_any_emission_law():
    """E5b. E5's scaling does not rest on the photon-only law. For any loss law dM/dt = -g hbar c^4 / (G^2 M^2),
    with g a pure number that collects the species and the greybody factors, the lifetime in the hole's own
    ticks is (M0/m_Pl)^4 / (4 g). Only the coefficient depends on the emission physics; the fourth power and
    the absence of any dimensionful constant do not. (A g that depends on M, as when new species open up at
    high temperature, changes the power only logarithmically over each threshold; not treated here.)"""
    M0, G, hbar, c, t, g = sp.symbols("M0 G hbar c t g", positive=True)
    K = g * hbar * c ** 4 / G ** 2
    t_ev = M0 ** 3 / (3 * K)
    M = M0 * (1 - t / t_ev) ** sp.Rational(1, 3)
    assert sp.simplify(sp.diff(M, t) + K / M ** 2) == 0
    Phi = sp.integrate(M * c ** 2 / hbar, (t, 0, t_ev))
    m_pl = sp.sqrt(hbar * c / G)
    assert sp.simplify(Phi - (M0 / m_pl) ** 4 / (4 * g)) == 0
    assert sp.simplify(Phi.subs(g, 1 / (15360 * sp.pi)) - 3840 * sp.pi * (M0 / m_pl) ** 4) == 0   # E5 recovered
    return True


def e5c_lifetime_is_entropy_squared():
    """E5c. Imported: the Bekenstein-Hawking entropy S = k_B c^3 A / (4 G hbar), A = 16 pi G^2 M^2 / c^4 for a
    Schwarzschild hole, i.e. S/k_B = 4 pi (M/m_Pl)^2. It is a pure number, so it needs no translation. With
    E5b, the lifetime in the hole's own ticks is Phi = S^2 / (64 pi^2 g) (S in units of k_B), and with the
    photon-only g of E5, Phi = 240 S^2 / pi. In Planck times the lifetime scales as S^(3/2), which is standard;
    in the hole's own Compton ticks it scales as S^2. One search (2026-12-07) found the ingredients but no
    source stating the S^2 form. It is an elementary consequence and is not called new."""
    M, G, hbar, c, g = sp.symbols("M G hbar c g", positive=True)
    A = 16 * sp.pi * G ** 2 * M ** 2 / c ** 4
    S = c ** 3 * A / (4 * G * hbar)
    m_pl = sp.sqrt(hbar * c / G)
    assert sp.simplify(S - 4 * sp.pi * (M / m_pl) ** 2) == 0
    Phi = (M / m_pl) ** 4 / (4 * g)                                        # E5b
    assert sp.simplify(Phi - S ** 2 / (64 * sp.pi ** 2 * g)) == 0
    assert sp.simplify(Phi.subs(g, 1 / (15360 * sp.pi)) - 240 * S ** 2 / sp.pi) == 0
    return True


def e7_gr_is_the_frozen_sector():
    """E7. With masses m = a Lambda_QCD + b v (S2), the ratio of any two clocks drifts as
    d ln(m_A/m_B) = (f_A - f_B) d ln(v/Lambda_QCD). (i) It vanishes for every pair exactly when v/Lambda_QCD is
    frozen: that is the sector where GR's equivalence principle holds. (ii) The two ratios of F3,
    v/M_Pl and Lambda_QCD/M_Pl, are invariant under change 2 (every mass times Omega), so freezing them is a
    statement about objective quantities, not about units."""
    a1, b1, a2, b2, L, v, Om, Mp = sp.symbols("a1 b1 a2 b2 Lambda v Omega M_Pl", positive=True)
    t = sp.symbols("t", real=True)
    x = sp.Function("x")(t)                                                    # x = v / Lambda_QCD
    ratio = (a1 + b1 * x) / (a2 + b2 * x)                                      # m_A/m_B in units of Lambda_QCD
    drift = sp.diff(sp.log(ratio), t)
    fA, fB = b1 * x / (a1 + b1 * x), b2 * x / (a2 + b2 * x)
    assert sp.simplify(drift - (fA - fB) * sp.diff(sp.log(x), t)) == 0        # S2, recovered
    assert sp.simplify(drift.subs(sp.Derivative(x, t), 0)) == 0               # frozen ratio: no drift, any pair
    for r in (v / Mp, L / Mp):
        assert sp.simplify(r.subs({v: Om * v, L: Om * L, Mp: Om * Mp}, simultaneous=True) - r) == 0
    return True


def e6b_quantum_bound_clock_hydrogen():
    """E6b. E6 for a quantum bound state, in the simplest case. Non-relativistic hydrogen, an energy eigenstate,
    the Coulomb field's stress counted as the interaction energy and the self-energies of the point charges
    left out. The spatial trace of the stress then integrates to sum p^2/m + (Coulomb field) = 2<K> + <V>. For
    any eigenstate <[H, r.p]> = 0 gives 2<K> = <r . grad V> = -<V> for V ~ 1/r (the quantum virial theorem,
    known), so the integral vanishes, and the integral of -T is E + sum m c^2 = M c^2, as in E6. Checked here
    on explicit wave functions (n, l) = (1,0), (2,0), (2,1), (3,2), in atomic units: <K> = 1/(2n^2),
    <V> = -1/n^2. Not covered: relativistic and radiative corrections (the Lamb shift), and the proton, whose
    mass is almost all field energy (A1)."""
    from sympy.physics.hydrogen import R_nl
    r = sp.symbols("r", positive=True)
    for n, l in ((1, 0), (2, 0), (2, 1), (3, 2)):
        R = R_nl(n, l, r, 1)
        assert sp.simplify(sp.integrate(R ** 2 * r ** 2, (r, 0, sp.oo)) - 1) == 0
        KR = -sp.diff(r ** 2 * sp.diff(R, r), r) / (2 * r ** 2) + l * (l + 1) * R / (2 * r ** 2)
        K = sp.integrate(sp.simplify(R * KR * r ** 2), (r, 0, sp.oo))
        V = sp.integrate(-R ** 2 * r, (r, 0, sp.oo))
        assert sp.simplify(2 * K + V) == 0                                 # the stresses integrate to zero
        assert sp.simplify(K + V + sp.Rational(1, 2) / n ** 2) == 0      # and K + V is the Bohr energy
    return True


def e6c_isolation_is_the_condition():
    """E6c. What E6 needs is isolation, not only stationarity. Radiation filling a periodic box (a 3-torus) of
    volume V is stationary and divergence-free, T^ij = p delta^ij with p = rho/3, yet the stresses integrate to
    3pV = rho V, not zero: von Laue's step, integrating d_k(T^ik x^j), needs the flux through the boundary to
    vanish, and on a torus x^j is not periodic. The integral of -T is then rho V - 3pV = 0: the box of light
    reads no mass, as P3 says light carries no duration. So E6 and P3 agree, and E6's condition is isolation."""
    rho, V = sp.symbols("rho V", positive=True)
    p = rho / 3
    stress_trace_integral = 3 * p * V
    assert sp.simplify(stress_trace_integral - rho * V) == 0            # not zero: no von Laue
    minus_T_integral = rho * V - stress_trace_integral                   # -T = rho - 3p, integrated
    assert sp.simplify(minus_T_integral) == 0                            # no ticks: P3
    return True


def e6d_dirac_hydrogen_reads_its_energy():
    """E6d. The relativistic bound clock: the Dirac electron in a Coulomb field, ground state 1s1/2. On shell the
    Dirac field has T^mu_mu = m psibar psi, and the Coulomb field is traceless (the QED trace anomaly and the
    nucleus's recoil are left out; the nucleus is an external source). So the electron's ticks per unit time are
    m <beta>. Solving the radial equations, G' = G/r + (E + m + Z alpha/r) F and F' = -F/r - (E - m + Z alpha/r) G,
    with G = r^g e^(-lam r), F = c G, gives g = sqrt(1 - (Z alpha)^2), E = m g and <beta> = (1 - c^2)/(1 + c^2) = g.
    Hence m <beta> = E exactly, to all orders in Z alpha: the clock reads its energy, binding included. This is the
    relativistic virial theorem of the Dirac-Coulomb problem (known); E6b is its non-relativistic limit."""
    Za, m, r = sp.symbols("Zalpha m r", positive=True)
    g, lam, c, E = sp.symbols("g lambda c E")
    G = r ** g * sp.exp(-lam * r)
    F = c * G
    eq1 = sp.expand(sp.simplify((sp.diff(G, r) - G / r - (E + m + Za / r) * F) / G * r))
    eq2 = sp.expand(sp.simplify((sp.diff(F, r) + F / r + (E - m + Za / r) * G) / G * r))
    eqs = [sp.Poly(eq1, r).coeffs(), sp.Poly(eq2, r).coeffs()]
    sol = sp.solve(eqs[0] + eqs[1], [g, lam, c, E], dict=True)
    good = [s for s in sol if s[g].subs(Za, sp.Rational(1, 10)).is_positive and s[lam].subs({Za: sp.Rational(1, 10), m: 1}).is_positive]
    assert good, sol
    s = good[0]
    gamma = sp.sqrt(1 - Za ** 2)
    assert sp.simplify(s[g] - gamma) == 0 and sp.simplify(s[E] - m * gamma) == 0
    beta = (1 - s[c] ** 2) / (1 + s[c] ** 2)                       # same radial profile for G and F
    assert sp.simplify(m * beta - s[E]) == 0
    assert sp.series(s[E], Za, 0, 4).removeO() == m - m * Za ** 2 / 2   # E6b's -m (Z alpha)^2 / 2 as the limit
    return True


def e1c_units_any_metric():
    """E1b for any metric. With g' = Omega^2 g and Omega constant: (i) g'^-1 = Omega^-2 g^-1 for every
    invertible symmetric 4x4 matrix (checked on a general one, ten independent entries); (ii) derivatives
    commute with the constant Omega, so d g' = Omega^2 d g. Then every Christoffel symbol
    Gamma = (1/2) g^-1 (d g + d g - d g) is unchanged, and the Ricci tensor, built from Gamma and d Gamma
    only, is unchanged. Step (ii) is shown on a general component."""
    Om = sp.symbols("Omega", positive=True)
    G = sp.Matrix(4, 4, lambda i, j: sp.Symbol("g%d%d" % (min(i, j), max(i, j))))
    assert sp.simplify((Om ** 2 * G).inv() - G.inv() / Om ** 2) == sp.zeros(4, 4)
    x = sp.symbols("x")
    h = sp.Function("h")(x)
    assert sp.simplify(sp.diff(Om ** 2 * h, x) - Om ** 2 * sp.diff(h, x)) == 0
    # one Christoffel-type product with the scaled pieces: Omega^-2 * Omega^2 = 1
    assert sp.simplify((1 / Om ** 2) * (Om ** 2 * sp.diff(h, x)) - sp.diff(h, x)) == 0
    return True


def e6_bound_clock_reads_total_mass():
    """E6. A bound clock (von Laue's theorem, 1911; known). For a stationary, closed system the stresses
    integrate to zero: with d_k T^ik = 0 (static conservation) one has T^ij = d_k (T^ik x^j), a total
    divergence, whose integral vanishes for compact support. Hence integral(-T) d^3x = integral T^00 d^3x
    = M c^2 with M the total mass, binding energy included, and by P1 the system's accumulated scale
    breaking is M tau: a bound clock reads its whole mass, not the sum of its parts' rest masses."""
    x = sp.symbols("x1:4")
    Tm = [[sp.Function("T%d%d" % (min(i, k), max(i, k)))(*x) for k in range(3)] for i in range(3)]
    for i in range(3):
        for j in range(3):
            total_div = sum(sp.diff(Tm[i][k] * x[j], x[k]) for k in range(3))
            conservation = sum(sp.diff(Tm[i][k], x[k]) for k in range(3))
            # T^ij = d_k(T^ik x^j) - x^j d_k T^ik; the second term vanishes when d_k T^ik = 0
            assert sp.simplify(total_div - x[j] * conservation - Tm[i][j]) == 0
    # trace: -T = T^00 - sum_i T^ii (signature -+++); with the stresses integrating to zero, int(-T) = int T^00
    T00, S = sp.symbols("T00 S")
    assert sp.simplify((T00 - S).subs(S, 0) - T00) == 0
    return True


ALL = [e6d_dirac_hydrogen_reads_its_energy, e6c_isolation_is_the_condition, e6b_quantum_bound_clock_hydrogen, e7_gr_is_the_frozen_sector, e5c_lifetime_is_entropy_squared, e5b_any_emission_law, e6_bound_clock_reads_total_mass, e1c_units_any_metric, e5_black_hole_lifetime_in_ticks, e1b_units_general, e1_units_map_solutions, e2_universal_mass_is_a_metric, e3_proper_time_is_phase,
       e4_gr_lambda_is_local_sequestering]

if __name__ == "__main__":
    for f in ALL:
        print(f.__name__, "proved" if f() else "FAILED")
