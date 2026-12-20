"""Stream the frozen MG5 pilot union and verified family-50 artifacts.

This adapter reads ledger rows sequentially, skips non-family-50 rows before
opening state/artifact files, verifies every consumed artifact against the
state output manifest, and writes the review bundle incrementally.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any, Iterator

import numpy as np

SCHEMA = "mgrel05.pilot-geometry-input"
VERSION = 1
GENERATIONS = (3, 4, 5, 6, 7)
MAX_CURVE_POINTS = 4096


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def _ledger_paths(root: Path) -> list[Path]:
    release_path = root / "PILOT-RELEASE.json"
    release = json.loads(release_path.read_text())
    if release.get("stage") != "pilot": raise ValueError("release is not a pilot release")
    paths = []
    for row in release.get("ledger_files", []):
        path = root / row["path"]
        if sha256(path) != row["sha256"]: raise ValueError(f"released ledger hash mismatch: {path.name}")
        paths.append(path)
    if not paths: raise ValueError("release has no ledger union")
    return paths


def _iter_family50(root: Path, ledgers: list[Path]) -> Iterator[dict[str, Any]]:
    for path in ledgers:
        with path.open() as f:
            for line_number, line in enumerate(f, 1):
                if not line.strip(): continue
                row = json.loads(line)
                # Do not open state/artifact paths for any other family.
                if row.get("task", {}).get("family") != 50: continue
                yield row


def _expected(row: dict[str, Any]) -> list[str]:
    if row.get("kind") == "growth" and "E4" in row.get("experiments", []):
        return [f"{row['id']}:g{g}:base" for g in GENERATIONS if g <= int(row.get("gmax", 0))]
    if row.get("kind") == "probe" and "E5" in row.get("experiments", []):
        return [f"{row['id']}:{name}" for name in ("dH", "ds", "dw")]
    return []


def _state_path(root: Path, row: dict[str, Any]) -> Path:
    name = hashlib.sha256(row["id"].encode()).hexdigest() + ".json"
    return root / "state" / name


def _verified_manifest(root: Path, state_path: Path) -> tuple[dict[str, Any] | None, dict[str, dict[str, Any]], str]:
    if not state_path.exists(): return None, {}, "MISSING_STATE"
    try: state = json.loads(state_path.read_text())
    except Exception as exc: return None, {}, f"INVALID_STATE:{type(exc).__name__}"
    manifest = {item.get("path"): item for item in state.get("output_manifest", []) if item.get("path")}
    return state, manifest, state.get("status", "MISSING_STATUS")


def _artifact(root: Path, manifest: dict[str, dict[str, Any]], rel: str) -> tuple[dict[str, Any] | None, str]:
    item = manifest.get(rel)
    if item is None: return None, "MISSING_MANIFEST_ENTRY"
    path = (root / rel).resolve()
    if root.resolve() not in path.parents: return None, "PATH_ESCAPE"
    if not path.is_file(): return None, "MISSING_ARTIFACT"
    if path.stat().st_size != int(item.get("size", -1)) or sha256(path) != item.get("sha256"):
        return None, "ARTIFACT_HASH_MISMATCH"
    try: return json.loads(path.read_text()), "COMPUTED"
    except Exception as exc: return None, f"INVALID_ARTIFACT_JSON:{type(exc).__name__}"


def _condition(task: dict[str, Any]) -> dict[str, Any]:
    return {"q": task.get("q"), "epsilon": task.get("a") if task.get("a") == task.get("b") else None,
            "a": task.get("a"), "b": task.get("b"), "kernel": task.get("kernel"),
            "grammar": "A" if task.get("grammar") == "TD" else task.get("grammar"),
            "schedule": task.get("schedule", "uniform_edge"), "initial_graph": task.get("initial_graph", "single_edge")}


def _growth_records(root: Path, row: dict[str, Any], state: dict[str, Any] | None,
                    manifest: dict[str, dict[str, Any]], status: str) -> Iterator[dict[str, Any]]:
    task = row["task"]; key = row["id"].split(":", 1)[-1]
    for generation in GENERATIONS:
        if generation > int(row.get("gmax", 0)): continue
        rid = f"{row['id']}:g{generation}:base"
        record = {"id": rid, "experiment": "E4", "condition": _condition(task),
                  "history": task.get("history"), "root": task.get("root"), "generation": generation,
                  "status": status, "artifact_status": status}
        if status != "COMPUTED":
            yield record; continue
        base, bs = _artifact(root, manifest, f"data/{key}/g{generation}-base.json")
        ten, ts = _artifact(root, manifest, f"data/{key}/g{generation}-10.json")
        record["status"] = bs
        record["artifact_status"] = {"base": bs, "ten_percent": ts}
        if base is not None:
            record["active_D_share"] = base.get("local", {}).get("active_D_share")
            if record["active_D_share"] is None: record["status"] = "BLOCKED_ACTIVE_SHARE_MISSING"
            record["f64_base"] = base.get("bridges", {}).get("F64")
        if ten is not None: record["f64_10"] = ten.get("bridges", {}).get("F64")
        if record.get("f64_base") is None or record.get("f64_10") is None:
            record["f64_status"] = ts if ts != "COMPUTED" else "MISSING_F64"
        else: record["f64_status"] = "COMPUTED_RAW_BASE_AND_10"
        yield record


def _compact_probe(probe: dict[str, Any]) -> dict[str, Any]:
    """Keep summaries only; omit per-vertex and other dense arrays."""
    out = {}
    if "E6" in probe:
        e6 = probe["E6"]
        out["E6"] = {k: e6.get(k) for k in ("tag_correlation_length", "transport_crossover", "relaxation") if k in e6}
    prop = probe.get("propagation", {})
    sources = {}
    for name, source in prop.get("sources", {}).items():
        waves = []
        for block in source.get("wave", []):
            waves.append({"kappa": block.get("kappa"), "dt": block.get("dt"),
                          "rows": [{k: row.get(k) for k in ("relative_energy_residual",)}
                                   for row in block.get("rows", [])]})
        sources[name] = {"heat_arrival": source.get("heat_arrival", []), "wave": waves,
                         "dt_halving": source.get("dt_halving", [])}
    out["propagation"] = {"sources": sources}
    return out


def _probe_records(root: Path, row: dict[str, Any], manifest: dict[str, dict[str, Any]], status: str) -> Iterator[dict[str, Any]]:
    task = row["task"]; key = row["id"].split(":", 1)[-1].rsplit(":g",1)[0]
    generation = int(row["generation"]); tag = row["tag"]
    rid = row["id"]
    common = {"id": rid, "experiment": "E5", "condition": _condition(task), "history": task.get("history"),
              "root": task.get("root"), "generation": generation, "tag": tag, "size": None,
              "status": status, "observable": None}
    if status != "COMPUTED":
        yield common; return
    probe, pstatus = _artifact(root, manifest, f"data/{key}/g{generation}-probe-{tag}.json")
    common["status"] = pstatus
    if probe is None: yield common; return
    common["size"] = probe.get("n")
    fits = probe.get("fits", {})
    n = float(probe.get("n", 0) or 0)
    raw_defs = {
        "dH": (probe.get("radii", []), probe.get("ball_volume", []), lambda x, y: (x >= 8) & (y > 0) & (y <= n / 10)),
        "ds": (probe.get("times", []), probe.get("return_probability", []), lambda x, y: (x >= 8) & (y > 0) & (y >= (10 / n if n else np.inf))),
        "dw": (probe.get("times", []), probe.get("msd_graph_distance", []),
               lambda x, y: (x >= 8) & (y > 0) & (y <= .1 * float(probe.get("sampled_effective_diameter_q90", 0) or 0) ** 2)),
    }
    emitted = False
    for observable in ("dH", "ds", "dw"):
        fit = fits.get(observable, {})
        value = fit.get("estimate")
        record = dict(common, id=f"{rid}:{observable}", observable=observable,
                      summary_value=value, fit_status=fit.get("status"),
                      normalized_curve=None)
        x0, y0, mask_fn = raw_defs[observable]
        x = np.asarray(x0, float); y = np.asarray(y0, float)
        if x.shape != y.shape or x.ndim != 1 or len(x) > MAX_CURVE_POINTS:
            record["curve_status"] = "UNRESOLVED_INVALID_OR_TOO_DENSE"
        else:
            mask = mask_fn(x, y) & np.isfinite(x) & np.isfinite(y)
            record["raw_curve"] = {"x": x.tolist(), "y": y.tolist(), "window": mask.tolist(),
                                   "window_rule": {"dH": "radius>=8 and 0<ball_volume<=N/10", "ds": "time>=8 and 10/N<=return_probability", "dw": "time>=8 and MSD<=0.1*q90_diameter^2"}[observable]}
            record["curve_status"] = "COMPUTED_RAW_UNNORMALIZED" if int(mask.sum()) >= 4 else "UNRESOLVED_FIXED_WINDOW_LT4"
        record["probe"] = _compact_probe(probe)
        emitted = True; yield record
    if not emitted: yield common


def _row_records(root: Path, row: dict[str, Any]) -> Iterator[dict[str, Any]]:
    if row.get("kind") not in ("growth", "probe"): return
    task=row.get("task",{})
    if row.get("kind")=="probe" and "E5" in row.get("experiments",[]) and task.get("grammar")=="C":
        for observable in ("dH","ds","dw"):
            yield {"id":f"{row['id']}:{observable}","experiment":"E5","condition":_condition(task),
                   "history":task.get("history"),"root":task.get("root"),"generation":row.get("generation"),
                   "tag":row.get("tag"),"observable":observable,"status":"BLIND_NOT_READ"}
        return
    state, manifest, status = _verified_manifest(root, _state_path(root, row))
    if row.get("kind") == "growth" and "E4" in row.get("experiments", []):
        yield from _growth_records(root, row, state, manifest, status)
    elif row.get("kind") == "probe" and "E5" in row.get("experiments", []):
        yield from _probe_records(root, row, manifest, status)


def adapt(root: Path, output: Path) -> dict[str, Any]:
    root = root.resolve(); ledgers = _ledger_paths(root)
    expected = []
    # First pass constructs stable expected IDs only; no state/artifact reads.
    family_count = 0; union_count = 0
    for ledger in ledgers:
        with ledger.open() as f:
            for line in f:
                if not line.strip(): continue
                union_count += 1; row = json.loads(line)
                if row.get("task", {}).get("family") != 50: continue
                family_count += 1; expected.extend(_expected(row))
    output.parent.mkdir(parents=True, exist_ok=True)
    count = 0; status_counts: dict[str, int] = {}
    with output.open("w") as f:
        f.write(json.dumps({"schema": SCHEMA, "schema_version": VERSION, "release": "MG5-PILOT-20261220-01",
                            "family": 50, "union_rows": union_count, "family50_rows": family_count,
                            "expected_ids": expected, "records": ["STREAMED_RECORDS_FOLLOW"]}, separators=(",", ":"))[:-len(',"records":["STREAMED_RECORDS_FOLLOW"]}')])
        # Rewrite the just-written closing brace into an open records array.
        f.seek(0, 2)
        f.write(',"records":[')
        first = True
        for row in _iter_family50(root, ledgers):
            for record in _row_records(root, row):
                if not first: f.write(',')
                json.dump(record, f, separators=(",", ":"), allow_nan=False)
                first = False; count += 1
                st = str(record.get("status", "UNKNOWN")); status_counts[st] = status_counts.get(st, 0) + 1
        f.write(']}\n')
    return {"status": "COMPUTED", "union_rows": union_count, "family50_rows": family_count,
            "expected_records": len(expected), "emitted_records": count, "record_status_counts": status_counts,
            "output": str(output)}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, help="MG5 release root containing PILOT-RELEASE.json")
    parser.add_argument("output", type=Path, help="new output bundle path")
    args = parser.parse_args(argv)
    print(json.dumps(adapt(args.root, args.output), indent=2))


if __name__ == "__main__": main()
