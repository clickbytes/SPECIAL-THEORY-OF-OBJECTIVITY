"""Draw the figures of the document from the proofs, into docs/figures/ (SVG for the web, PDF for LaTeX).

Usage: python tools/figures.py [--out docs/figures]

Every number plotted is computed here by the functions of proofs/, not typed in, so a figure cannot
disagree with the proposition it illustrates. The SVG files are committed so that GitHub shows them;
the release workflow draws them again before every build.
"""
import argparse
import itertools
import math
import os
import re
import sys
from collections import Counter, OrderedDict

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyBboxPatch  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "proofs"))

# Reference palette (dataviz skill, light mode): categorical slots in fixed order, text inks, recessive grid.
SERIES = ["#257de0", "#f47230", "#00b894"]
INK, INK2, GRID, SURFACE = "#191919", "#666666", "#e6e6e6", "#ffffff"
STATUS = {"proved": "#008a17", "bound": "#257de0", "postulate": "#f2a600", "open": "#ec4647"}

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 9, "text.color": INK, "axes.labelcolor": INK,
    "axes.edgecolor": INK2, "xtick.color": INK2, "ytick.color": INK2, "axes.grid": True,
    "grid.color": GRID, "grid.linewidth": 0.8, "axes.spines.top": False, "axes.spines.right": False,
    "lines.linewidth": 2, "svg.hashsalt": "objectivity", "svg.fonttype": "path",
    "figure.facecolor": SURFACE, "axes.facecolor": SURFACE,
})


def _save(fig, out, name):
    for ext in ("svg", "pdf"):
        fig.savefig(os.path.join(out, "%s.%s" % (name, ext)), bbox_inches="tight",
                    metadata={"Date": None} if ext == "svg" else {"CreationDate": None})
    plt.close(fig)


# --- 1. The correspondence as a graph -------------------------------------------------------------------------

