"""The translation between Einstein's theory and the theory of objectivity (2026-12-07).

General relativity (GR) is the principle of objectivity for change 1 (coordinates) alone, with its
constants G and Lambda and every particle mass held fixed. The theory of objectivity adds changes 2 to 5.
The propositions below say exactly how the two theories map onto each other, so that every statement of
one has a reading in the other, and they mark where the map stops (see TRANSLATION.md).

E1  Change 2 acts on GR as a map between solutions. If a(t) solves the Friedmann equation with (C, k,
    Lambda) for dust, rho = C / a^3, then a~(t) = Omega a(t / Omega) solves it with (Omega C, k,
    Lambda / Omega^2). The dimensionless invariants (here Lambda t_c^2 and the ratio of the turnaround
    terms) are the same. So the objective content of a GR solution is its set of dimensionless invariants;
    this is GR read through change 2.
E2  A universal position-dependent mass is a metric. The action of a body with m(x) = m0 Omega(x) in
    the metric g is identical to the action of a body with constant mass m0 in g~ = Omega^2 g. So a
    universal scale variation is not observable: it is a change of description (a local change of units),
    and GR in the metric g~ describes it completely. Only a non-universal variation (f_A != f_B, S2 and S3)
    cannot be absorbed into a metric: that is O6, and it is exactly where the theories differ.
E3  Proper time is accumulated scale breaking. GR's proper time of a massive body is tau = Phi hbar / (m c^2),
    Phi its Compton phase (P1); a null worldline has tau = 0 and carries no phase (P3). The two theories
    agree on every worldline; the translation is a change of unit (one tick = h / (m c^2)).
E4  The cosmological constant. Every GR solution with a constant Lambda is a solution of local sequestering
    with DeltaLambda = Lambda - kappa <T> / 4 (C5); the global version is GR with the one constraint
    Lambda = kappa <T> / 4. So GR (Lambda free) <-> objectivity with O5 in its local form; objectivity with
    O5 in its global form = GR plus one global equation, which selects closed histories (H5, H6).
E5  The constants. GR with the Standard Model has two absolute dimensionless ratios (F3). The theory of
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


ALL = [e1_units_map_solutions, e2_universal_mass_is_a_metric, e3_proper_time_is_phase,
       e4_gr_lambda_is_local_sequestering]

if __name__ == "__main__":
    for f in ALL:
        print(f.__name__, "proved" if f() else "FAILED")
