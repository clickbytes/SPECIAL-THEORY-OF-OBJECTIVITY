"""Synthetic-ready, analysis-only E4 peak, crossing and root-memory diagnostics.

This module is deliberately independent of campaign paths and frozen runtime
code. Inputs are arrays of already admitted whole-history summaries supplied by
an external result-blind adapter. It does not read or write campaign outputs.
"""
from __future__ import annotations

import math
from typing import Iterable

import numpy as np


DEFAULT_BETAS = (0.25, 0.5, 1.0)


def _finite_grid(x, y):
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    if x.ndim != 1 or y.shape != x.shape or len(x) < 2:
        return None, None, "INVALID_SHAPE"
    if not np.all(np.isfinite(x)) or not np.all(np.isfinite(y)):
        return None, None, "NONFINITE_INPUT"
    if np.any(np.diff(x) <= 0):
        return None, None, "GRID_NOT_STRICTLY_INCREASING"
    return x, y, None


def peak_location(x, y, *, maximize=True, tolerance=1e-12):
    """Return a grid/quadratic peak with explicit flat, tied and boundary status.

    Interior peaks use a three-point parabolic interpolation only when the
    neighboring points form a concave (for maximum) or convex (for minimum)
    local parabola whose vertex lies inside the neighboring interval.
    """
    x, y, error = _finite_grid(x, y)
    if error:
        return {"status": error, "location": None, "value": None}
    z = y if maximize else -y
    scale = max(1.0, float(np.max(np.abs(z))))
    if float(np.ptp(z)) <= tolerance * scale:
        return {"status": "NO_VARIATION", "location": None,
                "value": float(y[0]), "grid_points": int(len(x))}
    top = float(np.max(z))
    winners = np.flatnonzero(np.abs(z - top) <= tolerance * scale)
    if len(winners) != 1:
        return {"status": "NONUNIQUE_PEAK", "locations": x[winners].tolist(),
                "value": float(y[winners[0]]), "tied_grid_points": int(len(winners))}
    i = int(winners[0])
    if i == 0 or i == len(x) - 1:
        return {"status": "CENSORED_BOUNDARY_PEAK", "location": float(x[i]),
                "value": float(y[i]), "boundary": "left" if i == 0 else "right"}
    xx = x[i - 1:i + 2]
    yy = z[i - 1:i + 2]
    coef = np.polyfit(xx - x[i], yy, 2)
    if coef[0] >= 0 or abs(coef[0]) <= tolerance:
        return {"status": "GRID_PEAK_NO_STABLE_PARABOLA", "location": float(x[i]),
                "value": float(y[i])}
    vertex = float(x[i] - coef[1] / (2 * coef[0]))
    if not (xx[0] <= vertex <= xx[-1]):
        return {"status": "GRID_PEAK_NO_STABLE_PARABOLA", "location": float(x[i]),
                "value": float(y[i])}
    value = float(np.polyval(coef, vertex - x[i]))
    if not maximize:
        value = -value
    return {"status": "COMPUTED", "location": vertex, "value": value,
            "grid_location": float(x[i]), "grid_index": i}


def _curve_crossings(x, first, second, *, tolerance=1e-12):
    """Find all piecewise-linear intersections, retaining censor and tie states."""
    x, first, err = _finite_grid(x, first)
    if err:
        return {"status": err, "locations": []}
    second = np.asarray(second, dtype=float)
    if second.shape != x.shape or not np.all(np.isfinite(second)):
        return {"status": "INVALID_SECOND_CURVE", "locations": []}
    scale = max(1.0, float(np.max(np.abs(first))), float(np.max(np.abs(second))))
    tol = tolerance * scale
    d = first - second
    if np.max(np.abs(d)) <= tol:
        if np.ptp(first) <= tol and np.ptp(second) <= tol:
            return {"status": "NO_VARIATION", "locations": [], "coincident": True}
        return {"status": "COINCIDENT_CURVES", "locations": [], "coincident": True}
    loc = []
    for i in range(len(x) - 1):
        left, right = float(d[i]), float(d[i + 1])
        if abs(left) <= tol:
            loc.append(float(x[i]))
        if left * right < 0:
            loc.append(float(x[i] + (x[i + 1] - x[i]) * (-left) / (right - left)))
    if abs(float(d[-1])) <= tol:
        loc.append(float(x[-1]))
    unique = []
    for v in loc:
        if not unique or abs(v - unique[-1]) > tolerance * max(1.0, abs(v)):
            unique.append(v)
    if not unique:
        return {"status": "CENSORED_NO_CROSSING_IN_WINDOW", "locations": [],
                "endpoint_difference": [float(d[0]), float(d[-1])],
                "window": [float(x[0]), float(x[-1])]}
    if len(unique) > 1:
        return {"status": "MULTIPLE_CROSSINGS", "locations": unique,
                "window": [float(x[0]), float(x[-1])]}
    return {"status": "ONE_CROSSING", "locations": unique,
            "window": [float(x[0]), float(x[-1])]}


