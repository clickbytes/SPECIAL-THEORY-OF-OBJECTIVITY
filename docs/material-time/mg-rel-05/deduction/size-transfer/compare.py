"""Descriptive A4r2 size transfer from frozen public records. Write JSON to stdout."""
import csv
import hashlib
import io
import json
from pathlib import Path

import numpy as np
from scipy.stats import binomtest


ARCHIVE = Path(__file__).resolve().parents[2] / "runs/NEXT-96/hour1"
MANIFEST = "e65eafe35f4fc985b535f50a201f0cf03faa171bde9c45cc4bd2884f55f51808"
BANDS = ("short", "middle", "far")
SIZES = (3, 5, 6)
HISTORIES = range(1, 129)


def verified_contrasts():
    manifest = (ARCHIVE / "FINAL.sha256").read_bytes()
    if hashlib.sha256(manifest).hexdigest() != MANIFEST:
        raise ValueError("Unexpected archive manifest")
    hashes = {}
    for line in manifest.decode().splitlines():
        digest, name = line.split("  ", 1)
        hashes[name] = digest

    def read(name):
        key = "A/A4r2/" + name
        raw = (ARCHIVE / key).read_bytes()
        if hashlib.sha256(raw).hexdigest() != hashes[key]:
            raise ValueError(key)
        return raw.decode()

    # Each row is a whole history. Average root log ratios before scoring.
    values = []
    for h in HISTORIES:
        record = json.loads(read(f"history/h{h:03d}.json"))["record"]
        if record["h"] != h or not record["eligible"] or record["errors"]:
            raise ValueError(f"History {h} is unavailable")
        rows = record["measurements"]
        gaps = {(m["root"], m["g"], m["band"]): m["gap"] for m in rows}
        if len(gaps) != 24 or len(rows) != 24:
            raise ValueError(f"Unexpected measurements for {h}")
        arms = np.array([[[gaps[r, g, band] for band in BANDS]
                          for g in SIZES] for r in (0, 1)])
        if not np.all(np.isfinite(arms) & (arms > 0)):
            raise ValueError("Invalid gap")
        values.append(np.diff(np.log(arms), axis=2).mean(axis=0))
    values = np.array(values)
    rows = list(csv.DictReader(io.StringIO(read("directions.csv"))))
    checks = {(int(r["h"]), int(r["g"])): r for r in rows}
    if len(rows) != 256 or len(checks) != 256:
        raise ValueError("Missing or repeated direction")
    for h in HISTORIES:
        for i, g in enumerate(SIZES[1:], 1):
            row = checks[h, g]
            ms, fm = values[h - 1, i]
            np.testing.assert_allclose(np.exp([ms, fm, ms + fm]),
                                       [float(row[k]) for k in ("MS", "FM", "FS")],
                                       rtol=1e-12, atol=0)
    return values


def transitions(before, after):
    lost = np.flatnonzero(before & ~after) + 1
    gained = np.flatnonzero(~before & after) + 1
    changed = len(lost) + len(gained)
    interval = binomtest(changed, len(before)).proportion_ci(method="exact")
    return dict(both=int(sum(before & after)), neither=int(sum(~before & ~after)),
                g5_only=lost.tolist(), g6_only=gained.tolist(),
                changed=changed, switch_rate_pointwise95=list(interval))


def main():
    g3, g5, g6 = verified_contrasts().transpose(1, 0, 2)
    order = transitions((g5 > 0).all(axis=1), (g6 > 0).all(axis=1))
    reversals = transitions(g5.sum(axis=1) < 0, g6.sum(axis=1) < 0)
    # This scores individual histories, unlike the registered two-mean forecast.
    predictions = {
        "unity": np.zeros(2),
        "pilot_means": np.log([1.193993246324474, 1.364687281252182]),
        "g3_same_history": g3,
        "g5_same_history": g5,
    }
    rng = np.random.default_rng(2026122096)
    indices = rng.integers(len(g6), size=(20000, len(g6)))
    scores = {}
    for name, predicted in predictions.items():
        loss = np.square(g6 - predicted).mean(axis=1)
        samples = np.sqrt(loss[indices].mean(axis=1))
        scores[name] = dict(log_rmse=float(np.sqrt(loss.mean())),
                            pointwise95=np.quantile(samples, [.025, .975]).tolist())
    print(json.dumps(dict(archive_sha256=MANIFEST, histories=len(g6),
                          strict_order=order, far_below_short=reversals,
                          per_history_forecast=scores), indent=2))


if __name__ == "__main__":
    main()