def correspondence_map(out):
    fig, ax = plt.subplots(figsize=(8.6, 5.2))
    ax.set_xlim(0, 100), ax.set_ylim(0, 62), ax.axis("off")

    def box(x, y, w, h, text, edge=INK2, face=SURFACE, weight="normal", size=8.5):
        ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.4,rounding_size=1.2",
                                    linewidth=1.2, edgecolor=edge, facecolor=face))
        ax.text(x, y, text, ha="center", va="center", fontsize=size, weight=weight, color=INK, linespacing=1.25)

    def arrow(x0, y0, x1, y1, color=INK2, text=None, style="-|>"):
        ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                    arrowprops=dict(arrowstyle=style, color=color, lw=1.4, shrinkA=2, shrinkB=2))
        if text:
            ax.text((x0 + x1) / 2 + 1, (y0 + y1) / 2, text, fontsize=7.5, color=INK2, ha="left", va="center")

    box(50, 57, 70, 6, "Objective = unchanged under every admissible change of description", weight="bold")
    changes = ["1 coordinates", "2 units", "3 reference\nclock", "4 labelling of\na history", "5 renormalisation\nscale"]
    xs = [12, 31, 50, 69, 88]
    for x, c in zip(xs, changes):
        box(x, 43, 16, 7, c)
        arrow(x, 53.7, x, 46.8)
    box(22, 22, 34, 11, "General relativity\nchange 1 kept, 2 to 5 frozen:\nG, Λ and every mass ratio constant (E7)",
        edge=SERIES[0])
    box(77, 22, 40, 13, "Objectivity adds\nO6: a drift of v/Λ_QCD that depends\non composition (N2 to N11)\n"
        "O5: Λ = κ⟨T⟩/4 + ΔΛ, global or local", edge=SERIES[1])
    arrow(12, 39.3, 16, 27.7, color=SERIES[0], text="kept")
    for x in xs[1:]:
        arrow(x, 39.3, 30 if x < 60 else 34, 27.7, color=SERIES[0])
    ax.text(37, 33.5, "frozen", fontsize=7.5, color=INK2)
    arrow(40, 22, 56, 22, color=INK2, text=None, style="<|-|>")
    ax.text(48, 23.2, "correspondence\nE1 to E7", fontsize=7.5, color=INK2, ha="center", va="bottom")

    edges = [("singularities", "a bound (H11); a cutoff in one model (H12)", "bound"),
             ("Planck regime", "a postulate (O4)", "postulate"),
             ("quantum states of fields", "open", "open"),
             ("black-hole interiors", "open", "open")]
    ax.text(2, 9.5, "Where the correspondence stops:", fontsize=8.5, weight="bold", color=INK)
    for k, (what, how, status) in enumerate(edges):
        x = 2 + 53 * (k % 2)
        y = 5.5 - 4 * (k // 2)
        ax.add_patch(FancyBboxPatch((x, y - 1.1), 2.2, 2.2, boxstyle="round,pad=0,rounding_size=0.5",
                                    facecolor=STATUS[status], edgecolor="none"))
        ax.text(x + 3.5, y, "%s: %s" % (what, how), fontsize=7.8, va="center", color=INK)
    _save(fig, out, "correspondence-map")


# --- 2. The singular ends: H10 and H11 --------------------------------------------------------------------

def _residual_curves(potential, decades):
    import selfconsistency as S

    def halves(L):
        f, b = S._h10_half(L, 1, *potential["args"], **potential["kw"]), S._h10_half(L, -1, *potential["args"], **potential["kw"])
        return None if f is None or b is None else (f[0] + b[0], f[1] + b[1], f[2] + b[2])

    lo, hi = 0.9, 1.0                              # the recollapse edge, by bisection
    assert halves(lo) is not None and halves(hi) is None
    for _ in range(22):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if halves(mid) is not None else (lo, mid)
    edge = lo
    grid = [-4 + (edge - 1e-4 + 4) * (1 - (1 - t / 159) ** 2) for t in range(160)]    # denser near the edge
    data = [(L, halves(L)) for L in grid]
    roots = []
    for d in decades:
        dN = (d * math.log(10) - math.log(S._H10_RHO_NUM)) / 6
        g = [(L, (h[1] + h[2] * dN) / h[0] / 4 - L) for L, h in data]
        root = None
        for (L0, g0), (L1, g1) in zip(g, g[1:]):
            if g0 * g1 <= 0:
                root = L0 - g0 * (L1 - L0) / (g1 - g0)
                break
        roots.append(root)
    return edge, roots


def singular_ends(out):
    potentials = OrderedDict([
        ("m²φ²/2", {"args": (0.3, 0.05), "kw": {}}),
        ("λφ⁴/4", {"args": ((4 * 0.045) ** 0.25, 0.05), "kw": {"quartic": 1.0}}),
        ("V₀e^(−φ)", {"args": (0.0, 0.05), "kw": {"potential": (lambda p: 0.045 * math.exp(-p), lambda p: -0.045 * math.exp(-p))}}),
    ])
    decades = list(range(6, 241, 3))
    fig, ax = plt.subplots(figsize=(7.2, 3.9))
    ax.axhline(0, color=INK2, lw=0.8)
    edges = []
    for color, (name, pot) in zip(SERIES, potentials.items()):
        edge, roots = _residual_curves(pot, decades)
        pts = [(d, r) for d, r in zip(decades, roots) if r is not None]
        ax.plot([p[0] for p in pts], [p[1] for p in pts], color=color, label=name)
        ax.axhline(edge, color=color, lw=1, ls=(0, (4, 3)))
        edges.append(edge)
    ax.text(238, 1.12, "dashed: the recollapse edge of each potential (%s)" % ", ".join("%.3f" % e for e in edges),
            fontsize=7.5, color=INK2, ha="right", va="bottom")
    ax.axvline(120, color=INK2, lw=1, ls=":")
    ax.text(121, -3.3, "Planck cutoff\n(ρ_Pl/ρ_turn ≈ 10¹²⁰)", fontsize=7.5, color=INK2, va="bottom")
    ax.set_xlabel("cutoff: log₁₀(ρ_cut / ρ_turnaround)")
    ax.set_ylabel("self-consistent residual Λ\n(units of the turnaround curvature)")
    ax.set_xlim(0, 240), ax.set_ylim(-3.6, 1.5)
    ax.legend(title="potential", loc="lower right", frameon=False, fontsize=8, title_fontsize=8)
    ax.set_title("The residual Λ moves with the cutoff (H10) but never passes the recollapse edge (H11)",
                 fontsize=9, loc="left", color=INK)
    _save(fig, out, "singular-ends")


# --- 3. O6: what observations allow ----------------------------------------------------------------------

def o6_bounds(out):
    import core_numbers as cn
    rows = cn.n5_epochs()
    quasar = [r for r in rows if r[0].startswith("quasar")][0][2]
    cmb = [r for r in rows if r[0].startswith("CMB")][0][2]
    drift = [r for r in rows if "drift" in r[0]][0][2]
    free = cn.n7_max_shift(drift, cn.n7_h_rec())
    fig, ax = plt.subplots(figsize=(7.2, 3.9))
    ax.set_xscale("log"), ax.set_yscale("log")
    ax.fill_between([3.0, 5.2], [1e-9, 1e-9], [quasar, quasar], color=SERIES[0], alpha=0.18, lw=0)
    ax.plot([3.0, 5.2], [quasar, quasar], color=SERIES[0])
    ax.text(3.1, quasar * 1.6, "quasar H₂, z = 2 to 4.2\n< %.1f × 10⁻⁶ (3σ, N5)" % (quasar * 1e6), fontsize=7.5, color=INK)
    ax.plot([1101], [cmb], marker="o", ms=8, color=SERIES[1], mec=SURFACE, mew=2)
    ax.plot([1101, 1101], [1e-9, cmb], color=SERIES[1], lw=1)
    ax.text(1101 / 1.15, cmb * 1.7, "CMB + BAO\n< %.1f × 10⁻² (N5)" % (cmb * 100), fontsize=7.5, color=INK, ha="right")
    ax.plot([1, 1101], [free, free], color=SERIES[2], ls=(0, (5, 3)))
    ax.text(1.15, free / 3.2, "free field, linear coupling, oscillating since recombination: the shift is below %.1f × 10⁻⁶ (N7)" % (free * 1e6),
            fontsize=7.5, color=INK)
    ax.axhspan(1e-3, 3e-2, xmin=0.0, xmax=1.0, color=STATUS["postulate"], alpha=0.10, lw=0)
    ax.text(1.15, 1.35e-3, "percent level, linear long-range coupling, no screening: a decaying field\n"
            "is not enough (N9 to N11), since free fall toward the Sun excludes the coupling\n"
            "it needs (N4, N10). A quadratic coupling is not covered (N12).",
            fontsize=7.5, color=INK, linespacing=1.3)
    ax.set_xlim(1, 3000), ax.set_ylim(1e-9, 0.3)
    ax.set_xlabel("1 + z  (today on the left)")
    ax.set_ylabel("|Δ ln(v/Λ_QCD)| allowed since then")
    ax.set_title("O6: today the drift is below %.2f × 10⁻¹⁶ per year (N5); the ²²⁹Th clock's sensitivity is not established (N6)"
                 % (drift * 1e16), fontsize=8.5, loc="left", color=INK)
    _save(fig, out, "o6-bounds")


# --- 4. What kind of proof each group has ------------------------------------------------------------------

def proof_kinds(out):
    text = open(os.path.join(ROOT, "docs", "theory.md"), encoding="utf-8").read()
    rows = [(r.split("|")[1].strip(), r.split("|")[-2].strip()) for r in text.split("\n")
            if re.match(r"^\| [A-Z]\d+[a-z]? \|", r) and not r.startswith("| O")]

    def kind(k):
        k = k.lower()
        if "symbolic" in k and "numerical" in k:
            return "both"
        return "symbolic" if ("symbolic" in k or "identity" in k or "arithmetic" in k) else "numerical"

    order = ["S", "T", "P", "A", "F", "C", "G", "H", "E", "N", "D"]
    names = {"S": "S scale", "T": "T trace", "P": "P duration", "A": "A anomaly", "F": "F absolute", "C": "C closure",
             "G": "G synthesis", "H": "H histories", "E": "E correspondence", "N": "N numbers", "D": "D desert"}
    counts = {g: Counter(kind(k) for i, k in rows if i[0] == g) for g in order}
    kinds = ["symbolic", "numerical", "both"]
    fig, ax = plt.subplots(figsize=(7.2, 3.4))
    y = list(range(len(order)))[::-1]
    left = [0] * len(order)
    for color, k in zip(SERIES, kinds):
        vals = [counts[g][k] for g in order]
        ax.barh(y, vals, left=left, color=color, height=0.62, label=k, edgecolor=SURFACE, linewidth=2)
        left = [a + b for a, b in zip(left, vals)]
    for yy, total in zip(y, left):
        ax.text(total + 0.2, yy, str(total), va="center", fontsize=8, color=INK2)
    ax.set_yticks(y, [names[g] for g in order])
    ax.grid(axis="y", visible=False)
    ax.set_xlabel("propositions")
    ax.legend(frameon=False, ncol=3, loc="lower right", fontsize=8)
    ax.set_title("%d propositions, each a function that fails if the statement is false" % sum(left), fontsize=9,
                 loc="left", color=INK)
    _save(fig, out, "proof-kinds")


# --- 5. The space of theories: the cGh cube with objectivity's axis ------------------------------------------

CORNER_STYLE = {   # status -> (fill, edge, label)
    "known": ("#257de0", "#257de0", "established theory"),
    "here": ("#008a17", "#008a17", "worked out in this repository"),
    "open": ("#f2a600", "#f2a600", "open: not worked out"),
    "unknown": ("#ec4647", "#ec4647", "unknown: nobody has the theory"),
    "folds": (SURFACE, "#8a8a8a", "folds onto ε = 0 if gravity is the source (Model B)"),
}


def _project(k, gr, h, e):
    """Two cubes side by side: eps = 0 on the left, eps = 1 on the right; 1/c to the right, G up, hbar in depth."""
    return 6.0 * k + 3.0 * h + 13.5 * e, 6.0 * gr + 2.4 * h


def theory_space_hypercube(out):
    import theory_space as TS
    fig, ax = plt.subplots(figsize=(10.5, 5.6))
    ax.set_aspect("equal"), ax.axis("off")
    corners = TS.CORNERS
    for a, b in itertools.combinations(corners, 2):          # the edges of each cube
        diff = [i for i in range(4) if a[i] != b[i]]
        if len(diff) == 1 and diff[0] != 3:
            (x0, y0), (x1, y1) = _project(*a), _project(*b)
            ax.plot([x0, x1], [y0, y1], color="#c8c8c8", lw=1.0, zorder=1)
    for key in corners:                                       # the eps edges, drawn faintly for the G = 1 corners
        if key[3] == 0 and key[1] == 1 and key[2] == 0 and key[0] == 0:
            (x0, y0), (x1, y1) = _project(*key), _project(*key[:3], 1)
            ax.plot([x0, x1], [y0, y1], color="#dcdcdc", lw=1.0, ls=(0, (3, 3)), zorder=1)
    ladder = [(0, 0, 0, 0), (1, 0, 0, 0), (1, 1, 0, 0), (1, 1, 0, 1)]
    for a, b in zip(ladder, ladder[1:]):
        (x0, y0), (x1, y1) = _project(*a), _project(*b)
        curve = "arc3,rad=-0.28" if a[3] != b[3] else "arc3,rad=0"
        ax.annotate("", xy=(x1, y1), xytext=(x0, y0), zorder=3,
                    arrowprops=dict(arrowstyle="-|>", color=INK, lw=2.2, shrinkA=7, shrinkB=7, connectionstyle=curve))
    (x0, y0), (x1, y1) = _project(1, 0, 1, 0), _project(1, 1, 1, 0)      # the desert: QFT -> quantum gravity (L6)
    ax.plot([x0, x1], [y0, y1], color=SERIES[1], lw=4, alpha=0.55, zorder=2, solid_capstyle="round")
    ax.text(x0 + 0.35, 5.2, "the desert\n173 GeV → M_Pl\n(SEED, DESSERT;\nO4 at its top; L6)",
            fontsize=7.0, color=INK, ha="left", va="center")
    for key, (name, status) in corners.items():
        x, y = _project(*key)
        fill, edge, _ = CORNER_STYLE[status]
        ax.scatter([x], [y], s=95, c=fill, edgecolors=edge, linewidths=1.8, zorder=4)
        up = key[1] == 1
        ax.text(x, y + (0.42 if up else -0.42), name, fontsize=7.4, ha="center", va="bottom" if up else "top",
                color=INK, zorder=5, weight="bold" if name == "objectivity" else "normal")
    ax.text(4.5, -2.0, "ε = 0: the cGh cube\n(every scale ratio a constant)", fontsize=8.2, color=INK2, ha="center", va="top")
    ax.text(18.0, -2.0, "ε ≠ 0: the scale ratios vary\n(objectivity's axis)", fontsize=8.2, color=INK2, ha="center", va="top")
    ax.annotate("", xy=(12.6, 2.6), xytext=(10.4, 2.6), arrowprops=dict(arrowstyle="-|>", color=INK2, lw=1.4))
    ax.text(11.5, 2.85, "ε", fontsize=10, color=INK2, ha="center", va="bottom")
    ox, oy = -4.4, 0.6
    for (dx, dy), lab in [((1.8, 0), "1/c"), ((0, 1.8), "G"), ((1.0, 0.8), "ħ")]:
        ax.annotate("", xy=(ox + dx, oy + dy), xytext=(ox, oy), arrowprops=dict(arrowstyle="-|>", color=INK2, lw=1.2))
        ax.text(ox + dx * 1.2, oy + dy * 1.2, lab, fontsize=9, color=INK2, ha="center", va="center")
    handles = [plt.Line2D([], [], marker="o", ls="", markersize=8, markerfacecolor=f, markeredgecolor=e, markeredgewidth=1.6,
                          label=lab) for f, e, lab in CORNER_STYLE.values()]
    handles.append(plt.Line2D([], [], color=INK, lw=2.2, label="the ladder: Newton → SR → GR → objectivity"))
    ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, 1.08), ncol=3, frameon=False, fontsize=7.6)
    ax.set_xlim(-5.0, 25.5), ax.set_ylim(-3.2, 10.6)
    _save(fig, out, "theory-space")