def _binder_curve(order_values):
    """Binder curve from history-level centered order values, shape H × Q."""
    values = np.asarray(order_values, dtype=float)
    second = np.mean(values ** 2, axis=0)
    fourth = np.mean(values ** 4, axis=0)
    out = np.full(second.shape, np.nan, dtype=float)
    good = np.isfinite(second) & np.isfinite(fourth) & (second > 0)
    out[good] = 1.0 - fourth[good] / (3.0 * second[good] ** 2)
    return out


def binder_crossings(q, centered_order, *, size_pairs=None, bootstrap=2000,
                     seed=20261220, tolerance=1e-12):
    """Binder intersections across sizes with paired whole-history bootstrap.

    `centered_order` has shape (n_sizes, n_histories, n_q). A bootstrap draw
    samples history columns once and applies those same indices to all sizes and
    q values. Crossing intervals are conditional on the point-data crossing
    count; count frequencies are returned so disappearing/appearing crossings
    remain visible instead of being silently paired.
    """
    q = np.asarray(q, dtype=float)
    m = np.asarray(centered_order, dtype=float)
    if m.ndim != 3 or m.shape[2] != len(q) or m.shape[0] < 2 or m.shape[1] < 2:
        return {"status": "INVALID_SHAPE", "pairs": []}
    if int(bootstrap) < 1:
        return {"status": "INVALID_BOOTSTRAP_COUNT", "pairs": []}
    if not np.all(np.isfinite(m)):
        return {"status": "NONFINITE_INPUT", "pairs": []}
    if np.any(np.diff(q) <= 0):
        return {"status": "GRID_NOT_STRICTLY_INCREASING", "pairs": []}
    pairs = list(size_pairs) if size_pairs is not None else [(i, i + 1) for i in range(m.shape[0] - 1)]
    if any(i < 0 or j < 0 or i >= m.shape[0] or j >= m.shape[0] or i == j for i, j in pairs):
        return {"status": "INVALID_SIZE_PAIR", "pairs": []}
    curves = np.asarray([_binder_curve(m[i]) for i in range(m.shape[0])])
    rng = np.random.default_rng(seed)
    boot_samples = {tuple(pair): [] for pair in pairs}
    boot_counts = {tuple(pair): {} for pair in pairs}
    for _ in range(int(bootstrap)):
        ix = rng.integers(0, m.shape[1], size=m.shape[1])
        boot_curves = np.asarray([_binder_curve(m[i, ix, :]) for i in range(m.shape[0])])
        for pair in pairs:
            i, j = pair
            if not np.all(np.isfinite(boot_curves[i])) or not np.all(np.isfinite(boot_curves[j])):
                key = "unresolved_zero_second_moment"
                boot_counts[tuple(pair)][key] = boot_counts[tuple(pair)].get(key, 0) + 1
                continue
            result = _curve_crossings(q, boot_curves[i], boot_curves[j], tolerance=tolerance)
            count = len(result.get("locations", []))
            boot_counts[tuple(pair)][count] = boot_counts[tuple(pair)].get(count, 0) + 1
            if result["status"] in ("ONE_CROSSING", "MULTIPLE_CROSSINGS"):
                boot_samples[tuple(pair)].append(result["locations"])
    out = []
    for pair in pairs:
        i, j = pair
        if not np.all(np.isfinite(curves[i])) or not np.all(np.isfinite(curves[j])):
            point = {"status": "UNRESOLVED_ZERO_SECOND_MOMENT", "locations": []}
        else:
            point = _curve_crossings(q, curves[i], curves[j], tolerance=tolerance)
        point_count = len(point.get("locations", []))
        locations = []
        if point_count:
            samples = [v for v in boot_samples[tuple(pair)] if len(v) == point_count]
            for ordinal in range(point_count):
                values = np.asarray([v[ordinal] for v in samples], dtype=float)
                locations.append({"ordinal": ordinal, "point": point["locations"][ordinal],
                    "bootstrap_valid": int(len(values)),
                    "ci95_conditional_on_same_crossing_count": (
                        np.quantile(values, [0.025, 0.975]).tolist() if len(values) else None)})
        out.append({"sizes": [int(i), int(j)], **point, "bootstrap_replicates": int(bootstrap),
                    "bootstrap_crossing_count_frequency": {str(k): v for k, v in sorted(boot_counts[tuple(pair)].items())},
                    "crossing_location_bootstrap": locations})
    return {"status": "COMPUTED", "pairs": out,
            "bootstrap_unit": "whole history; each sampled history index is shared across every size and q",
            "crossing_rule": "piecewise-linear sign changes and exact grid zeros; all roots retained"}


