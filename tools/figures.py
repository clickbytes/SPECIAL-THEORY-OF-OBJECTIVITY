"""Draw the figures of the document from the proofs, into docs/figures/ (SVG for the web, PDF for LaTeX).

Usage: python tools/figures.py [--out docs/figures]

Every number plotted is computed here by the functions of proofs/, not typed in, so a figure cannot
disagree with the proposition it illustrates. The SVG files are committed so that GitHub shows them;
the release workflow draws them again before every build.
"""
import argparse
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
    ax.text(1.15, free / 3.2, "any free field: the shift since recombination is below %.1f × 10⁻⁶ (N7)" % (free * 1e6),
            fontsize=7.5, color=INK)
    ax.axhspan(1e-3, 3e-2, xmin=0.0, xmax=1.0, color=STATUS["postulate"], alpha=0.10, lw=0)
    ax.text(1.15, 3.2e-3, "a percent-level shift needs a field that decays invisibly (N9 to N11)", fontsize=7.5, color=INK)
    ax.set_xlim(1, 3000), ax.set_ylim(1e-9, 0.3)
    ax.set_xlabel("1 + z  (today on the left)")
    ax.set_ylabel("|Δ ln(v/Λ_QCD)| allowed since then")
    ax.set_title("O6: today the drift is below %.1f × 10⁻¹⁷ per year (N5); the ²²⁹Th clock is ~10⁴ times more sensitive (N6)"
                 % (drift * 1e17), fontsize=8.5, loc="left", color=INK)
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


FIGURES = [correspondence_map, singular_ends, o6_bounds, proof_kinds]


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
