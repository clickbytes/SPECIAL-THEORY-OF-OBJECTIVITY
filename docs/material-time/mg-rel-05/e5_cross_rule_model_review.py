"""Synthetic-only E5 shared/separate exponent and curve-shape checks.

No campaign data is read. Amplitudes are fitted once per rule from training
generations; held-out graphs never receive their own prefactor.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np


def _fit(rows, shape, shared):
    rules = sorted({r["rule"] for r in rows})
    x_all = np.asarray([r["x"] for r in rows], float)
    z = np.log(np.asarray([r["y"] for r in rows], float))
    # Rule intercepts correspond to one pooled training prefactor per rule.
    rule_col = np.asarray([rules.index(r["rule"]) for r in rows], int)
    if shape == "power":
        cov = np.log(x_all)
    elif shape == "exponential":
        cov = x_all
    else:
        raise ValueError(shape)
    if shared:
        design = np.zeros((len(rows), len(rules)+1))
        design[np.arange(len(rows)), rule_col] = 1.
        design[:, -1] = cov
        coef, *_ = np.linalg.lstsq(design, z, rcond=None)
        slopes = {rule: float(coef[-1]) for rule in rules}
    else:
        design = np.zeros((len(rows), 2*len(rules)))
        design[np.arange(len(rows)), rule_col*2] = 1.
        design[np.arange(len(rows)), rule_col*2+1] = cov
        coef, *_ = np.linalg.lstsq(design, z, rcond=None)
        slopes = {rule: float(coef[2*i+1]) for i, rule in enumerate(rules)}
    prefactors = {rule: float(np.exp(coef[i] if shared else coef[2*i])) for i, rule in enumerate(rules)}
    return prefactors, slopes


def compare_models(rows, holdout_generations=(7, 8)):
    train = [r for r in rows if r["generation"] not in holdout_generations]
    test = [r for r in rows if r["generation"] in holdout_generations]
    if not train or not test:
        return {"status": "UNRESOLVED_NEED_TRAIN_AND_HOLDOUT"}
    results = []
    observed = np.asarray([r["y"] for r in test], float)
    for shape in ("power", "exponential"):
        for shared in (True, False):
            prefactors, slopes = _fit(train, shape, shared)
            pred = np.asarray([prefactors[r["rule"]] *
                               (r["x"]**slopes[r["rule"]] if shape == "power" else np.exp(slopes[r["rule"]]*r["x"])) for r in test])
            # Training-only rule prefactor RMS is used for reported normalized residuals.
            rms = {}
            for rule in sorted(prefactors):
                vals = np.asarray([r["y"] for r in train if r["rule"] == rule], float)
                rms[rule] = float(np.sqrt(np.mean(vals**2)))
            norm_obs = np.asarray([r["y"]/rms[r["rule"]] for r in test])
            norm_pred = np.asarray([p/rms[r["rule"]] for p, r in zip(pred, test)])
            rel = float(np.sqrt(np.mean((norm_pred-norm_obs)**2))/np.sqrt(np.mean(norm_obs**2)))
            results.append({"shape": shape, "exponents_shared_across_rules": shared,
                            "training_prefactor_count": len(prefactors),
                            "training_prefactors_by_rule": prefactors,
                            "training_slopes_by_rule": slopes,
                            "heldout_relative_rmse_after_training_rule_normalization": rel,
                            "heldout_generations": sorted(set(r["generation"] for r in test)),
                            "heldout_graph_specific_parameters": 0})
    return {"status": "COMPUTED", "models": results,
            "descriptive_winner": min(results, key=lambda x:x["heldout_relative_rmse_after_training_rule_normalization"]),
            "interpretation": "point prediction comparison only; no uncertainty or equivalence claim"}


def _fixture(kind):
    rows=[]
    for rule in ("A", "B"):
        for g in range(3, 9):
            # x is a predeclared graph-radius grid inside an unsaturated window.
            size=2**(g+8)
            for x in range(1, 7):
                if kind == "shared_power":
                    exponent=1.5; y=(1.2 if rule=="A" else .7)*x**exponent
                elif kind == "separate_power":
                    exponent=1.4 if rule=="A" else 2.2; y=(1.2 if rule=="A" else .7)*x**exponent
                elif kind == "small_world_exponential":
                    rate=.42 if rule=="A" else .42; y=(1.2 if rule=="A" else .7)*np.exp(rate*x)
                else: raise ValueError(kind)
                # Generation changes the observation count/size, but not the
                # underlying curve; deliberately avoid a graph-specific scale.
                rows.append({"rule":rule,"generation":g,"size":size,"x":float(x),"y":float(y)})
    return rows


def synthetic_fixture():
    cases={kind:compare_models(_fixture(kind)) for kind in ("shared_power","separate_power","small_world_exponential")}
    # Check qualitative discrimination with large separation, not a threshold
    # selected from any campaign outcomes.
    winners={k:(v["descriptive_winner"]["shape"],v["descriptive_winner"]["exponents_shared_across_rules"]) for k,v in cases.items()}
    assert winners["shared_power"] == ("power", True)
    assert winners["separate_power"] == ("power", False)
    assert winners["small_world_exponential"][0] == "exponential"
    assert all(m["training_prefactor_count"] == 2 and m["heldout_graph_specific_parameters"] == 0
               for case in cases.values() for m in case["models"])
    return {"schema":"mgrel05.e5-cross-rule-synthetic-review","schema_version":1,
            "scope":"synthetic only; no campaign rows or live data read",
            "train_generations":[3,4,5,6],"holdout_generations":[7,8],
            "cases":cases,"checks":{"shared_power_selected_shared_power":True,
                "rule_specific_power_selected_separate_power":True,
                "exponential_control_selected_exponential":True,
                "one_prefactor_per_rule_only":True,"heldout_graph_prefactors_absent":True}}


def main():
    result=synthetic_fixture(); path=Path(__file__).resolve().parent/"e5-cross-rule-synthetic-review.json"
    path.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    print(json.dumps({"output":str(path),"sha256":hashlib.sha256(path.read_bytes()).hexdigest(),"checks":result["checks"]},indent=2))


if __name__ == "__main__": main()