def peak_shifts(q, values, *, bootstrap=2000, seed=20261220,
                maximize=True, tolerance=1e-12):
    """Finite-size peak locations and shifts with paired whole-history bootstrap.

    `values` shape is (n_sizes, n_histories, n_q). A bootstrap history draw is
    shared across all sizes and q. Boundary peaks are censored; tied maxima and
    flat curves do not receive a point location.
    """
    q = np.asarray(q, dtype=float)
    v = np.asarray(values, dtype=float)
    if v.ndim != 3 or v.shape[0] < 2 or v.shape[1] < 2 or v.shape[2] != len(q):
        return {"status": "INVALID_SHAPE", "sizes": []}
    if int(bootstrap) < 1:
        return {"status": "INVALID_BOOTSTRAP_COUNT", "sizes": []}
    if not np.all(np.isfinite(v)) or np.any(np.diff(q) <= 0):
        return {"status": "INVALID_INPUT", "sizes": []}
    means = v.mean(axis=1)
    points = [peak_location(q, curve, maximize=maximize, tolerance=tolerance) for curve in means]
    rng = np.random.default_rng(seed)
    boot_locs = [[] for _ in range(v.shape[0])]
    boot_statuses = [dict() for _ in range(v.shape[0])]
    boot_shifts = [[] for _ in range(v.shape[0])]
    for _ in range(int(bootstrap)):
        ix = rng.integers(0, v.shape[1], size=v.shape[1])
        locs = []
        for i in range(v.shape[0]):
            result = peak_location(q, v[i, ix, :].mean(axis=0), maximize=maximize, tolerance=tolerance)
            boot_statuses[i][result["status"]] = boot_statuses[i].get(result["status"], 0) + 1
            loc = result.get("location") if result["status"] == "COMPUTED" else None
            locs.append(loc)
            if loc is not None:
                boot_locs[i].append(loc)
        if all(loc is not None for loc in locs):
            for i, loc in enumerate(locs):
                boot_shifts[i].append(loc - locs[0])
    sizes = []
    for i, point in enumerate(points):
        loc_values = np.asarray(boot_locs[i], dtype=float)
        shift_values = np.asarray(boot_shifts[i], dtype=float)
        sizes.append({"size_index": i, **point,
            "bootstrap_status_frequency": boot_statuses[i],
            "bootstrap_peak_valid": int(len(loc_values)),
            "peak_location_ci95": np.quantile(loc_values, [0.025, 0.975]).tolist() if len(loc_values) else None,
            "shift_from_first_size_ci95": np.quantile(shift_values, [0.025, 0.975]).tolist() if len(shift_values) else None})
    return {"status": "COMPUTED", "sizes": sizes,
            "bootstrap_replicates": int(bootstrap),
            "bootstrap_unit": "whole history; each sampled history index is shared across all sizes and q",
            "shift_reference": "first supplied size; shifts unavailable for censored/nonunique peaks"}