def theory_space_limits(out):
    import theory_space as TS
    faces = [("1/c", "G"), ("1/c", "eps"), ("G", "eps")]
    models = ["A", "A'", "B"]
    model_names = {"A": "A: free field,\nper length", "A'": "A′: free field,\nper unit c⁻²",
                   "B": "B: sourced\nby gravity"}
    ok = [[TS.limits_commute(m, f) for m in models] for f in faces]
    ratio, da = TS.model_observables("B")
    corners = [("objectivity", {}), ("Newtonian objectivity\n(c → ∞)", {TS.kappa: 0}),
               ("no gravity\n(G → 0)", {TS.G: 0}), ("ε → 0\n(general relativity)", {TS.eps: 0})]

    def survives(expr, subs, neutral):
        for s, val in subs.items():
            expr = TS.sp.limit(expr, s, val)
        return TS.sp.simplify(expr - neutral) != 0

    seen = [[survives(ratio, s, 1), survives(da, s, 0)] for _, s in corners]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.4, 3.5), gridspec_kw={"width_ratios": [1.15, 1]})
    for ax in (a1, a2):
        ax.grid(False), ax.set_xticks([]), ax.set_yticks([])
        for s in ax.spines.values():
            s.set_visible(False)
    good, bad = STATUS["proved"], STATUS["open"]
    for i, f in enumerate(faces):
        for j, m in enumerate(models):
            c = good if ok[i][j] else bad
            a1.add_patch(FancyBboxPatch((j + 0.06, -i - 0.94), 0.88, 0.88, boxstyle="round,pad=0,rounding_size=0.08",
                                        facecolor=c, alpha=0.18, edgecolor=c, lw=1.4))
            a1.text(j + 0.5, -i - 0.5, "agree" if ok[i][j] else "disagree\nor diverge", ha="center", va="center",
                    fontsize=8, color=INK)
        a1.text(-0.08, -i - 0.5, "face (%s, %s)" % (f[0], f[1].replace("eps", "ε")), ha="right", va="center", fontsize=8.2)
    for j, m in enumerate(models):
        a1.text(j + 0.5, 0.12, model_names[m], ha="center", va="bottom", fontsize=7.8)
    a1.set_xlim(-1.6, 3.05), a1.set_ylim(-3.1, 1.0)
    a1.set_title("Do the two orders of the limits agree? (L3, L4)", fontsize=9, loc="left")
    for i, (name, _) in enumerate(corners):
        for j, obs in enumerate(["clocks of A and B\ndisagree", "A and B fall\ndifferently"]):
            c = good if seen[i][j] else "#8a8a8a"
            a2.add_patch(FancyBboxPatch((j + 0.06, -i - 0.94), 0.88, 0.88, boxstyle="round,pad=0,rounding_size=0.08",
                                        facecolor=c, alpha=0.18 if seen[i][j] else 0.08, edgecolor=c, lw=1.4))
            a2.text(j + 0.5, -i - 0.5, "yes" if seen[i][j] else "no", ha="center", va="center", fontsize=8.5, color=INK)
            if i == 0:
                a2.text(j + 0.5, 0.12, obs, ha="center", va="bottom", fontsize=7.8)
        a2.text(-0.08, -i - 0.5, name, ha="right", va="center", fontsize=8)
    a2.set_xlim(-1.35, 2.05), a2.set_ylim(-4.1, 1.0)
    a2.set_title("What each corner sees, Model B (L4)", fontsize=9, loc="left")
    fig.tight_layout()
    _save(fig, out, "theory-space-limits")


