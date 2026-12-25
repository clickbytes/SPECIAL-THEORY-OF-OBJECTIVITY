"""Proposition QF (row N12 of docs/theory.md): a field whose coupling to v is quadratic can carry a percent-level shift of ln(v/Lambda_QCD)
at recombination through every bound of N5 at once (SIRA node M179; it corrects the generality of N8, flagged
in docs/theory.md on 2026-12-16 after SIRA R178).

Prediction written before computing (SIRA graph, M179, 2026-12-16 14:12): a window exists, narrower than one
decade in m, its lower edge set by the clock bound and its upper edge by onset after recombination; the energy
condition forces C >= 0.1; at the clock edge the drift is within a factor 3 of the N5 bound. Kill: no window
for any xi in [1, 3], or C needed below 0.1. The result is in QF5 and in the tests. The prediction was registered with the clock bound 8.4e-17 per year as input, and its score on that input
stays. Rescored on 2026-12-24 with the corrected 1.04e-16: the free field (xi = 1.5) window is 0.84 decades; the
sudden switch xi = 1 gives 1.02, so "narrower than one decade" no longer holds there (by 0.02, at dv = 1 percent
exactly); the union over xi is 1.5 decades, as before above one. Neither kill condition is met.

Model (imported, not new: the axi-Higgs model of Fung, Li, Liu, Luu, Qiu and Tye, arXiv:2102.11257, and Luu,
arXiv:2111.01347; their equations were read through a fetch agent, text level, SIRA R178). A light real field
phi couples to the Higgs vev through F = 1 + C phi^2 / M_Pl^2, so
        dv := delta ln v = C phi^2 / (2 M_Pl^2)                                        (Fung et al. Eq. 4.19)
and, with the theory's mapping (N1, two-origin model), ln(v/Lambda_QCD) shifts by dv (Lambda_QCD fixed). The
field is frozen at phi_ini until H(z_osc) = m / xi, then oscillates, phi = A cos(m t), with A proportional to
a^(-3/2) (Luu Eq. 23). xi is NOT a free parameter of this model: for the free field phi'' + 3 H phi' + m^2 phi = 0
the matter era has the exact solution phi = phi_ini sin(m t) / (m t), whose envelope phi_ini H / (m xi) with
H = 2/(3t) matches the switch with xi = 3/2 exactly (QF6; the full equation in flat LCDM gives 1.51 to 1.55 for
m = 3e-30 to 1e-28 eV, SIRA V185 F1). Fung et al. use 1.5 in their examples; their range 1 to 3 and Luu's 3 are
conventions for a sudden switch. The window is therefore the xi = 1.5 row; xi = 1 and 3 only bracket it (a switch
model, not the field's own equation).

QF1 What oscillates. dv = (C A^2 / 4 M^2)(1 + cos 2 m t): the time-varying part has half the frozen amplitude
    and frequency 2 m, so its drift amplitude today is  m * dv_frozen / (1 + z_osc)^3. (N8's Delta is the
    amplitude of the oscillating part; here that is dv_frozen / 2, and omega_0 = 2 m: the product is the same
    m * dv_frozen.) The non-oscillating half is a constant offset, which no clock sees.
QF2 The clock bound (N5, drift today, 2 sigma, Yb+ against Cs) allows, for a field frozen at recombination
    (z_osc <= z_rec),   dv_rec <= drift * (1 + z_osc)^3 / m.   Linear coupling (N7): drift * (1 + z_osc)^(3/2) / m.
    The power of (1 + z_osc) doubles; that is the whole difference.
QF3 The quasar bound (5.3e-6, z 2 to 4.2) is satisfied wherever QF2 is, by a margin of about 50 or more.
QF4 The energy of the field at onset, as a fraction of the matter density (constant afterwards, the field then
    dilutes as matter): x = xi^2 dv_rec / (3 C) in the matter era. With the bound x <= 3 percent (imported:
    Fung et al. Sec. 6, "x <~ (2.2 - 3.0) percent at 95 percent C.L. for m_a ~ 1e-30 - 1e-29 eV", from their refs
    [91, 92] on ultralight axions, NOT an axi-Higgs result: they write that it "could be relaxed in the axi-Higgs
    model"; the windows here run to 1e-28 eV, beyond the stated mass range; V185 F5) this needs
    C >= xi^2 dv_rec / 0.09: 0.11 for xi = 1, 0.25 for xi = 1.5, 1.0 for xi = 3 (dv_rec = 1 percent).
    Noted 2026-12-25: newer limits give about 0.85 percent, so C of 0.7 to 1.2, and free fall is computed;
    see proofs/quadratic_medium.py and the third note of row N12.
QF5 The window. For dv_rec = 1 percent, the masses allowed lie between m_lo(xi), where QF2 saturates, and
    m_hi(xi) = xi H(z_rec), where the onset reaches recombination. Computed below by `window`.
Not computed (stated as limits of this module): oscillation during recombination (m > xi H_rec: the CMB then
sees the average, at most half the envelope; the upper edge is soft: at the xi = 1 edge the exact field has
phi^2(z_rec) = 0.88 phi_ini^2, SIRA V185 F1); the phase today (the bound is on the envelope: conservative for
"does a window exist", but a trend bound b excludes only the phases with |sin 2 theta| > b/A, so closing the
window by a trend measurement needs b of order 0.08 A, V185 F7); the equivalence-principle and fifth-force
bounds of a field with this coupling: NOT computed, and an order-of-magnitude estimate by the independent
reviewer (V185 F4: universal charge 0.083, N2's bound, quasi-static, unverified Poisson factor 2) puts the
needed coupling about 3 to 6 times above N2's bound, uncertain by a factor of a few. So this module shows that
the window passes the clock and quasar bounds and the energy condition; it does NOT show that the field passes
every test (SIRA M187 is the node for the missing one). Big bang nucleosynthesis (dv_BBN = dv_rec when the
field is frozen; noted 2026-12-25: electron-positron annihilation moves the field, see the note at N12 in
docs/theory.md): see SIRA M180.

Prior art: all of QF1 to QF4 is the axi-Higgs analysis of Fung et al. (2021) and Luu (2022) restated in this
repository's N5 bounds; what is the repository's own is the general statement of QF2 (the exponent), that
N8's "needs decay" holds only for linear coupling, and the use of N5's bounds. Read levels as in the SIRA note.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import core_numbers as cn  # noqa: E402

HBAR_EV_S = 6.582119569e-16
YEAR_S = 3.15576e7
EV_PER_PER_YEAR = HBAR_EV_S / YEAR_S            # an angular frequency of 1 per year, in eV
OMEGA_L = 1.0 - cn.OMEGA_M - cn.OMEGA_R
X_MAX = 0.03                                    # Planck bound on the field's share of the matter (imported)


def drift_bound():
    """N5, drift today of ln(v/Lambda), 2 sigma, per year (1.04e-16)."""
    return cn.drift_bound()


def quasar_bound():
    return cn.to_delta(cn.QUASAR_MU)


def hubble_per_year(z):
    zp = 1.0 + z
    return cn.H0_PER_YEAR * math.sqrt(cn.OMEGA_M * zp ** 3 + cn.OMEGA_R * zp ** 4 + OMEGA_L)


def m_per_year(m_ev):
    return m_ev / EV_PER_PER_YEAR


def m_ev(per_year):
    return per_year * EV_PER_PER_YEAR


def onset_redshift(m_ev_, xi):
    """z with H(z) = m / xi, or None when m / xi < H0 (the field still rolls today)."""
    target = m_per_year(m_ev_) / xi
    if target <= hubble_per_year(0.0):
        return None
    lo, hi = 0.0, 1e8
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if hubble_per_year(mid) < target:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def max_shift_quadratic(m_ev_, xi, drift=None, exponent=3.0):
    """Largest frozen shift dv at recombination allowed by the drift bound, for onset at or after recombination
    (QF2); `exponent` 3 is the quadratic coupling, 1.5 the linear one (N7). None if the field oscillates
    already at recombination or never starts."""
    drift = drift_bound() if drift is None else drift
    z_osc = onset_redshift(m_ev_, xi)
    if z_osc is None or z_osc > cn.Z_REC:
        return None
    return drift * (1.0 + z_osc) ** exponent / m_per_year(m_ev_)


def m_upper_ev(xi):
    """Onset at recombination: the upper edge of the window (QF5)."""
    return m_ev(xi * hubble_per_year(cn.Z_REC))


def max_shift_at_upper_edge(xi, exponent=3.0):
    return max_shift_quadratic(m_upper_ev(xi) * (1 - 1e-9), xi, exponent=exponent)


def window(xi, dv=1e-2, drift=None):
    """(m_lo, m_hi) in eV for a recombination shift dv, or None if the clock bound closes it (QF5)."""
    hi = m_upper_ev(xi) * (1 - 1e-9)
    top = max_shift_quadratic(hi, xi, drift)
    if top is None or top < dv:
        return None
    lo_m, hi_m = 1e-33, hi
    for _ in range(200):
        mid = math.sqrt(lo_m * hi_m)
        d = max_shift_quadratic(mid, xi, drift)
        if d is None or d < dv:
            lo_m = mid
        else:
            hi_m = mid
    return math.sqrt(lo_m * hi_m), m_upper_ev(xi)


def quasar_amplitude(m_ev_, xi, dv, z_q=4.2):
    """Envelope of the frozen-normalised shift at the quasar epoch, dv ((1 + z_q) / (1 + z_osc))^3."""
    z_osc = onset_redshift(m_ev_, xi)
    return dv * ((1.0 + z_q) / (1.0 + z_osc)) ** 3


def energy_fraction(dv, xi, c):
    """x = xi^2 dv / (3 C), matter era (QF4)."""
    return xi ** 2 * dv / (3.0 * c)


def min_coupling(dv, xi, x_max=X_MAX):
    return xi ** 2 * dv / (3.0 * x_max)


def phi_ini_over_mpl(dv, c):
    """phi_ini / M_Pl = sqrt(2 dv / C) (reduced Planck mass)."""
    return math.sqrt(2.0 * dv / c)


# ---- propositions (each returns True) ------------------------------------------------------------------------

def qf2_exponent_is_the_difference():
    """For the same m and onset, the quadratic bound is the linear bound times (1 + z_osc)^(3/2)."""
    m, xi = 1e-29, 1.0
    z = onset_redshift(m, xi)
    quad = max_shift_quadratic(m, xi)
    lin = max_shift_quadratic(m, xi, exponent=1.5)
    return abs(quad / lin - (1 + z) ** 1.5) < 1e-9 * (1 + z) ** 1.5 and 1e-6 < lin < 4e-6 < 1e-2 < quad


def qf3_quasars_pass():
    """At the lower edge of the window the quasar-epoch envelope is below the quasar bound by a factor > 50."""
    for xi in (1.0, 2.0, 3.0):
        w = window(xi)
        if w is None or quasar_amplitude(w[0], xi, 1e-2) * 50.0 > quasar_bound():
            return False
    return True


def qf4_energy_needs_coupling_of_order_one():
    return abs(min_coupling(1e-2, 1.0) - 0.111) < 0.002 and abs(min_coupling(1e-2, 3.0) - 1.0) < 0.001


XI_FREE = 1.5      # the onset factor of the free field in the matter era (QF6)


def qf6_free_field_has_xi_three_halves():
    """Matter era, phi'' + (2/t) phi' + m^2 phi = 0 with phi -> phi_ini as t -> 0 has the exact solution
    phi = phi_ini sin(m t) / (m t). Check that it solves the equation and that its envelope phi_ini / (m t), with
    H = 2/(3t), equals the switch envelope phi_ini H / (m / xi) for xi = 3/2 only."""
    m, h = 1.0, 1e-4
    f = lambda t: math.sin(m * t) / (m * t)
    for t in (3.0, 10.0, 40.0):
        d1 = (f(t + h) - f(t - h)) / (2 * h)
        d2 = (f(t + h) - 2 * f(t) + f(t - h)) / h ** 2
        if abs(d2 + 2.0 / t * d1 + m * m * f(t)) > 1e-5:
            return False
    t = 50.0
    envelope = 1.0 / (m * t)
    hubble = 2.0 / (3.0 * t)
    switch = lambda xi: hubble * xi / m
    return abs(switch(1.5) - envelope) < 1e-12 and abs(switch(1.0) / envelope - 2.0 / 3.0) < 1e-12 and abs(switch(3.0) / envelope - 2.0) < 1e-12


def qf5_window_exists_for_small_xi():
    """A window exists for xi up to about 8.5 (top shift 0.085/xi), none for xi = 9."""
    return window(1.0) is not None and window(3.0) is not None and window(9.0) is None


ALL = [qf2_exponent_is_the_difference, qf3_quasars_pass, qf4_energy_needs_coupling_of_order_one,
       qf5_window_exists_for_small_xi, qf6_free_field_has_xi_three_halves]


if __name__ == "__main__":
    print("drift bound N5 = %.2e per year, quasar bound = %.2e" % (drift_bound(), quasar_bound()))
    print("H_rec = %.2e eV" % m_ev(hubble_per_year(cn.Z_REC)))
    print("xi | m_lo (eV) | m_hi (eV) | hi/lo | top shift at m_hi | z_osc(lo) | drift at lo / N5 bound | C_min | phi/M_Pl(C_min)")
    for xi in (1.0, XI_FREE, 2.0, 3.0, 5.0, 8.0):
        w = window(xi)
        if w is None:
            print("%.0f | none" % xi)
            continue
        lo, hi = w
        z = onset_redshift(lo, xi)
        drift_lo = m_per_year(lo) * 1e-2 / (1 + z) ** 3
        cmin = min_coupling(1e-2, xi)
        print("%.0f | %.2e | %.2e | %.1f | %.3f | %.0f | %.2f | %.2f | %.2f" % (
            xi, lo, hi, hi / lo, max_shift_at_upper_edge(xi), z, drift_lo / drift_bound(), cmin,
            phi_ini_over_mpl(1e-2, max(cmin, 1e-9))))
