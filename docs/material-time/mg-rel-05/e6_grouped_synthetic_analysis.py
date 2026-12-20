"""Synthetic-only grouped E6 scale analysis with paired history bootstrap.

Input is explicit scalar rows; this module has no campaign/file adapter. The
two scale candidates are constant and proportional-to-diameter through origin.
Candidate selection uses leave-one-training-generation-out RMSE only. Holdout
generations are used only for evaluation. Histories are resampled as clusters,
keeping their root/generation/observable rows paired.
"""
from __future__ import annotations

from collections import Counter

import numpy as np


MODELS = ("constant", "diameter_proportional")


def _fit(model, rows):
    y = np.asarray([float(r["value"]) for r in rows], dtype=float)
    if model == "constant":
        return {"mean": float(np.mean(y))}
    x = np.asarray([float(r["diameter"]) for r in rows], dtype=float)
    xx = float(np.dot(x, x))
    if xx == 0:
        return None
    return {"slope_through_origin": float(np.dot(x, y) / xx)}


def _predict(model, params, diameter):
    if model == "constant":
        return np.full(len(diameter), params["mean"], dtype=float)
    return params["slope_through_origin"] * np.asarray(diameter, dtype=float)


def _rmse(observed, predicted):
    if not len(observed):
        return None
    return float(np.sqrt(np.mean((np.asarray(observed) - np.asarray(predicted)) ** 2)))


def _cv_score(model, rows, generations):
    errors = []
    for generation in generations:
        fit_rows = [r for r in rows if r["generation"] != generation]
        val_rows = [r for r in rows if r["generation"] == generation]
        if not fit_rows or not val_rows:
            continue
        params = _fit(model, fit_rows)
        if params is None:
            continue
        pred = _predict(model, params, [r["diameter"] for r in val_rows])
        errors.extend((float(r["value"]) - float(p)) ** 2 for r, p in zip(val_rows, pred))
    return float(np.sqrt(np.mean(errors))) if errors else None


def _valid_and_counts(rows):
    valid, counts = [], Counter()
    seen = set()
    for row in rows:
        key = (row["observable"], row["generation"], row["history"], row["root"])
        if key in seen:
            raise ValueError(f"duplicate grouped observation key: {key}")
        seen.add(key)
        status = row.get("status")
        value, diameter = row.get("value"), row.get("diameter")
        finite = (value is not None and diameter is not None and
                  np.isfinite(value) and np.isfinite(diameter))
        if status == "COMPUTED" and finite:
            valid.append(row)
            counts["computed"] += 1
        elif status == "CENSORED":
            counts["censored"] += 1
        else:
            counts["missing_or_failed"] += 1
    return valid, counts