def _lambda_flow(m_t, steps=800, m_rho=None, jump=0.0):
    """lambda(mu) from M_t to M_Pl with SEED's three-loop Standard Model flow (archive/handover/seed_lambda), the same
    integrator as its decode(), recording every step."""
    sys.path.insert(0, os.path.join(ROOT, "archive", "handover", "seed_lambda"))
    import numpy as np
    import seed_lambda as SL
    inp = SL.Inputs(m_t=m_t)
    z = np.concatenate([SL.match_at_mt(inp.m_t, inp.M_h, inp.alpha_s, inp.M_W), [0.0, inp.lambda_S, 0.0]])
    t0, t1 = 2 * math.log(inp.m_t), 2 * math.log(SL.M_PL_GEV)
    tS = tN = 2 * math.log(1e40)
    h = (t1 - t0) / steps
    t, mus, lams = t0, [inp.m_t], [z[4]]
    jumped = m_rho is None
    for _ in range(steps):
        if not jumped and t >= 2 * math.log(m_rho):
            z[4] += jump
            jumped = True
            mus.append(math.exp(t / 2)), lams.append(z[4])
        k1 = SL.beta_full(z, t, tS, tN)
        k2 = SL.beta_full(z + h / 2 * k1, t + h / 2, tS, tN)
        k3 = SL.beta_full(z + h / 2 * k2, t + h / 2, tS, tN)
        k4 = SL.beta_full(z + h * k3, t + h, tS, tN)
        z = z + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        t += h
        mus.append(math.exp(t / 2)), lams.append(z[4])
    return mus, lams, SL.M_PL_GEV


