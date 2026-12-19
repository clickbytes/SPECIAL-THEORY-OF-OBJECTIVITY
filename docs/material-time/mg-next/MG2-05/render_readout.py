"""Render checkpoint-safe descriptive results."""
import collections
import json
from pathlib import Path
import numpy as np
HERE=Path(__file__).parent
rows=[json.loads(p.read_text()) for p in (HERE/"data").glob("*.json")]
r=json.loads((HERE/"screen-summary.json").read_text())
controls=json.loads((HERE/"controls.json").read_text())
counts=r["status"]
lines=[
"# MG2-05 — conditional heat-bath criticality screen","",
f"**CONDITIONAL / OPEN.** {r['total_cells']} of 216 numerical cells have records, {r['missing']} are missing, {counts.get('PENDING',0)} are intermediate, {counts.get('COMPUTED',0)} satisfy all frozen chain convergence criteria and {counts.get('UNDERDETERMINED',0)} remain unresolved after doubling. The conditional experiment tests matter statistics on supplied fixed D/T graph histories. G1/G2 have not established admissible geometry, so no geometry or physical criticality gate is promoted.",
"",
"The [frozen protocol](PROTOCOL.md) and [conditional addendum](ADDENDUM-CONDITIONAL.md) require four independent chains per cell, four graph histories per family, 174/1038/6222 vertices, all nine beta values, lambda=1. The heat-bath algorithm samples the specified statistical model; its sweep counter has no physical time calibration.",
"",
f"All {controls['cases']} scalar conditional-probability checks passed, maximum absolute probability error {controls['max_probability_error']:.3g}. The proper coloring test checks every edge before evolution. The same graph histories are supplied to every beta, with independently seeded chains. The first 100/200 warmup/measurement attempt and the allowed 200/400 repetition are retained separately.",
"",
"## Chain convergence",
"",
"| Family | N | .1 | .2 | .4 | .6 | .8 | 1 | 1.2 | 1.6 | 2 |",
"|---|---:|---|---|---|---|---|---|---|---|---|",
]
for model in ["D","T"]:
 for n in [174,1038,6222]:
    cells=[g for g in r["groups"] if g["model"]==model and g["n"]==n]
    values=[f"{g['status'].get('COMPUTED',0)}/{4-g['missing']-g['status'].get('PENDING',0)}" for g in cells]
    lines.append(f"| {model} | {n} | "+" | ".join(values)+" |")
lines.extend(["","Entries are passed/completed histories; 4 is the full denominator per cell.",
              f"Initial attempts passed {r['attempt_counts'].get('100_True',0)}; repeated attempts passed {r['attempt_counts'].get('200_True',0)}. Final or intermediate failures associated with R-hat: {r['terminal_failure_reasons'].get('split_Rhat',0)}; ESS: {r['terminal_failure_reasons'].get('ESS',0)}. A cell can fail both.",
              "", "## Convergence-qualified observables","",
              "The table reports mean Binder cumulants, susceptibility and xi/L_N over only the convergence-qualified histories. The full [descriptive screen summary](screen-summary.json) includes counts, ranges and means; the [data directory](data/) retains per-chain raw/connected correlations, moment numerators and denominators, effective samples, magnetization series and graph hashes. The correlation proxy is unavailable if its signed numerator/denominator conditions fail.",
              "",
              "| Graph | N | beta | Histories | Binder s,t | Susceptibility s,t | xi/L_N s,t |",
              "|---|---:|---:|---:|---|---|---|"])
def pair(values):
    return ", ".join(f"{x['mean']:.4g} ({x['count']})" if x is not None else "unavailable" for x in values)
for g in r["groups"]:
    got=g["status"].get("COMPUTED",0)
    if got:
        lines.append(f"| {g['model']} | {g['n']} | {g['beta']} | {got} | {pair(g['quantities']['binder'])} | {pair(g['quantities']['susceptibility'])} | {pair(g['xi_over_L'])} |")
lines.extend(["", "Each mean is followed by its number of available histories. These descriptive means are not pooled chain estimates and do not supply a physical correlation length.",
              "", "## Decision", "",
              "Convergence-qualified observables alone may be used for comparison across sizes and histories. When a temperature cell fails the fixed convergence screen, its observable values remain recorded as diagnostic evidence but do not establish equilibrium. A critical region requires mutually compatible Binder, susceptibility and correlation scaling across independently verified histories and sizes. The conditional screen does not establish a stable physical critical point.",
              "", "## Reproduction", "",
              "Commands from this directory:","",
              "```bash",
              "OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python run.py --budget 1200",
              "python summarize_screen.py",
              "python render_readout.py",
              "```","",
              "The main numerical run is checkpointed per cell. [Result index](results.json) is written by the runner at normal exit or handled interruption. [Input hashes](execution-inputs.sha256) record the original data-generator and model implementations.",
])
(HERE/"READOUT.md").write_text("\n".join(lines)+"\n")
