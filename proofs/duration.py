"""Bridge 5: accumulated scale breaking particle by particle, for classical point matter (see postulate O2).

P1  A point particle of mass m on a worldline x(t) has T^{mu nu}(t, x) = m u^mu u^nu / u^0 delta^3(x - x(t))
    (c = 1, signature -+++). Its trace is -(m / gamma) delta^3, so integrated over space at fixed t it is
    -m dtau/dt, and over a slab of coordinate time it is
        integral of (-T) d^4x = m tau,
    the particle's proper time times its mass, i.e. hbar times its Compton phase. This holds for any
    motion, not only at rest: the pressure of moving matter lowers the trace exactly by time dilation.
P2  For a gas of N such particles the integrated trace is the sum of m_i tau_i: the total number of
    Compton ticks times h. It is independent of the coordinates (each tau_i is an invariant).
P3  For a massless particle the same construction gives zero for every trajectory: it adds nothing
    to the trace, in agreement with T1 and T3.
So for classical point matter each particle's accumulated scale breaking is its Compton phase. O2 itself
is worded for whole isolated bodies of bounded size (finite-time E6, docs/moving-calorimeter.md). With A1 (the hadron mass is the trace anomaly), the same holds with m the
full hadron mass. Not shown: fields in a quantum state (the trace then has the anomaly term at every
point, A3), and whether a clock built of bound matter reads the sum of its parts.
"""
import sympy as sp

t, m, w = sp.symbols("t m w", positive=True)


def _trace_density_integrated(vel, mass):
    """Space integral of the trace of a point particle with speed vel(t) (the delta integrates to one)."""
    gamma = 1 / sp.sqrt(1 - vel ** 2)
    eta = sp.diag(-1, 1)
    u = sp.Matrix([gamma, gamma * vel])                       # u^mu, 1+1 dimensions suffice
    T_up = mass * u * u.T / u[0]                              # T^{mu nu} after the space integral
    return sp.simplify(sum(eta[i, i] * T_up[i, i] for i in range(2)))


def p1_trace_is_proper_time():
    # an arbitrary smooth motion: v(t) = tanh(w t), uniform proper acceleration (hyperbolic motion)
    vel = sp.tanh(w * t)
    tr = _trace_density_integrated(vel, m)
    dtau_dt = sp.sqrt(1 - vel ** 2)
    assert sp.simplify(tr + m * dtau_dt) == 0
    t1 = sp.symbols("t_1", positive=True)
    tau = sp.integrate(dtau_dt, (t, 0, t1))
    assert sp.simplify(sp.integrate(-tr, (t, 0, t1)) - m * tau) == 0
    # and for constant speed, the familiar m t / gamma
    V = sp.symbols("V", positive=True)
    assert sp.simplify(_trace_density_integrated(V, m) + m * sp.sqrt(1 - V ** 2)) == 0
    return True


def p2_gas_counts_ticks():
    Vs = sp.symbols("V1:4", positive=True)
    ms = sp.symbols("m1:4", positive=True)
    t1 = sp.symbols("t_1", positive=True)
    total = sum(-_trace_density_integrated(V, mm) * t1 for V, mm in zip(Vs, ms))
    ticks = sum(mm * t1 * sp.sqrt(1 - V ** 2) for V, mm in zip(Vs, ms))
    assert sp.simplify(total - ticks) == 0
    return True


def p3_light_carries_no_duration():
    # massless limit at fixed energy E: m -> 0 with m gamma = E, speed -> 1
    E = sp.symbols("E", positive=True)
    mm = sp.symbols("mu", positive=True)
    V = sp.sqrt(1 - mm ** 2 / E ** 2)                        # gamma = E / mu
    tr = _trace_density_integrated(V, mm)
    assert sp.limit(tr, mm, 0) == 0
    return True


ALL = [p1_trace_is_proper_time, p2_gas_counts_ticks, p3_light_carries_no_duration]

if __name__ == "__main__":
    for f in ALL:
        print(f.__name__, "proved" if f() else "FAILED")