def theory_space_flow(out):
    import desert
    _, _, lam_now = desert.d3_foundation_standard_model()
    fig, ax = plt.subplots(figsize=(8.4, 4.0))
    ax.set_xscale("log")
    ax.axhline(0, color=INK2, lw=0.8)
    for color, m_t, lab in [(SERIES[0], 172.57, "measured top, m_t = 172.57 GeV: λ(M_Pl) = %.4f (D3)" % lam_now),
                            (SERIES[2], 170.97, "m_t = 170.97 GeV: λ(M_Pl) = 0, the foundation F1 (D3)")]:
        mus, lams, mpl = _lambda_flow(m_t)
        ax.plot(mus, lams, color=color, label=lab)
    import theory_space as TS
    delta, beta_f1 = TS._f1_jump(172.57, 1e9)
    mus, lams, _ = _lambda_flow(172.57, m_rho=1e9, jump=delta)
    ax.plot(mus, lams, color=SERIES[1], lw=1.6, ls=(0, (5, 2)),
            label="measured top + a boson with a vacuum value at 10⁹ GeV, jump %.4f:\nF1 met, β_λ(M_Pl) = +%.1f·10⁻⁵ ≠ 0, F2 missed (L7, DESSERT P10)"
            % (delta, beta_f1 * 1e5))
    ax.axvspan(1e8, 4e10, ymin=0.0, ymax=0.2, color=SERIES[1], alpha=0.10, lw=0)
    ax.text(2e9, -0.019, "jump window: 10⁸ GeV to Λ_I = 4·10¹⁰ GeV", fontsize=6.8, color=INK, ha="center", va="center")
    ax.axhspan(-0.0019, 0.0019, xmin=0.93, xmax=1.0, color=STATUS["postulate"], alpha=0.25, lw=0)
    ax.annotate("DESSERT's budget for an empty\ndesert at M_Pl: |D| < 0.0019", xy=(mpl, 0.0019), xytext=(1e16, 0.03),
                fontsize=7.4, color=INK, ha="center", arrowprops=dict(arrowstyle="-", color=INK2, lw=0.8))
    for x, lab in [(0.2, "Λ_QCD"), (246.22, "v"), (mpl, "M_Pl")]:
        ax.axvline(x, color=INK2, lw=0.8, ls=":")
        ax.text(x, 0.158, lab, fontsize=8, color=INK2, ha="center", va="bottom")
    ax.annotate("", xy=(246.22, 0.05), xytext=(0.2, 0.05), arrowprops=dict(arrowstyle="<|-|>", color=SERIES[1], lw=1.4))
    ax.text(7.0, 0.054, "O6: the ratio v/Λ_QCD,\nobjectivity's axis ε", fontsize=7.4, color=INK, ha="center", va="bottom")
    ax.annotate("", xy=(mpl, -0.0365), xytext=(246.22, -0.0365), arrowprops=dict(arrowstyle="<|-|>", color=SERIES[1], lw=1.4))
    ax.text(3e10, -0.0345, "the desert: 16.7 decades (L6), the edge QFT → quantum gravity; SEED runs it, DESSERT meters it",
            fontsize=7.4, color=INK, ha="center", va="bottom")
    ax.set_xlim(0.08, 1e20), ax.set_ylim(-0.042, 0.172)
    ax.set_xlabel("renormalisation scale μ (GeV): change 5, the coordinate missing from the cube")
    ax.set_ylabel("Higgs self-coupling λ(μ)")
    ax.legend(loc="upper right", frameon=False, fontsize=7.6, bbox_to_anchor=(1.0, 0.9))
    ax.set_title("Inside the quantum corners: the flow in μ (SEED's three-loop Standard Model)", fontsize=9, loc="left")
    _save(fig, out, "theory-space-flow")


def _fold(k, gr, h, e):
    """Model B's shape: the cGh cube, with objectivity's layer eps built only on the face G = 1."""
    return 6.0 * k + 3.0 * h + 3.4 * e, 6.0 * gr + 2.4 * h + 5.0 * e