def heldout_size_prediction(sizes, history_values, *, holdout_index=-1,
                            betas: Iterable[float] = DEFAULT_BETAS,
                            bootstrap=2000, seed=20261220, tolerance=1e-12):
    """Predict one held-out size using paired whole-history bootstrap.

    `history_values` has shape (n_sizes, n_histories), with at least four
    training sizes plus one held-out size. The same history draw is used at all
    sizes, including the held-out observation. Beta selection uses training
    sizes only in each bootstrap replicate. This is descriptive prediction
    uncertainty, not a phase class or equivalence test.
    """
    n = np.asarray(sizes, dtype=float)
    y = np.asarray(history_values, dtype=float)
    if n.ndim != 1 or y.ndim != 2 or y.shape[0] != len(n) or len(n) < 5 or y.shape[1] < 2:
        return {"status": "INVALID_SHAPE"}
    if int(bootstrap) < 1:
        return {"status": "INVALID_BOOTSTRAP_COUNT"}
    if np.any(n <= 0) or not np.all(np.isfinite(n)) or not np.all(np.isfinite(y)):
        return {"status": "INVALID_INPUT"}
    h = int(holdout_index) % len(n)
    train = np.arange(len(n)) != h
    beta_grid = tuple(float(b) for b in betas)
    if not beta_grid or any(b <= 0 or not math.isfinite(b) for b in beta_grid):
        return {"status": "INVALID_BETA_GRID"}
    means = y.mean(axis=1)
    scale = max(1.0, float(np.max(np.abs(means))))
    if float(np.ptp(means)) <= tolerance * scale:
        return {"status": "NO_SIZE_VARIATION", "holdout_index": h,
                "observed_holdout_mean": float(means[h]), "training_means": means[train].tolist(),
                "reason": "flat size means do not identify a finite-size correction"}

    def fit(sample_means):
        alts = []
        for beta in beta_grid:
            x = n[train] ** (-beta)
            coef = np.polyfit(x, sample_means[train], 1)
            pred = float(np.polyval(coef, n[h] ** (-beta)))
            rmse = float(np.sqrt(np.mean((np.polyval(coef, x) - sample_means[train]) ** 2)))
            alts.append((rmse, beta, pred, coef))
        rmse, beta, pred, coef = min(alts, key=lambda row: (row[0], row[1]))
        return rmse, beta, pred, coef

    rmse, beta, prediction, coef = fit(means)
    residual = float(means[h] - prediction)
    rng = np.random.default_rng(seed)
    preds, residuals, selected = [], [], {}
    for _ in range(int(bootstrap)):
        ix = rng.integers(0, y.shape[1], size=y.shape[1])
        boot_mean = y[:, ix].mean(axis=1)
        _, selected_beta, pred, _ = fit(boot_mean)
        preds.append(pred)
        residuals.append(float(boot_mean[h] - pred))
        selected[selected_beta] = selected.get(selected_beta, 0) + 1
    return {"status": "COMPUTED", "holdout_index": h, "holdout_size": float(n[h]),
        "training_indices": np.flatnonzero(train).tolist(), "selected_beta": beta,
        "training_rmse": rmse, "prediction": prediction,
        "observed_holdout_mean": float(means[h]), "holdout_residual": residual,
        "bootstrap_replicates": int(bootstrap),
        "bootstrap_unit": "whole history; same sampled history indices at every size",
        "prediction_ci95": np.quantile(preds, [0.025, 0.975]).tolist(),
        "residual_ci95": np.quantile(residuals, [0.025, 0.975]).tolist(),
        "selected_beta_frequency": {str(k): int(v) for k, v in sorted(selected.items())},
        "fit_parameters": [float(v) for v in coef]}


def identity_root_memory_comparison(root_shares, *, q, a, b, events, initial_edges=1,
                                    bootstrap=2000, seed=20261220):
    """Compare paired observed root shares to the exact identity-kernel null.

    Input rows are independent history blocks with columns `[root0, root1]`.
    Reported gap orientation is root0 minus root1, opposite the positive gap
    convention in the identity prediction note; the conversion is explicit.
    Bootstrap resamples complete two-root history pairs.
    """
    values = np.asarray(root_shares, dtype=float)
    if values.ndim != 2 or values.shape[1] != 2 or values.shape[0] < 2:
        return {"status": "INVALID_SHAPE"}
    if not np.all(np.isfinite(values)):
        return {"status": "NONFINITE_INPUT"}
    if np.any((values < 0) | (values > 1)):
        return {"status": "OUT_OF_RANGE"}
    if not (0 <= q <= 1 and 0 <= a <= 1 and 0 <= b <= 1):
        return {"status": "INVALID_PROBABILITY"}
    if int(events) < 0 or int(initial_edges) < 1 or int(bootstrap) < 1:
        return {"status": "INVALID_COUNT"}
    from identity_root_memory import identity_share, memory_product
    expected = float(identity_share(0, q, a, b, int(events), int(initial_edges))
                     - identity_share(1, q, a, b, int(events), int(initial_edges)))
    gap = values[:, 0] - values[:, 1]
    rng = np.random.default_rng(seed)
    means = np.asarray([gap[rng.integers(0, len(gap), size=len(gap))].mean()
                        for _ in range(int(bootstrap))])
    return {"status": "COMPUTED", "null": "exact topology-free identity-kernel expectation",
        "gap_orientation": "observed root0 minus root1",
        "expected_gap": expected,
        "memory_product_positive_root1_minus_root0": float(memory_product(q, a, b, int(events), int(initial_edges))),
        "observed_mean_gap": float(gap.mean()),
        "observed_history_gaps": gap.tolist(),
        "observed_minus_null": float(gap.mean() - expected),
        "paired_history_bootstrap_ci95": np.quantile(means, [0.025, 0.975]).tolist(),
        "bootstrap_replicates": int(bootstrap),
        "bootstrap_unit": "whole paired history containing both roots",
        "interpretation": "descriptive difference from identity null; interval does not include uncertainty in model specification"}