def analyze_grouped(rows, holdout_generations=(7, 8), bootstrap_draws=2000, seed=1729):
    """Analyze grouped rows and return model selection plus history intervals.

    A row is uniquely keyed by observable/generation/history/root. Every
    history draw carries all rows for that history, preserving paired roots and
    sizes. Model choice is recomputed using training-only generation CV in each
    draw; holdout values never select the reported model.
    """
    if bootstrap_draws < 1:
        raise ValueError("bootstrap_draws must be positive")
    results = []
    for observable in sorted({r["observable"] for r in rows}):
        group = [r for r in rows if r["observable"] == observable]
        valid, counts = _valid_and_counts(group)
        train = [r for r in valid if r["generation"] not in holdout_generations]
        test = [r for r in valid if r["generation"] in holdout_generations]
        train_gens = sorted({r["generation"] for r in train})
        holdout_gens = sorted({r["generation"] for r in test})
        item = {"observable": observable, "counts": dict(counts),
                "training_generations": train_gens, "heldout_generations": holdout_gens,
                "selection_rule": "lowest pooled leave-one-training-generation-out RMSE; tie -> constant",
                "score": "absolute RMSE in supplied value units"}
        if not valid:
            item.update(status="UNRESOLVED_NO_RESOLVED_SCALE", models=[])
            results.append(item)
            continue
        if len(train_gens) < 3 or not test:
            item.update(status="UNRESOLVED_INSUFFICIENT_TRAIN_OR_HOLDOUT", models=[])
            results.append(item)
            continue

        scores = {m: _cv_score(m, train, train_gens) for m in MODELS}
        available = [m for m in MODELS if scores[m] is not None]
        if not available:
            item.update(status="UNRESOLVED_MODEL_FIT", models=[])
            results.append(item)
            continue
        selected = min(available, key=lambda m: (scores[m], MODELS.index(m)))
        params = {m: _fit(m, train) for m in available}
        predictions = {m: _predict(m, params[m], [r["diameter"] for r in test]) for m in available}
        observed = np.asarray([float(r["value"]) for r in test])
        item["status"] = "COMPUTED"
        item["training_cv_rmse"] = scores
        item["selected_model"] = selected
        item["models"] = [{"model": m, "training_parameters": params[m],
                           "heldout_rmse": _rmse(observed, predictions[m]),
                           "heldout_predictions": predictions[m].tolist(),
                           "heldout_observed": observed.tolist()} for m in available]

        history_ids = sorted({r["history"] for r in valid})
        if len(history_ids) < 2:
            item["uncertainty"] = {"status": "UNRESOLVED_TOO_FEW_HISTORIES", "n_histories": len(history_ids)}
            results.append(item)
            continue
        by_history = {h: [r for r in valid if r["history"] == h] for h in history_ids}
        rng = np.random.default_rng(seed)
        draws = {"selected": [], "cv": {m: [] for m in MODELS},
                 "heldout_rmse": {m: [] for m in MODELS},
                 "heldout_prediction_mean": {m: [] for m in MODELS},
                 "heldout_cell_prediction_mean": {m: {} for m in MODELS}}
        for _ in range(bootstrap_draws):
            sampled = rng.choice(history_ids, size=len(history_ids), replace=True)
            sample = [r for h in sampled for r in by_history[h]]
            btrain = [r for r in sample if r["generation"] not in holdout_generations]
            btest = [r for r in sample if r["generation"] in holdout_generations]
            bgens = sorted({r["generation"] for r in btrain})
            if len(bgens) < 3 or not btest:
                continue
            bscore = {m: _cv_score(m, btrain, bgens) for m in MODELS}
            bavailable = [m for m in MODELS if bscore[m] is not None]
            if not bavailable:
                continue
            bselected = min(bavailable, key=lambda m: (bscore[m], MODELS.index(m)))
            draws["selected"].append(bselected)
            cell_rows = {}
            for idx, row in enumerate(btest):
                cell_rows.setdefault((row["generation"], row["root"]), []).append(idx)
            for model in bavailable:
                bp = _fit(model, btrain)
                pred = _predict(model, bp, [r["diameter"] for r in btest])
                obs = np.asarray([float(r["value"]) for r in btest])
                draws["cv"][model].append(float(bscore[model]))
                draws["heldout_rmse"][model].append(_rmse(obs, pred))
                draws["heldout_prediction_mean"][model].append(float(np.mean(pred)))
                for (generation, root), idxs in cell_rows.items():
                    key = f"g{generation}:{root}"
                    draws["heldout_cell_prediction_mean"][model].setdefault(key, []).append(
                        float(np.mean(pred[idxs])))

        def interval(values):
            if not values:
                return None
            return [float(x) for x in np.quantile(values, [0.025, 0.975])]

        item["uncertainty"] = {
            "status": "COMPUTED" if draws["selected"] else "UNRESOLVED_NO_VALID_BOOTSTRAP_DRAWS",
            "method": "paired cluster bootstrap over history IDs; roots and generations travel together",
            "requested_draws": bootstrap_draws, "valid_draws": len(draws["selected"]),
            "selection_probability": {m: draws["selected"].count(m) / len(draws["selected"])
                                      for m in MODELS} if draws["selected"] else {},
            "cv_rmse_95_percentile": {m: interval(draws["cv"][m]) for m in MODELS},
            "heldout_rmse_95_percentile": {m: interval(draws["heldout_rmse"][m]) for m in MODELS},
            "heldout_prediction_mean_95_percentile": {m: interval(draws["heldout_prediction_mean"][m]) for m in MODELS},
            "heldout_cell_prediction_mean_95_percentile": {
                m: {cell: interval(values) for cell, values in draws["heldout_cell_prediction_mean"][m].items()}
                for m in MODELS}}
        item["heldout_cells"] = []
        for generation in holdout_gens:
            for root in sorted({r["root"] for r in test if r["generation"] == generation}):
                cell = [r for r in test if r["generation"] == generation and r["root"] == root]
                cell_key = f"g{generation}:{root}"
                item["heldout_cells"].append({
                    "generation": generation, "root": root,
                    "n_histories": len({r["history"] for r in cell}),
                    "observed_mean": float(np.mean([r["value"] for r in cell])),
                    "prediction_mean": {m: float(np.mean([predictions[m][i] for i, r in enumerate(test)
                                                            if r["generation"] == generation and r["root"] == root]))
                                        for m in available},
                    "prediction_mean_95_percentile": {
                        m: interval(draws["heldout_cell_prediction_mean"][m].get(cell_key, []))
                        for m in available}})
        results.append(item)
    return {"schema": "mgrel05.e6-grouped-synthetic-analysis", "schema_version": 1,
            "scope": "synthetic-only utility; no file or campaign adapter", "results": results}