def theory_space_shape(out):
    import theory_space as TS
    fig, ax = plt.subplots(figsize=(9.6, 7.6))
    ax.set_aspect("equal"), ax.axis("off")
    live = {k: v for k, v in TS.CORNERS.items() if v[1] != "folds"}
    for a, b in itertools.combinations(live, 2):
        diff = [i for i in range(4) if a[i] != b[i]]
        if len(diff) == 1 and (a, b) not in [((1, 0, 1, 0), (1, 1, 1, 0))]:
            (x0, y0), (x1, y1) = _fold(*a), _fold(*b)
            dashed = diff[0] == 3
            ax.plot([x0, x1], [y0, y1], color="#c8c8c8", lw=1.0, zorder=1, ls=(0, (3, 3)) if dashed else "-")
    # the region nobody has a theory for: the corners with both hbar and G
    poly = [_fold(1, 1, 1, 0), _fold(1, 1, 1, 1), _fold(0, 1, 1, 1), _fold(0, 1, 1, 0)]
    ax.add_patch(plt.Polygon(poly, closed=True, facecolor=STATUS["open"], alpha=0.07, edgecolor="none", zorder=0))
    # the ladder
    ladder = [(0, 0, 0, 0), (1, 0, 0, 0), (1, 1, 0, 0), (1, 1, 0, 1)]
    for a, b in zip(ladder, ladder[1:]):
        (x0, y0), (x1, y1) = _fold(*a), _fold(*b)
        ax.annotate("", xy=(x1, y1), xytext=(x0, y0), zorder=3,
                    arrowprops=dict(arrowstyle="-|>", color=INK, lw=2.2, shrinkA=7, shrinkB=7))
    # the desert: the edge QFT -> quantum gravity drawn as a ruler in log mu (L6, L7)
    (x0, y0), (x1, y1) = _fold(1, 0, 1, 0), _fold(1, 1, 1, 0)
    ax.plot([x0, x1], [y0, y1], color=SERIES[1], lw=5, alpha=0.55, zorder=2, solid_capstyle="round")
    v, mpl = 246.22, 1.22e19
    frac = lambda mu: math.log(mu / v) / math.log(mpl / v)
    y8, yI = y0 + frac(1e8) * (y1 - y0), y0 + frac(4e10) * (y1 - y0)
    ax.plot([x0, x0], [y8, yI], color=SERIES[1], lw=9, alpha=0.35, zorder=2, solid_capstyle="butt")
    for mu, lab in [(1e3, "1 TeV"), (1e8, "10⁸ GeV"), (4e10, "Λ_I = 4·10¹⁰ GeV"), (1e16, "10¹⁶ GeV")]:
        y = y0 + frac(mu) * (y1 - y0)
        ax.plot([x0 - 0.15, x0 + 0.15], [y, y], color=INK2, lw=0.8, zorder=3)
        ax.text(x0 + 0.3, y, lab, fontsize=6.6, color=INK2, ha="left", va="center")
    ax.text(x0 + 3.1, (y8 + yI) / 2, "SMASH window:\nF1 met by a jump\nof 0.0112 to 0.0116", fontsize=6.8, color=INK,
            ha="left", va="center")
    ax.text(x0 + 3.1, y0 + 1.0, "singlet with a vacuum value:\nF1 met at any mass\n1 TeV to M_Pl", fontsize=6.8, color=INK,
            ha="left", va="center")
    ax.text(x0 + 0.3, y1 + 0.95, "O4 at M_Pl: F1 reachable (bosons), F2 missed by\nevery single resident studied, +7·10⁻⁵ (L7)",
            fontsize=7.0, color=INK, ha="left", va="bottom")
    ax.text(x0 + 0.3, y0 - 0.75, "O6 below v: the ratio v/Λ_QCD\n(objectivity's ε, at the foot of μ)", fontsize=7.0,
            color=INK, ha="left", va="top")
    # the corners
    places = {(0, 0, 0, 0): "below", (1, 0, 0, 0): "below", (0, 1, 0, 0): "left", (1, 1, 0, 0): "right",
              (0, 0, 1, 0): "left", (1, 0, 1, 0): "below-right", (0, 1, 1, 0): "left", (1, 1, 1, 0): "left",
              (0, 1, 0, 1): "left", (1, 1, 0, 1): "right", (0, 1, 1, 1): "above", (1, 1, 1, 1): "above"}
    for key, (name, status) in live.items():
        x, y = _fold(*key)
        fill, edge, _ = CORNER_STYLE[status]
        ax.scatter([x], [y], s=95, c=fill, edgecolors=edge, linewidths=1.8, zorder=4)
        p = places[key]
        dx, dy, ha, va = {"below": (0, -0.42, "center", "top"), "above": (0, 0.42, "center", "bottom"),
                          "left": (-0.38, 0, "right", "center"), "right": (0.38, 0, "left", "center"),
                          "below-right": (0.3, -0.38, "left", "top")}[p]
        if key == (1, 0, 1, 0):
            continue
        ax.text(x + dx, y + dy, name, fontsize=7.6, ha=ha, va=va, color=INK, zorder=5,
                weight="bold" if name == "objectivity" else "normal")
    xq, yq = _fold(1, 0, 1, 0)
    ax.text(xq - 0.38, yq, "quantum field theory", fontsize=7.6, ha="right", va="center", color=INK)
    ox, oy = -6.6, 0.2
    for (dx, dy), lab in [((1.8, 0), "1/c"), ((0, 1.8), "G"), ((1.0, 0.8), "ħ"), ((1.13, 1.66), "ε (only where G ≠ 0)")]:
        ax.annotate("", xy=(ox + dx, oy + dy), xytext=(ox, oy), arrowprops=dict(arrowstyle="-|>", color=INK2, lw=1.2))
        ax.text(ox + dx * 1.18, oy + dy * 1.18, lab, fontsize=8, color=INK2, ha="left" if "ε" in lab else "center",
                va="center")
    handles = [plt.Line2D([], [], marker="o", ls="", markersize=8, markerfacecolor=f, markeredgecolor=e, markeredgewidth=1.6,
                          label=lab) for st, (f, e, lab) in CORNER_STYLE.items() if st != "folds"]
    handles.append(plt.Line2D([], [], color=INK, lw=2.2, label="the ladder: Newton → SR → GR → objectivity"))
    handles.append(plt.Line2D([], [], color=SERIES[1], lw=5, alpha=0.55, label="the desert: the edge QFT → quantum gravity as a scale μ, 16.7 decades"))
    handles.append(plt.Rectangle((0, 0), 1, 1, facecolor=STATUS["open"], alpha=0.15, label="ħ and G together: every open question lies here"))
    ax.legend(handles=handles, loc="upper left", bbox_to_anchor=(-0.01, 1.0), frameon=False, fontsize=7.4)
    ax.set_xlim(-7.2, 17.6), ax.set_ylim(-2.2, 15.6)
    _save(fig, out, "theory-space-shape")


