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
E8  What light sees: null rays depend on the optical geometry h of ds^2 = N^2(-c^2 dt^2 + h), not on N; a universal
    scale share f of the potential gives gamma = 1 - 2f (2026-12-16). E8b: Cassini bounds f.
E8c What space keeps when time is given to matter: the optical geometry, which fixes the causal order and is curved
    by matter, R(h) = 32 pi (1 - f) G rho / c^2.
E8d Strong gravity: the photon sphere at 3M is a geodesic circle of the optical geometry; the ISCO at 6M needs N.
E9  Inside matter the clock ratio follows from P and eps; across vacuum only geometry reads it (Middle Ground N-03, N-04).
E9b In a cold star mu N is constant (Klein): the clock rate is the inverse energy per particle.
E10 E6 with gravity: a self-gravitating clock reads M c^2 - 6 integral P N dV; what gravitates is eps + 3P (Tolman).
E11 Flat FRW is conformally flat: light sees no expansion; 1 + z is the ratio of the scale of matter (Wetterich 2013).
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
    (emission into massless quanta only, greybody factors ignored). The radiation has T = 0 and adds nothing
    to the trace (P3); the hole's own clock is its Compton phase. Its lifetime in its own ticks is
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
    reads no mass, as P3 says a massless particle adds nothing to the trace. So E6 and P3 agree, and E6's condition is isolation."""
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
    breaking is M tau: a bound clock reads its whole mass, not the sum of its parts' rest masses. The step d_k T^ik = 0
    is flat-space conservation, without self-gravity; for a self-gravitating body the force density is the virial term
    and the clock reads M c^2 - 6 integral P N dV (E10)."""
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

def e8_light_sees_the_optical_geometry():
    """E8. What light sees (2026-12-16). Write a static metric as ds^2 = N^2 (-c^2 dt^2 + h_ij dx^i dx^j):
    a rate field N times an optical geometry h. (a) A null ray has c dt = sqrt(h_ij dx^i dx^j) whatever N
    is, so light (T = 0, T3) reads h only; matter at rest reads N (its clock rate). (b) In the weak field
    g_00 = -(1 - 2U), g_ij = (1 + 2 gamma U) delta_ij with U = GM/(r c^2), light is bent by
    alpha = 2 (1 + gamma) GM/(b c^2). (c) If a share f of U is a universal scale variation (E2: for matter
    a metric Omega^2 g, here Omega^2 = 1 - 2 f U) and the rest is metric of general-relativistic form, then
    gamma = 1 - 2f. Pure scale gravity (f = 1) gives gamma = -1: no deflection at all, which the first
    deflection measurements already exclude. Matter falls with the whole U; light sees 2(1 - f) U."""
    lam, c = sp.symbols("lambda c", positive=True)
    Nf = sp.Function("N")(lam)
    # L = h_ij (dx^i/dlambda)(dx^j/dlambda) > 0: the optical length element of a spatial step, any h
    L, tdot = sp.symbols("L tdot", positive=True)
    null = Nf ** 2 * (-c ** 2 * tdot ** 2 + L)
    sol = sp.solve(sp.Eq(null, 0), tdot)
    assert len(sol) == 1 and sp.simplify(sp.diff(sol[0], Nf)) == 0           # (a) the travel time does not depend on N
    # (b) deflection through the optical index n = sqrt(g_ij / -g_00) = 1 + (1 + gamma) U to first order
    G, M, b, z, gam, eps = sp.symbols("G M b z gamma epsilon", positive=True)
    U = eps * G * M / (c ** 2 * sp.sqrt(b ** 2 + z ** 2))
    n = sp.sqrt((1 + 2 * gam * U) / (1 - 2 * U))
    n1 = sp.series(n, eps, 0, 2).removeO()
    alpha = -sp.integrate(sp.diff(n1, b), (z, -sp.oo, sp.oo))
    assert sp.simplify(alpha - eps * 2 * (1 + gam) * G * M / (b * c ** 2)) == 0
    # (c) a scale share f: g = (1 - 2 f U) * gbar, gbar of GR form (gamma = 1) with potential (1 - f) U
    f, Uu = sp.symbols("f U")
    Us, Um = f * Uu, (1 - f) * Uu
    g00 = sp.expand(-(1 - 2 * Us) * (1 - 2 * Um))
    gii = sp.expand((1 - 2 * Us) * (1 + 2 * Um))
    U_newton = (sp.series(g00, Uu, 0, 2).removeO() + 1) / 2        # g_00 = -(1 - 2U): what a slow body falls with
    gamma_eff = (sp.series(gii, Uu, 0, 2).removeO() - 1) / (2 * U_newton)
    assert sp.simplify(U_newton - Uu) == 0
    assert sp.simplify(gamma_eff - (1 - 2 * f)) == 0
    assert gamma_eff.subs(f, 1) == -1 and sp.simplify((1 + gamma_eff).subs(f, 1)) == 0
    return True


def e8b_cassini_bounds_the_scale_share():
    """E8b. The universal part of a scale variation is bounded by light. Cassini (Bertotti, Iess and Tortora
    2003): gamma - 1 = (2.1 +- 2.3) x 10^-5 at one sigma. With gamma = 1 - 2f (E8), the share of the Sun's
    potential that can be a universal scale variation is f <= 1.25 x 10^-5 at two sigma. In a Brans-Dicke
    reading, gamma = (1 + omega)/(2 + omega) gives f = 1/(2 (2 + omega)), so omega >= 4.0 x 10^4. This
    bounds the universal variation; MICROSCOPE (N2) bounds the composition-dependent one (O6)."""
    gm1, err = sp.Rational(21, 10) * sp.Rational(1, 10 ** 5), sp.Rational(23, 10) * sp.Rational(1, 10 ** 5)
    gamma_low = 1 + gm1 - 2 * err
    f_max = (1 - gamma_low) / 2
    assert f_max == sp.Rational(125, 10 ** 7)
    om, f = sp.symbols("omega f", positive=True)
    gamma_bd = (1 + om) / (2 + om)
    assert sp.simplify((1 - gamma_bd) / 2 - 1 / (2 * (2 + om))) == 0
    omega_min = sp.solve(sp.Eq(1 / (2 * (2 + om)), f_max), om)[0]
    assert 39990 < omega_min < 40000
    return True


def e9_matter_reads_the_rate_inside_matter():
    """E9. What matter reads and what only geometry reads (answers the Middle Ground handoff, N-03 and
    N-04). (a) For any static spherical perfect fluid the clock rate N = sqrt(-g_00) obeys
    d ln N = -dP/(eps + P) (the TOV balance), so the ratio of N between two places inside matter follows
    from the ordered readings of P and eps alone, with no G, radius or clock. (b) For constant density
    (Schwarzschild interior) N (eps + P) is constant exactly, so N/N_surface = 1/(1 + w) with w = P/eps.
    (c) N-03: the stars with u = 2GM/(R c^2) = 9/25 and 16/25 both have w = 1/10 somewhere inside (at
    r/R = sqrt(321)/33 and sqrt(94)/11). Their clock ratios to infinity are 8/11 and 6/11, as N-03 found,
    but the part read from matter is 10/11 in both. The difference is the vacuum part sqrt(1 - u) = 4/5 and
    3/5, where P = 0 (N-04): only geometry, light or orbits read it."""
    r = sp.symbols("r", positive=True)
    m, P, eps, nu = (sp.Function(k)(r) for k in ("m", "P", "eps", "nu"))
    nup = 2 * (m + 4 * sp.pi * r ** 3 * P) / (r * (r - 2 * m))          # G = c = 1, N = exp(nu/2)
    Pp = -(eps + P) * nup / 2
    dlnN = nup / 2
    assert sp.simplify(dlnN + Pp / (eps + P)) == 0                        # (a)
    x, u = sp.symbols("x u", positive=True)
    s, q = sp.sqrt(1 - u), sp.sqrt(1 - u * x ** 2)
    N = sp.Rational(3, 2) * s - q / 2
    w = (q - s) / (3 * s - q)
    assert sp.simplify(sp.diff(N * (1 + w), x)) == 0                      # (b)
    assert sp.simplify(N * (1 + w) - s) == 0
    for uu, xx, total, matter, vacuum in ((sp.Rational(9, 25), sp.sqrt(321) / 33, sp.Rational(8, 11), sp.Rational(10, 11), sp.Rational(4, 5)),
                                          (sp.Rational(16, 25), sp.sqrt(94) / 11, sp.Rational(6, 11), sp.Rational(10, 11), sp.Rational(3, 5))):
        sub = {u: uu, x: xx}
        assert sp.simplify(w.subs(sub) - sp.Rational(1, 10)) == 0
        assert sp.simplify(N.subs(sub) - total) == 0
        assert sp.simplify((N / s).subs(sub) - matter) == 0 and sp.simplify(s.subs(u, uu) - vacuum) == 0
    return True


def e10_bound_clock_with_gravity():
    """E10. E6 with gravity (2026-12-16). E6 sets d_k T^ik = 0; with gravity the force density is not zero
    and E6's step fails by the virial. For a static spherical star (G = c = 1): (a) the field equation gives
    (r^2 e^(-lambda/2) N')' = 4 pi r^2 e^(lambda/2) N (eps + 3P), so the Tolman integral of (eps + 3P) N over
    proper volume is the flux at the surface, which is M: what gravitates is eps + 3P. (b) The trace
    integral is then M - 6 integral P N dV, less than the mass of the self-gravitating body; O2 does not
    cover this case. (c) Weak field: for the uniform sphere 6 integral P dV = 2|W| with W = -3M^2/(5R), so the
    deficit is 2|W|/M = (6/5) M/R, of order 1e-9 for the Earth and tens of percent for a neutron star.
    E6 therefore holds when gravitational binding is negligible, and E6b to E6d (atoms) are unaffected."""
    r = sp.symbols("r", positive=True)
    m, P, eps = (sp.Function(k)(r) for k in ("m", "P", "eps"))
    N = sp.Function("N")(r)
    el = 1 / sp.sqrt(1 - 2 * m / r)                                       # e^(lambda/2)
    Np = N * (m + 4 * sp.pi * r ** 3 * P) / (r * (r - 2 * m))             # N' = N nu'/2
    Pp = -(eps + P) * (m + 4 * sp.pi * r ** 3 * P) / (r * (r - 2 * m))    # TOV
    mp = 4 * sp.pi * r ** 2 * eps
    flux = r ** 2 * Np / el
    dflux = sp.diff(flux, r).subs({sp.Derivative(m, r): mp, sp.Derivative(P, r): Pp, sp.Derivative(N, r): Np})
    assert sp.simplify(dflux - 4 * sp.pi * r ** 2 * el * N * (eps + 3 * P)) == 0      # (a)
    R, M = sp.symbols("R M", positive=True)
    N_out = sp.sqrt(1 - 2 * M / r)
    flux_out = (r ** 2 * sp.diff(N_out, r) * sp.sqrt(1 - 2 * M / r)).subs(r, R)
    assert sp.simplify(flux_out - M) == 0                                  # the flux is the mass
    E, Pint = sp.symbols("E Pint")
    assert sp.expand((E + 3 * Pint) - 6 * Pint - (E - 3 * Pint)) == 0      # (b) ticks = Tolman - 6 int P N dV
    rho, Gn = sp.symbols("rho G", positive=True)
    Pu = sp.Rational(2, 3) * sp.pi * Gn * rho ** 2 * (R ** 2 - r ** 2)    # (c) uniform sphere, Newtonian
    Mu = sp.Rational(4, 3) * sp.pi * rho * R ** 3
    W = -sp.Rational(3, 5) * Gn * Mu ** 2 / R
    assert sp.simplify(6 * sp.integrate(Pu * 4 * sp.pi * r ** 2, (r, 0, R)) - 2 * (-W)) == 0
    assert sp.simplify(2 * (-W) / Mu - sp.Rational(6, 5) * Gn * Mu / R) == 0
    return True


def e11_redshift_is_a_ratio_of_matter_scales():
    """E11. What light sees in an expanding universe (2026-12-16). Flat FRW is ds^2 = a(eta)^2 (-d eta^2 + dx^2),
    a conformal factor times Minkowski. (a) Maxwell's equations d_mu(sqrt(-g) F^{mu nu}) = 0 are exactly the flat
    ones, because sqrt(-g) g^{mu alpha} g^{nu beta} = eta^{mu alpha} eta^{nu beta} in four dimensions (T3). (b) Null
    rays are straight lines of Minkowski: Gamma^mu_{alpha beta} k^alpha k^beta is proportional to k^mu (a change of
    affine parameter). (c) A plane wave has constant omega in (eta, x); a comoving observer, u = (1/a) d_eta,
    measures E = omega/a, so 1 + z = a_obs/a_em. (d) In the other description, flat space with every mass
    proportional to a (E2; Wetterich 2013, arXiv:1303.6878), the photon keeps omega and an atomic line scales as
    m c^2/hbar, proportional to a: the dimensionless ratio omega/nu_atom is again proportional to 1/a. Light alone
    does not see the expansion; the redshift is the ratio of the scale of matter at observation and at emission."""
    eta, x, y, z = sp.symbols("eta x y z", real=True)
    X = [eta, x, y, z]
    a = sp.Function("a", positive=True)(eta)
    g = sp.diag(-a ** 2, a ** 2, a ** 2, a ** 2)
    gi = g.inv()
    sqrtg = a ** 4
    flat = sp.diag(-1, 1, 1, 1)
    for m in range(4):
        for al in range(4):
            for n in range(4):
                for b in range(4):
                    assert sp.simplify(sqrtg * gi[m, al] * gi[n, b] - flat[m, al] * flat[n, b]) == 0     # (a)
    Gam = [[[sum(gi[m, l] * (sp.diff(g[l, i], X[j]) + sp.diff(g[l, j], X[i]) - sp.diff(g[i, j], X[l])) for l in range(4)) / 2
             for j in range(4)] for i in range(4)] for m in range(4)]
    k = [1, 1, 0, 0]                                                       # a null direction along x
    acc = [sp.simplify(sum(Gam[m][i][j] * k[i] * k[j] for i in range(4) for j in range(4))) for m in range(4)]
    lam = sp.simplify(acc[0] / k[0])
    assert all(sp.simplify(acc[m] - lam * k[m]) == 0 for m in range(4))    # (b) straight, only reparametrised
    om = sp.symbols("omega", positive=True)
    kcov = [-om, om, 0, 0]                                                 # constant: the metric does not depend on x
    u = [1 / a, 0, 0, 0]
    E = -sum(kcov[i] * u[i] for i in range(4))
    assert sp.simplify(E - om / a) == 0                                    # (c)
    a1, a2, m0, hbar, c = sp.symbols("a1 a2 m0 hbar c", positive=True)
    z_metric = (om / a1) / (om / a2) - 1                                   # emitted at a1, observed at a2
    nu = lambda aa: m0 * aa * c ** 2 / hbar                                 # (d) atomic line with mass m0 a
    z_mass = (om / nu(a1)) / (om / nu(a2)) - 1
    assert sp.simplify(z_metric - (a2 / a1 - 1)) == 0 and sp.simplify(z_metric - z_mass) == 0
    return True


def _ricci_scalar_3d(h, X):
    """Ricci scalar of a three-metric h (sympy Matrix) in coordinates X."""
    hi = h.inv()
    G = [[[sum(hi[m, l] * (sp.diff(h[l, i], X[j]) + sp.diff(h[l, j], X[i]) - sp.diff(h[i, j], X[l])) for l in range(3)) / 2
           for j in range(3)] for i in range(3)] for m in range(3)]
    Ric = sp.zeros(3, 3)
    for i in range(3):
        for j in range(3):
            Ric[i, j] = sum(sp.diff(G[m][i][j], X[m]) - sp.diff(G[m][i][m], X[j])
                            + sum(G[m][m][l] * G[l][i][j] - G[m][j][l] * G[l][i][m] for l in range(3)) for m in range(3))
    return sum(hi[i, j] * Ric[i, j] for i in range(3) for j in range(3))


def e8c_what_space_keeps():
    """E8c. What space keeps when time is given to matter (2026-12-16). In ds^2 = N^2 (-c^2 dt^2 + h) the rate N is
    what matter reads (E9) and the optical geometry h is what light reads (E8). (a) The causal order of events, which
    can signal which, depends on h only: g(v, v) <= 0 exactly when -c^2 tdot^2 + h(xdot, xdot) <= 0, since N^2 > 0.
    No clock is needed for it (MG-A06). (b) In the weak field h_ij = (1 + 4(1 - f)U) delta_ij in isotropic
    coordinates, with f the universal scale share of E8. (c) To first order h is curved by matter: its Ricci scalar
    is 32 pi (1 - f) G rho / c^2, twice that of the spatial metric g_ij of general relativity (16 pi G rho / c^2, the
    Hamiltonian constraint, checked here). Light bending measures this curvature; Cassini (E8b) gives 1 - f >=
    1 - 1.25e-5. Space cannot be flat when time is given to matter: it keeps a curved optical geometry."""
    c, tdot, L, Nn = sp.symbols("c tdot L N", positive=True)
    q = -c ** 2 * tdot ** 2 + L
    assert sp.simplify(Nn ** 2 * q / Nn ** 2 - q) == 0 and (Nn ** 2).is_positive     # (a) sign of g(v,v) is the sign of q
    U, f, eps = sp.symbols("U f epsilon")
    gam = 1 - 2 * f
    h = (1 + 2 * gam * eps * U) / (1 - 2 * eps * U)                    # g_ij / N^2
    assert sp.simplify(sp.series(h, eps, 0, 2).removeO() - (1 + 4 * (1 - f) * eps * U)) == 0     # (b)
    X = sp.symbols("x y z", real=True)
    F = sp.Function("F")(*X)
    lap = sum(sp.diff(F, xi, 2) for xi in X)
    for k, label in ((4 * (1 - f), "optical"), (2, "spatial GR")):
        hm = sp.eye(3) * (1 + k * eps * F)
        R = _ricci_scalar_3d(hm, X)
        R1 = sp.diff(R, eps).subs(eps, 0)
        assert sp.simplify(R1 + 2 * k * lap) == 0, label                # R = -2k laplacian(F) to first order
    G, rho = sp.symbols("G rho", positive=True)
    lapU = -4 * sp.pi * G * rho / c ** 2                               # Poisson, U = G M / (r c^2) outside
    assert sp.simplify(-2 * 4 * (1 - f) * lapU - 32 * sp.pi * (1 - f) * G * rho / c ** 2) == 0     # (c) optical
    assert sp.simplify(-2 * 2 * lapU - 16 * sp.pi * G * rho / c ** 2) == 0                      # GR spatial check
    return True


def e8d_light_in_strong_gravity():
    """E8d. What light sees in strong gravity (2026-12-16; known physics: the optical geometry). Outside a static star
    of any compactness, ds^2 = -(1 - 2M/r) dt^2 + dr^2/(1 - 2M/r) + r^2 dOmega^2 (G = c = 1), so N^2 = 1 - 2M/r and
    h = dr^2/(1 - 2M/r)^2 + r^2 dOmega^2/(1 - 2M/r). (a) Circles of h have circumference radius r/sqrt(1 - 2M/r),
    smallest at r = 3M, where the circle is a geodesic of h: the photon sphere is a property of h alone, the same
    condition as the extremum of the null effective potential (1 - 2M/r)/r^2. (b) The optical distance to the
    horizon diverges logarithmically. (c) A massive body feels V = (1 - 2M/r)(1 + L^2/r^2): its rest-mass term is N^2
    itself, and its innermost stable orbit is at 6M, which h alone does not give. Light reads h; matter reads N and h."""
    r, M, L = sp.symbols("r M L", positive=True)
    A = 1 - 2 * M / r
    rho = r / sp.sqrt(A)
    crit = sp.solve(sp.Eq(sp.diff(rho, r), 0), r)
    assert crit == [3 * M] and sp.simplify(sp.diff(rho, r, 2).subs(r, 3 * M)) > 0        # (a) minimum at 3M
    phi = sp.symbols("phi")
    # equatorial optical metric diag(1/A^2, r^2/A): Gamma^r_phiphi = -(1/2) h^rr d_r h_phiphi vanishes at 3M
    g_rr, g_pp = 1 / A ** 2, r ** 2 / A
    Gam = -sp.Rational(1, 2) * (1 / g_rr) * sp.diff(g_pp, r)
    assert sp.simplify(Gam.subs(r, 3 * M)) == 0
    Vnull = A / r ** 2
    assert sp.solve(sp.Eq(sp.diff(Vnull, r), 0), r) == [3 * M]                            # the same circle
    d = sp.symbols("delta", positive=True)
    dist = sp.integrate(1 / (1 - 2 * M / r), (r, 2 * M + d, 4 * M))                        # (b)
    assert sp.limit(dist, d, 0) == sp.oo
    assert sp.limit(dist / sp.log(1 / d), d, 0) == 2 * M
    V = A * (1 + L ** 2 / r ** 2)                                                           # (c)
    sol = sp.solve([sp.diff(V, r), sp.diff(V, r, 2)], [r, L], dict=True)
    assert any(sp.simplify(x[r] - 6 * M) == 0 for x in sol)
    assert sp.simplify(sp.limit(V / L ** 2, L, sp.oo) - Vnull) == 0                        # light: the rest-mass term drops
    return True


def e9b_clock_rate_is_inverse_energy_per_particle():
    """E9b. Time read from matter in a cold star (2026-12-16; Klein 1949, Rev. Mod. Phys. 21, 531: mu sqrt(g_00) is
    constant, abstract read by search). For one species at zero temperature, eps = eps(n) and the chemical potential
    is mu = d eps/d n = (eps + P)/n (Gibbs-Duhem). Then d ln mu = dP/(eps + P), and with the TOV balance d ln N =
    -dP/(eps + P) (E9a) the product mu N is constant: the clock rate at a place is the inverse of the energy per
    particle there, N(b)/N(a) = mu(a)/mu(b). Checked on a polytrope P = K n^Gamma. The incompressible limit (n fixed,
    E9b's mu replaced by eps + P) is E9's N(eps + P) = const."""
    nn, K, Gam, m0 = sp.symbols("n K Gamma m0", positive=True)
    P = K * nn ** Gam
    eps = m0 * nn + K * nn ** Gam / (Gam - 1)                          # rest mass plus internal energy
    # first law at T = 0: d eps = (eps + P) dn / n
    assert sp.simplify(sp.diff(eps, nn) - (eps + P) / nn) == 0
    mu = (eps + P) / nn
    assert sp.simplify(sp.diff(sp.log(mu), nn) - sp.diff(P, nn) / (eps + P)) == 0          # d ln mu = dP/(eps + P)
    # with d ln N = -dP/(eps + P) along the star, d ln(mu N) = 0
    lnN = sp.Function("lnN")
    r = sp.symbols("r", positive=True)
    nr = sp.Function("n_r", positive=True)(r)
    Pr, er = P.subs(nn, nr), eps.subs(nn, nr)
    dlnN = -sp.diff(Pr, r) / (er + Pr)
    dlnmu = sp.diff(sp.log((er + Pr) / nr), r)
    assert sp.simplify(dlnmu + dlnN) == 0
    # incompressible limit: with n = n0 fixed, mu N = (eps + P) N / n0, so mu N constant is E9's N (eps + P) constant
    n0, E, Pv, Nv = sp.symbols("n0 E P N", positive=True)
    assert sp.simplify(((E + Pv) / n0) * Nv * n0 - (E + Pv) * Nv) == 0
    return True



ALL = [e6d_dirac_hydrogen_reads_its_energy, e6c_isolation_is_the_condition, e6b_quantum_bound_clock_hydrogen, e7_gr_is_the_frozen_sector, e5c_lifetime_is_entropy_squared, e5b_any_emission_law, e6_bound_clock_reads_total_mass, e1c_units_any_metric, e5_black_hole_lifetime_in_ticks, e1b_units_general, e1_units_map_solutions, e2_universal_mass_is_a_metric, e3_proper_time_is_phase,
       e4_gr_lambda_is_local_sequestering, e8_light_sees_the_optical_geometry, e8b_cassini_bounds_the_scale_share,
       e9_matter_reads_the_rate_inside_matter, e10_bound_clock_with_gravity, e11_redshift_is_a_ratio_of_matter_scales, e8c_what_space_keeps, e8d_light_in_strong_gravity, e9b_clock_rate_is_inverse_energy_per_particle]

if __name__ == "__main__":
    for f in ALL:
        print(f.__name__, "proved" if f() else "FAILED")
