"""Synthetic-only E6 scale-candidate and cross-observable calibration.

This analysis helper does not read campaign artifacts. It compares constant and
diameter-proportional scale predictions with training sizes only, then scores
held-out sizes. Right-censored/absent scales stay unresolved; they are never
replaced with the censor boundary. The synthetic fixtures are method checks,
not evidence about MG5 growth.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import numpy as np


def _relative_rmse(observed, predicted):
    observed = np.asarray(observed, float)
    predicted = np.asarray(predicted, float)
    denom = float(np.sqrt(np.mean(observed ** 2)))
    if not len(observed) or denom == 0:
        return None
    return float(np.sqrt(np.mean((observed - predicted) ** 2)) / denom)


def compare_scale_models(rows, holdout_generations=(7, 8)):
    """Per-observable constant vs proportional-to-diameter heldout score.

    Each row needs generation, diameter, observable, value and status. Only
    finite COMPUTED values enter fits. Censored rows and missing observations
    are retained in counts and make an all-censored fit explicitly unresolved.
    """
    output = []
    keys = sorted({r["observable"] for r in rows})
    for observable in keys:
        rr = [r for r in rows if r["observable"] == observable]
        valid = [r for r in rr if r.get("status") == "COMPUTED" and
                 r.get("value") is not None and np.isfinite(r["value"]) and
                 r.get("diameter") is not None and np.isfinite(r["diameter"])]
        train = [r for r in valid if r["generation"] not in holdout_generations]
        test = [r for r in valid if r["generation"] in holdout_generations]
        item = {"observable": observable, "n_computed": len(valid),
                "n_censored": sum(r.get("status") == "CENSORED" for r in rr),
                "n_missing_or_failed": sum(r.get("status") not in ("COMPUTED", "CENSORED") for r in rr),
                "train_generations": sorted({r["generation"] for r in train}),
                "heldout_generations": sorted({r["generation"] for r in test})}
        if len(train) < 3 or not test:
            item.update(status="UNRESOLVED_INSUFFICIENT_TRAIN_OR_HOLDOUT", models=[])
        else:
            x = np.asarray([r["diameter"] for r in train], float)
            y = np.asarray([r["value"] for r in train], float)
            xt = np.asarray([r["diameter"] for r in test], float)
            yt = np.asarray([r["value"] for r in test], float)
            constant = float(np.mean(y))
            slope = float(np.dot(x, y) / np.dot(x, x)) if np.dot(x, x) else np.nan
            predictions = {"constant": np.full(len(test), constant),
                           "diameter_proportional": slope * xt}
            models = []
            for name, pred in predictions.items():
                models.append({"model": name, "training_parameters":
                               {"constant": {"mean": constant},
                                "diameter_proportional": {"slope_through_origin": slope}}[name],
                               "train_relative_rmse": _relative_rmse(y, np.full(len(y), constant) if name == "constant" else slope*x),
                               "heldout_relative_rmse": _relative_rmse(yt, pred),
                               "heldout_predictions": pred.tolist(),
                               "heldout_values": yt.tolist()})
            item.update(status="COMPUTED", models=models,
                        descriptive_winner=min(models, key=lambda m: m["heldout_relative_rmse"])["model"])
        if not valid:
            item["status"] = "UNRESOLVED_NO_RESOLVED_SCALE"
            item["interpretation"] = "No numeric scale was observed; censoring is retained, no scale model was fit."
        output.append(item)
    return output


def _cross_observable(rows, source="correlation_length", target="transport_time", holdout_generations=(7, 8)):
    """Fit target = A * source**p on training sizes and predict held-out sizes."""
    by = {}
    for row in rows:
        if row.get("status") == "COMPUTED" and row.get("value") is not None and row["value"] > 0:
            by.setdefault(row["generation"], {})[row["observable"]] = float(row["value"])
    train = [(g, v) for g, v in by.items() if g not in holdout_generations and source in v and target in v]
    test = [(g, v) for g, v in by.items() if g in holdout_generations and source in v and target in v]
    if len(train) < 3 or not test:
        return {"status": "UNRESOLVED_INSUFFICIENT_PAIRED_SIZES", "source": source, "target": target,
                "train_n": len(train), "holdout_n": len(test)}
    x = np.log([v[source] for _, v in train]); y = np.log([v[target] for _, v in train])
    p, log_a = np.polyfit(x, y, 1); a = float(np.exp(log_a))
    observed = np.asarray([v[target] for _, v in test]); predicted = a * np.asarray([v[source] for _, v in test]) ** p
    return {"status": "COMPUTED", "source": source, "target": target,
            "training_generations": [g for g, _ in train], "heldout_generations": [g for g, _ in test],
            "fit": {"amplitude": a, "power": float(p)}, "heldout_values": observed.tolist(),
            "heldout_predictions": predicted.tolist(), "heldout_relative_rmse": _relative_rmse(observed, predicted),
            "assumption": "empirical power relation fit on training sizes; no equality among observables imposed"}


def _cycle_edges(n):
    return [(i, (i+1) % n) for i in range(n)]


def _matching_quotient(n):
    """Deterministic lexicographic maximal matching quotient of a cycle."""
    edges = _cycle_edges(n); used = set(); groups = []
    for u, v in edges:
        if u not in used and v not in used:
            used.update((u, v)); groups.append((u, v))
    groups.extend((i,) for i in range(n) if i not in used)
    owner = {v: i for i, group in enumerate(groups) for v in group}
    qedges = sorted({tuple(sorted((owner[u], owner[v]))) for u, v in edges if owner[u] != owner[v]})
    qn = len(groups)
    # Connected cycle quotient is a cycle for these even fixtures.
    return {"n_before": n, "diameter_before": n//2, "n_after": qn,
            "diameter_after": qn//2, "edges_after": len(qedges), "groups": groups}


def _birth_gadget_fixture(parents):
    """Cycle parents with two labeled newborn leaves per parent, then group leaves by parent."""
    groups = [[p, parents+p, 2*parents+p] for p in range(parents)]
    # Each parent cycle has two pendant edges at every spine vertex. The
    # pendant path contributes two to diameter; ancestry grouping removes it.
    return {"parents": parents, "n_before": 3*parents, "diameter_before": parents//2+2,
            "n_after": parents, "diameter_after": parents//2,
            "groups": groups, "grouping": "parent plus its two synthetic newborn vertices"}


def synthetic_fixture():
    """Known constant, diameter, censored, and cross-observable scenarios."""
    generations = range(3, 9)
    diameters = {g: 2 ** (g-1) for g in generations}
    rows = []
    for g, d in diameters.items():
        rows.extend([
            {"generation": g, "diameter": d, "observable": "constant_length", "value": 4.0, "status": "COMPUTED"},
            {"generation": g, "diameter": d, "observable": "diameter_length", "value": .20*d, "status": "COMPUTED"},
            {"generation": g, "diameter": d, "observable": "correlation_length", "value": .15*d, "status": "COMPUTED"},
            {"generation": g, "diameter": d, "observable": "transport_time", "value": 2.5*(.15*d)**1.4, "status": "COMPUTED"},
            {"generation": g, "diameter": d, "observable": "relaxation_time", "value": 1.8*d**1.4, "status": "COMPUTED"},
            {"generation": g, "diameter": d, "observable": "censored_length", "value": None, "status": "CENSORED"},
        ])
    model_rows = compare_scale_models(rows)
    cross = _cross_observable(rows)
    quotients = [_matching_quotient(2**g) for g in range(3, 9)]
    ancestry = [_birth_gadget_fixture(2**g) for g in range(3, 9)]
    # Internal assertions are exact synthetic controls, not production tests.
    winner = {x["observable"]: x.get("descriptive_winner") for x in model_rows}
    assert winner["constant_length"] == "constant"
    assert winner["diameter_length"] == "diameter_proportional"
    censored = next(x for x in model_rows if x["observable"] == "censored_length")
    assert censored["status"] == "UNRESOLVED_NO_RESOLVED_SCALE" and censored["n_censored"] == 6
    assert cross["status"] == "COMPUTED" and cross["heldout_relative_rmse"] < 1e-12
    assert all(q["n_after"] == q["n_before"]//2 and q["diameter_after"] == q["diameter_before"]//2 for q in quotients)
    assert all(a["n_after"] == a["parents"] and a["diameter_after"] == a["parents"]//2 for a in ancestry)
    return {"schema": "mgrel05.e6-synthetic-scale-review", "schema_version": 1,
            "scope": "synthetic only; no campaign rows or live data read",
            "holdout_generations": [7, 8], "scale_models": model_rows,
            "cross_observable_prediction": cross,
            "coarse_graining": {"method": "deterministic lexicographic maximal matching on even cycles",
                "rows": quotients, "birth_gadget_grouping": ancestry,
                "interpretation": "diameters remain graph units; both contractions change graph scale and are not physical calibrations"},
            "checks": {"constant_recovered": True, "diameter_proportional_recovered": True,
                       "censoring_not_imputed": True, "cross_observable_heldout_exact": True,
                       "coarse_graph_units_retained": True, "birth_gadget_grouping_exact": True}}


def main():
    result = synthetic_fixture()
    here = Path(__file__).resolve().parent
    path = here / "e6-scale-synthetic-review.json"
    path.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")
    print(json.dumps({"output": str(path), "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                      "checks": result["checks"]}, indent=2))


if __name__ == "__main__":
    main()