def theory_space_time(out):
    """Time across the ladder (L9): the fractional rate difference of two clocks at the Earth's surface, by level."""
    import core_numbers as C
    c = 299792458.0
    rows = [("Newton", None), ("special relativity\n(v²/2c², equator)", 465.1 ** 2 / (2 * c ** 2)),
            ("general relativity\n(U at the Earth's surface)", C.U_EARTH_SURFACE),
            ("objectivity, Model B\n(bound on ln(v/Λ) shift)", C.n3_spatial()[0])]
    fig, ax = plt.subplots(figsize=(8.4, 3.9))
    ax.set_xscale("log")
    for i, (name, val) in enumerate(rows):
        y = len(rows) - 1 - i
        if val is None:
            ax.text(1.6e-24, y, "0 (absolute time)", fontsize=8, va="center", color=INK)
            ax.scatter([1.2e-24], [y], s=40, marker="|", color=INK2)
        else:
            color = SERIES[0] if i < 3 else SERIES[1]
            ax.barh(y, val, left=1e-24, height=0.5, color=color, alpha=0.85)
            ax.text(val * 1.6, y, "%.1e" % val, fontsize=8, va="center", color=INK)
        ax.text(0.8e-24, y, name, fontsize=8, ha="right", va="center", color=INK)
    ax.axvline(1e-18, color=INK2, lw=1.0, ls=(0, (4, 3)))
    ax.text(1.4e-18, -1.0, "best clocks today, 10⁻¹⁸", fontsize=7.6, color=INK2, ha="left", va="center")
    ax.annotate("", xy=(C.n3_spatial()[0], -0.5), xytext=(1e-18, -0.5), arrowprops=dict(arrowstyle="<|-|>", color=INK2, lw=1.0))
    ax.text(5e-20, -0.72, "three orders under the clocks", fontsize=7.4, color=INK2, ha="center")
    ax.set_xlim(1e-24, 1e-7), ax.set_ylim(-1.3, 3.6)
    ax.set_yticks([])
    ax.set_xlabel("fractional rate difference of two clocks (objectivity: upper bound)")
    ax.set_title("Time across the ladder, measured (L9)", fontsize=9, loc="left")
    _save(fig, out, "theory-space-time")


def hypothesis_map(out):
    """The postulates O1 to O6 as a graph, coloured by standing, with what tests or refutes them."""
    fig, ax = plt.subplots(figsize=(9.8, 5.6))
    ax.axis("off"), ax.set_xlim(0, 12.6), ax.set_ylim(-0.2, 7)
    nodes = {
        "rule": (1.6, 3.5, "selection rule\nno absolute structure\nexcept the causal class", "postulate"),
        "O1": (4.7, 6.0, "O1  two invariant\nstructures", "proved"),
        "O2": (4.7, 4.7, "O2  time is broken\nscale (finite-time E6)", "proved"),
        "O3": (4.7, 3.4, "O3  two origins\nof mass (A1, A2)", "proved"),
        "O4": (4.7, 1.3, "O4  Higgs foundation\nF1 and F2", "postulate"),
        "O6": (8.0, 4.0, "O6  observable only\nwhere kinds differ\n(S1 to S4, L4, L8)", "proved"),
        "O5": (8.0, 1.9, "O5  closure\nΛ = κ⟨T⟩/4 + ΔΛ", "postulate"),
        "T6": (11.3, 5.4, "free fall (MICROSCOPE):\n4·10⁵ tighter than\nclocks (L9)", "bound"),
        "T5": (11.3, 3.7, "percent shift since\nrecombination, linear\nfree field: ruled out\n(N7, N8; see N12)", "bound"),
        "T4": (11.3, 1.9, "dark energy still constant\nat the turnaround\nwould refute global O5", "open"),
        "D": (8.0, 0.3, "one resident: F1 yes, F2 no;\ntwo: y_N = 0.27 (L7, L11)", "bound"),
    }
    for key, (x, y, text, status) in nodes.items():
        c = STATUS[status]
        ax.add_patch(FancyBboxPatch((x - 1.3, y - 0.5), 2.6, 1.0, boxstyle="round,pad=0.02,rounding_size=0.12",
                                    facecolor=c, alpha=0.14, edgecolor=c, lw=1.6))
        ax.text(x, y, text, fontsize=7.4, ha="center", va="center", color=INK)
    edges = [("rule", "O1"), ("rule", "O2"), ("rule", "O3"), ("O1", "O6"), ("O2", "O6"), ("O3", "O6"),
             ("O6", "T6"), ("O6", "T5"), ("O5", "T4"), ("O4", "D")]
    for a, b in edges:
        (x0, y0), (x1, y1) = nodes[a][:2], nodes[b][:2]
        if abs(x1 - x0) > 1:                      # left to right: from the right edge to the left edge
            start, end = (x0 + 1.3, y0), (x1 - 1.3, y1)
        else:                                     # same column: down from the bottom to the top
            start, end = (x0, y0 - 0.5), (x1, y1 + 0.5)
        ax.annotate("", xy=end, xytext=start, arrowprops=dict(arrowstyle="-|>", color=INK2, lw=1.0, shrinkA=1, shrinkB=1))
    handles = [plt.Rectangle((0, 0), 1, 1, facecolor=STATUS[k], alpha=0.3, edgecolor=STATUS[k], label=l)
               for k, l in [("proved", "proved here"), ("postulate", "postulate"), ("bound", "bounded or tested"),
                            ("open", "open: would refute")]]
    ax.legend(handles=handles, loc="lower left", frameon=False, fontsize=7.4, ncol=2, bbox_to_anchor=(0.0, 0.0))
    _save(fig, out, "hypothesis-map")


