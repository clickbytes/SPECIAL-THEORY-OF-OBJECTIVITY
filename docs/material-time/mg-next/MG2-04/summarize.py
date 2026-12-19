"""Generate readout from accumulated numerical results, preserving pending cells."""
import json
from pathlib import Path
import numpy as np

HERE=Path(__file__).parent
r=json.loads((HERE/"results.json").read_text())
rows=[x for c in r["cells"] for x in c["rows"]]
if not rows:
    raise RuntimeError("No complete cells")
mx=max(abs(x["pure_D"]-x["mixed_D"]) for x in rows)
lines=[
    "# MG2-04 — coherent evolution of local labelled gadgets",
    "",
    f"**COMPUTED / CONDITIONAL.** {len(r['cells'])} of 20 cells completed; {len(r['pending'])} pending.",
    "",
    "The question is whether quantum amplitudes can change the probability of local graph classes beyond the initial classical weights. The assumed Hilbert space is a tensor product of 24 labelled gadget graphs and 256 binary two-sector configurations, hence dimension 6144. Terminal states are fixed inputs. The graph operator is a complete bipartite coupling between the 12 D and 12 T labels of the same gadget. It is local within the six-vertex gadget and the model has no dynamical large-scale graph.",
    "",
    "The input energy and spin terms use beta=0.5, lambda=1, Js=1, Jt=4, hs=0.5 and ht=1. The mixed preparation is the diagonal classical population distribution. The pure preparation has positive square-root amplitudes. Both evolve under the same time-independent Hermitian operator, and initial graph/matter measurement populations coincide.",
    "",
    "## Graph probabilities",
    "",
    "| Terminal b (a fixed +,+) | Gamma | Signed | Initial D | Maximum absolute pure–mixed D difference | Maximum mixed SE | Phase draws |",
    "|---|---:|---|---:|---:|---:|---:|",
]
for c in r["cells"]:
    rr=c["rows"]
    lines.append(f"| {['+,+','+,-','-,+','-,-'][c['terminal']]} | {c['gamma']} | {c['signed']} | {rr[0]['pure_D']:.6f} | {max(abs(x['pure_D']-x['mixed_D']) for x in rr):.6f} | {max(x['mixed_se'] for x in rr):.6f} | {len(rr[0]['mixed_D_samples'])} |")
lines.extend(["", f"Largest completed difference is {mx:.6g}. The pure and mixed preparations also generally differ in energy because the coherent state has off-diagonal density-matrix elements. Consequently the comparison measures preparation dependence with correlated initial energy, rather than equal-energy coherence dependence. The random-phase trace estimates are unbiased for linear observables; the mutual information computed from the estimated joint distribution can have finite-sampling bias. Results retain both independent phase halves and all estimates.",
              "", "## Controls", "",
              f"- Internal relabelling and terminal flip errors {r['symmetry']}.",
              f"- Largest Hermiticity error {max(c['hermiticity'] for c in r['cells']):.3g}.",
              f"- Largest sparse eigensolver residual {max(c['eigensolver_residual'] for c in r['cells']):.3g}. Protocol maximum 1e-8.",
              f"- Largest absolute norm error {max(x['max_norm_error'] for x in rows):.3g}.",
              f"- Largest absolute energy drift {max(x['max_energy_drift'] for x in rows):.3g}.",
              f"- Largest Gamma=0 class-probability drift {max(c.get('zero_gamma_error',0) for c in r['cells']):.3g}.",
              f"- Largest zero-hopping block eigensolver residual {max(c['exact_block']['residual'] for c in r['cells']):.3g}; sparse-vs-dense pure amplitude error {max(c['exact_block']['sparse_pure_error'] for c in r['cells']):.3g}."])
gauges=[c["gauge"] for c in r["cells"] if "gauge" in c]
if gauges:
    lines.extend(["", f"- Signed cycle products {sorted({g['loop_sign'] for g in gauges})}; largest gauge probability error {max(g['probability_error'] for g in gauges):.3g} and sampled eigenvalue difference {max(g['eigenvalue_error'] for g in gauges):.3g}.",
                  "", "For the signed graph coupling consider D at spin configuration s, T at s, T at s' differing in one internal s spin, then D at s' and back to D at s. The two graph edge signs differ while the two spin edge signs agree. Their product is negative, whereas the unsigned cycle has positive product. Diagonal basis rephasings preserve such products, so the signed operator is genuinely distinct. The numerical gauge check uses W=1 on D and W=s_2 on T and transforms both H and the initial state. Unitary similarity preserves the full spectrum algebraically; the sparse check samples one eigenvalue and the matrix-exponential check compares probabilities."])
if (HERE/"block-verification.json").exists():
    independent=json.loads((HERE/"block-verification.json").read_text())
    block_rows=[x for c in independent["cells"] for x in c["rows"]]
    lines.extend(["", f"- Independent explicitly assembled 24×24 blocks using scipy.linalg.expm agree with the eigenbasis mixed trace to {max(x['independent_error'] for x in block_rows):.3g}; maximum random-phase mean error {max(abs(x['mean']-x['exact']) for x in block_rows):.3g}. The separate implementation also retains all phase samples."])
lines.extend(["", "## Interpretation", "",
              "The finite local probability comparison does not imply stable geometry, independent propagation or emergent Lorentz symmetry. The unitary models preserve energy and norm by construction. The protocol is a local dynamical example with graph–matter feedback, whose extension to growing graphs would require a separately defined Hamiltonian and new controls.",
              "", "Related literature verified from the abstracts: [Konopka, Markopoulou and Severini, Quantum Graphity](https://arxiv.org/abs/0801.0861) explores graph Hilbert spaces and possible low-energy locality. [Konopka, Statistical Mechanics of Graphity Models](https://arxiv.org/abs/0805.2283) studies graph configuration spaces and temperature-dependent statistical behavior, including the significance of matter degrees of freedom. These precedents motivate the restricted graph–matter example. Their thermodynamic results concern different models.",
              "", "The most direct next experiment is an energy-matched preparation comparison followed by a separately frozen spatially extended coherent model if it admits tractable controls. The MG2-06 classical coupled-field Hamiltonian is a separate dynamical model; see [derivation](MG2-06-mathematics.md).",
              "", "## Reproduction and artifacts", "",
              "- [Frozen protocol](PROTOCOL.md), [execution supplement](EXECUTION.md), [numerical addendum](NUMERICAL-ADDENDUM.md).",
              "- [Initial interrupted computation](initial-results.json) and [initial implementation](initial-run.py).",
              "- [Code](run.py), [complete or checkpointed results](results.json), [independent block control code](verify.py).",
              f"- Wall seconds for the main continuation {r['wall_seconds']:.3f}.",
              "- Reproduction command in the packet directory:", "",
              "```bash",
              "OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python run.py",
              "OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python verify.py",
              "python summarize.py",
              "```",
              "", f"Pending cells: {r['pending']}."]
)
(HERE/"READOUT.md").write_text("\n".join(lines)+"\n")