PROGRESS_COLOR = {"done": "#008a17", "partial": "#7fc58b", "now": "#257de0", "text": "#f2a600", "owner": "#ec4647", "ext": "#8a8a8a"}
PROGRESS_LABEL = {"done": "done", "partial": "partly done", "now": "can start now", "text": "waits for a full text",
                  "owner": "the author's decision", "ext": "needs an outside party"}


def progress_numbers():
    """(per-branch fractions, overall fraction, counts by status) from docs/progress.json; done = 1, partial = 1/2."""
    import json
    data = json.load(open(os.path.join(ROOT, "docs", "progress.json"), encoding="utf-8"))
    import absolute, anomaly, bridges, closure, correspondence, duration, scale, selfconsistency, synthesis, theory_space, trace  # noqa: E401
    proven = {f.__name__ for m in (absolute, anomaly, bridges, closure, correspondence, duration, scale, selfconsistency,
                                   synthesis, theory_space, trace) for f in m.ALL}
    weight = {"done": 1.0, "partial": 0.5}
    per, counts = OrderedDict(), Counter()
    total = got = 0.0
    for branch, leaves in data["branches"].items():
        statuses = []
        for leaf in leaves.values():
            if isinstance(leaf, dict):                       # 'auto': done once its proof is in a module's ALL list
                leaf = "done" if leaf["proof"] in proven else "now"
            statuses.append(leaf)
        g = sum(weight.get(st, 0.0) for st in statuses)
        per[branch] = (g, len(statuses), statuses)
        got, total = got + g, total + len(statuses)
        counts.update(statuses)
    return per, got / total, counts


def thesis_progress(out):
    """The hypothetical progress bar toward the thesis tree: one bar per branch and one overall."""
    per, overall, counts = progress_numbers()
    fig, ax = plt.subplots(figsize=(8.6, 3.9))
    ax.set_xlim(-0.02, 1.02), ax.set_ylim(-1.6, len(per) + 0.9)
    ax.set_xticks([]), ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)
    rows = list(per.items()) + [("Overall", (overall * sum(n for _, n, _ in per.values()),
                                              sum(n for _, n, _ in per.values()),
                                              [st for _, _, sts in per.values() for st in sts]))]
    for i, (name, (got, n, statuses)) in enumerate(rows):
        y = len(per) - i + (-0.4 if name == "Overall" else 0)
        order = ["done", "partial", "now", "text", "owner", "ext"]
        x = 0.0
        for st in order:
            k = statuses.count(st)
            if k:
                w = k / n
                ax.add_patch(plt.Rectangle((x, y - 0.3), w - 0.004, 0.6, facecolor=PROGRESS_COLOR[st], alpha=0.9 if st != "partial" else 0.9,
                                           edgecolor="none"))
                x += w
        ax.text(-0.015, y, name, ha="right", va="center", fontsize=8.4, weight="bold" if name == "Overall" else "normal", color=INK)
        ax.text(1.015, y, "%d%%" % round(100 * got / n), ha="left", va="center", fontsize=8.4, color=INK)
    handles = [plt.Rectangle((0, 0), 1, 1, facecolor=PROGRESS_COLOR[k], label="%s (%d)" % (PROGRESS_LABEL[k], counts[k]))
               for k in ["done", "partial", "now", "text", "owner", "ext"] if counts[k]]
    ax.legend(handles=handles, loc="lower center", ncol=3, frameon=False, fontsize=7.6, bbox_to_anchor=(0.5, -0.08))
    ax.set_title("Hypothetical progress toward completing the thesis (equal weights; 'partly done' counts half)",
                 fontsize=9, loc="left")
    _save(fig, out, "thesis-progress")
    stamp = "overall %d%%; " % round(100 * overall) + ", ".join("%s %d" % (k, counts[k]) for k in sorted(counts))
    open(os.path.join(out, "thesis-progress.txt"), "w", encoding="utf-8", newline="\n").write(stamp + "\n")


FIGURES = [correspondence_map, singular_ends, o6_bounds, proof_kinds, theory_space_hypercube, theory_space_limits,
           theory_space_flow, theory_space_shape, theory_space_time, hypothesis_map, thesis_progress]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(ROOT, "docs", "figures"))
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    for f in FIGURES:
        f(a.out)
        print("drew", f.__name__)


if __name__ == "__main__":
    main()
