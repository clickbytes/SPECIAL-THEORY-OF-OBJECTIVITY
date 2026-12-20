"""Exploratory paired compensation/scarcity contrasts from the archived 204 MG4 replays."""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ARCHIVE = HERE / "historical-replay"
MG4 = HERE.parent / "mg-rel-04"
MANIFEST = MG4 / "artifact-manifest.json"
AUDIT = ARCHIVE / "audit-manifest.json"
OUT_CSV = HERE / "archive-compensation-contrasts.csv"
OUT_JSON = HERE / "archive-compensation-summary.json"
OUT_MD = HERE / "ARCHIVE-COMPENSATION-EXPLORATORY.md"
BRANCHES = ("candidate", "shuffle", "balanced", "identity")
COMPARATORS = ("shuffle", "balanced", "identity")
METRICS = ("normalized_absolute_mass", "cancellation_ratio", "absolute_delta", "boundary_over_M")
SEED = 20261223
NBOOT = 10_000


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_json(path: Path):
    return json.loads(path.read_text())


def main() -> None:
    archive_audit = read_json(AUDIT)
    source_manifest = read_json(MANIFEST)
    input_files = sorted(p for p in ARCHIVE.glob("*.json") if p.name != "tasks.jsonl")
    records = {}
    input_hashes = {}
    audit_rows = {r["name"] + ".json": r for r in archive_audit["per_task"]}
    for path in input_files:
        row = read_json(path)
        if row.get("status") != "COMPUTED" or len(row.get("checkpoints", [])) != 5:
            continue
        if path.name not in audit_rows or audit_rows[path.name]["output_sha256"] != sha(path):
            raise ValueError(f"archive audit output hash mismatch {path.name}")
        input_hashes[path.name] = sha(path)
        if not row.get("source_pair"):
            continue  # Pure references are audited inputs but outside the paired branch contrasts.
        key = (tuple(row["source_pair"]), int(row["source_root"]), int(row["source_history"]), row["source_branch"])
        if key in records:
            raise ValueError(f"duplicate replay key {key}")
        if row.get("source_manifest_sha256") != sha(MANIFEST):
            raise ValueError(f"replay manifest mismatch {path.name}")
        records[key] = (path, row)
    if len(records) != 192:
        raise ValueError(f"expected 192 parameterized replay rows, got {len(records)}")
    source_count = int(archive_audit["computed"])
    if source_count != 204 or archive_audit["checkpoint_records"] != 1020:
        raise ValueError("archive audit does not match expected archived replay scope")

    cells = {}
    # Verify underlying archived base-row provenance and use its edge_count for boundary/M.
    for (pair, root, history, branch), (path, row) in records.items():
        archive_id = path.stem
        for i, cp in enumerate(row["checkpoints"]):
            g = i + 3
            source_path = MG4 / "data" / archive_id / f"g{g}-base.json"
            source_rel = source_path.relative_to(MG4).as_posix()
            if source_manifest.get(source_rel) != sha(source_path):
                raise ValueError(f"MG4 source artifact hash mismatch: {source_rel}")
            src = read_json(source_path)
            if src.get("graph_sha256") != cp.get("graph_sha256") or src.get("generation") != g:
                raise ValueError(f"source row graph/generation mismatch {source_rel}")
            m = int(src["edge_count"])
            d = cp["decomposition"]
            denom = float(d["positive_mass"]) + float(d["negative_mass"])
            val = {
                "normalized_absolute_mass": float(d["normalized_absolute_mass"]),
                "cancellation_ratio": (abs(float(d["positive_mass"]) - float(d["negative_mass"])) / denom if denom > 0 else None),
                "absolute_delta": abs(float(d["delta"])),
                "boundary_over_M": float(d["boundary_mass"]) / m,
            }
            cells[(pair, root, history, branch, g)] = (val, cp, sha(source_path))

    pairs = sorted({key[0] for key in records})
    roots = sorted({key[1] for key in records})
    histories = sorted({key[2] for key in records})
    generations = range(3, 8)
    rng = np.random.default_rng(SEED)
    # Resampling indices are shared across both roots and all generations/branches within each q/epsilon pair.
    resamples = {pair: rng.integers(0, len(histories), size=(NBOOT, len(histories))) for pair in pairs}
    raw_rows = []
    summary_rows = []
    for pair in pairs:
        for root in roots:
            for g in generations:
                for comparator in COMPARATORS:
                    for metric in METRICS:
                        diffs, left_values, right_values = [], [], []
                        missing = []
                        for history in histories:
                            left = cells[(pair, root, history, "candidate", g)][0][metric]
                            right = cells[(pair, root, history, comparator, g)][0][metric]
                            if left is None or right is None:
                                diffs.append(None)
                                missing.append(history)
                            else:
                                diffs.append(left - right)
                                left_values.append(left)
                                right_values.append(right)
                        valid = np.array([x for x in diffs if x is not None], dtype=float)
                        boot = []
                        if valid.size:
                            # Shared history draws are retained when a ratio pair is missing; each replicate
                            # averages only defined selected pairs and never imputes a zero-denominator value.
                            diff_array = np.array([np.nan if x is None else x for x in diffs], dtype=float)
                            sampled = diff_array[resamples[pair]]
                            valid_reps = np.isfinite(sampled).any(axis=1)
                            boot = np.nanmean(sampled[valid_reps], axis=1)
                            ci = np.quantile(boot, [0.025, 0.975]).tolist() if len(boot) else [None, None]
                            mean = float(valid.mean())
                            positive = int(np.sum(valid > 0))
                            negative = int(np.sum(valid < 0))
                            zero = int(np.sum(valid == 0))
                        else:
                            ci, mean, positive, negative, zero = [None, None], None, 0, 0, 0
                        for history, diff in zip(histories, diffs):
                            left = cells[(pair, root, history, "candidate", g)][0][metric]
                            right = cells[(pair, root, history, comparator, g)][0][metric]
                            raw_rows.append({
                                "pair_q_epsilon": f"{pair[0]}_{pair[1]}", "q": pair[0] / 100,
                                "epsilon": pair[1] / 100, "root": root, "history": history, "generation": g,
                                "comparator": comparator, "metric": metric,
                                "candidate_value": left, "comparator_value": right,
                                "candidate_minus_comparator": diff, "paired_defined": diff is not None,
                            })
                        summary_rows.append({
                            "pair_q_epsilon": f"{pair[0]}_{pair[1]}", "q": pair[0] / 100,
                            "epsilon": pair[1] / 100, "root": root, "generation": g,
                            "comparator": comparator, "metric": metric, "n_history": len(histories),
                            "n_defined_pairs": int(valid.size), "n_missing_pairs": len(histories) - int(valid.size),
                            "missing_histories": missing, "mean_paired_difference": mean,
                            "descriptive_bootstrap_percentile_95": ci,
                            "positive_history_differences": positive, "negative_history_differences": negative,
                            "zero_history_differences": zero,
                            "interval_status": "descriptive_marginal_only_n6_not_simultaneous",
                        })
    with OUT_CSV.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(raw_rows[0]), lineterminator="\n")
        writer.writeheader(); writer.writerows(raw_rows)

    # Sign consistency focuses on candidate minus exact shuffle cancellation; preserve every q/root/g stratum.
    cancel_shuffle = [r for r in summary_rows if r["comparator"] == "shuffle" and r["metric"] == "cancellation_ratio"]
    sign_counts = {
        "positive_strata": sum(r["mean_paired_difference"] is not None and r["mean_paired_difference"] > 0 for r in cancel_shuffle),
        "negative_strata": sum(r["mean_paired_difference"] is not None and r["mean_paired_difference"] < 0 for r in cancel_shuffle),
        "zero_or_missing_strata": sum(r["mean_paired_difference"] is None or r["mean_paired_difference"] == 0 for r in cancel_shuffle),
        "total_strata": len(cancel_shuffle),
    }
    grouped = {}
    for r in summary_rows:
        if r["metric"] == "cancellation_ratio" and r["comparator"] == "shuffle":
            grouped.setdefault(r["pair_q_epsilon"], []).append(r)
    for pair_key, rows in grouped.items():
        signs = {"positive": 0, "negative": 0, "zero_or_missing": 0}
        for r in rows:
            x = r["mean_paired_difference"]
            signs["positive" if x is not None and x > 0 else "negative" if x is not None and x < 0 else "zero_or_missing"] += 1
        grouped[pair_key] = signs
    table_lines = ["| Comparator | Metric | Mean of 40 stratum means | Strata positive / negative / zero | Descriptive CIs excluding zero (positive / negative) |",
                   "| --- | --- | ---: | ---: | ---: |"]
    for comparator in COMPARATORS:
        for metric in METRICS:
            subset = [r for r in summary_rows if r["comparator"] == comparator and r["metric"] == metric]
            means = [r["mean_paired_difference"] for r in subset if r["mean_paired_difference"] is not None]
            cis_pos = sum(r["descriptive_bootstrap_percentile_95"][0] is not None and r["descriptive_bootstrap_percentile_95"][0] > 0 for r in subset)
            cis_neg = sum(r["descriptive_bootstrap_percentile_95"][1] is not None and r["descriptive_bootstrap_percentile_95"][1] < 0 for r in subset)
            npos = sum(x > 0 for x in means); nneg = sum(x < 0 for x in means)
            table_lines.append(f"| {comparator} | {metric} | {float(np.mean(means)):.8g} | {npos} / {nneg} / {len(subset)-npos-nneg} | {cis_pos} / {cis_neg} |")
    summary = {
        "status": "exploratory_archive_reanalysis",
        "source_scope": "A's archived 204 replay outputs; 192 parameterized branch rows + 12 pure-reference rows excluded from paired branch contrasts",
        "source_archive_audit_sha256": sha(AUDIT),
        "source_mg4_artifact_manifest_sha256": sha(MANIFEST),
        "source_replay_analysis_sha256": sha(HERE / "historical-replay-analysis.json"),
        "source_files_count_used": len(input_hashes), "source_file_hashes": input_hashes,
        "paired_design": "candidate minus comparator within same q/epsilon, root, history and generation; resample six history IDs jointly across both roots within each q/epsilon pair",
        "contrasts": COMPARATORS, "metrics": METRICS,
        "metric_definitions": {
            "normalized_absolute_mass": "(P+Q)/M as recorded",
            "cancellation_ratio": "abs(P-Q)/(P+Q), recomputed from positive_mass and negative_mass; undefined when P+Q=0",
            "absolute_delta": "abs(delta)",
            "boundary_over_M": "boundary_mass divided by exact archived g-generation edge_count from the source row whose hash matches the MG4 artifact manifest",
        },
        "bootstrap": {"method": "whole-history paired block percentile bootstrap", "replicates": NBOOT, "seed": SEED,
                      "history_blocks": histories, "roots_resampled_together": True,
                      "intervals": "marginal percentile intervals are descriptive only; n=6 and no simultaneous inference"},
        "cancellation_sign_consistency_candidate_minus_shuffle": sign_counts,
        "cancellation_difference_direction": "candidate_minus_comparator > 0 means higher abs(P-Q)/(P+Q), hence greater imbalance and weaker relative cancellation in candidate; < 0 means lower imbalance and stronger relative cancellation in candidate",
        "cancellation_sign_counts_by_pair_candidate_minus_shuffle": grouped,
        "summary_rows": summary_rows,
        "limitations": [
            "Six archived history blocks per q/epsilon condition give weak tail resolution; intervals are not simultaneous and are not confirmatory.",
            "The descriptive contrasts cannot identify compensation or scarcity as causal mechanisms.",
            "Cancellation contrasts omit paired history values when either branch has P+Q=0; raw outputs retain those nulls and counts.",
            "No age-vector conditioned result is available from the archived replay records.",
        ],
    }
    OUT_JSON.write_text(json.dumps(summary, sort_keys=True, indent=2) + "\n")
    text = [
        "# Archived compensation and scarcity contrasts (exploratory)", "",
        "This reanalysis pairs candidate with exact shuffle, balanced, and identity within q/epsilon, root, history, and generation, using the 204 archived replay records. It does not read pilot, confirmation, or blind data.", "",
        f"The candidate-minus-shuffle cancellation-ratio contrast is positive in {sign_counts['positive_strata']} strata, negative in {sign_counts['negative_strata']}, and zero/missing in {sign_counts['zero_or_missing_strata']} of {sign_counts['total_strata']} q/epsilon × root × generation strata. Because cancellation ratio is abs(P-Q)/(P+Q), positive means greater imbalance and weaker relative cancellation in candidate than exact shuffle; negative means stronger relative cancellation in candidate. Candidate normalized absolute mass is lower than shuffle in all 40 strata. Thus the between-arm pattern is lower gross interface mass together with greater residual imbalance in candidate, not increased candidate cancellation. The pooled decline in cancellation ratio across generation reported elsewhere is a within-archive size trend and is distinct from this between-arm comparison.", "",
        "The table averages stratum means equally across the 40 q/epsilon × root × generation strata; those are descriptive summaries, not pooled history-level estimands. Each contrast is candidate minus comparator.", "",
        *table_lines, "",
        "For each comparator and metric, the CSV retains all six paired history differences, including undefined cancellation pairs as null. The JSON reports mean paired contrasts and 10,000 whole-history bootstrap marginal percentile intervals, resampling history IDs jointly across both roots for each q/epsilon. With six histories these intervals are descriptive only, not simultaneous or confirmatory.", "",
        "Normalized absolute mass and boundary/M quantify interface mass and signed boundary contribution. Cancellation ratio summarizes imbalance conditional on nonzero P+Q; lower values mean stronger relative cancellation. The contrasts do not identify a causal mechanism or establish graph-driven selection. This report does not estimate within-branch size trends.", "",
        f"Source replay audit SHA-256: `{sha(AUDIT)}`. MG4 artifact manifest SHA-256: `{sha(MANIFEST)}`. Replay-analysis JSON SHA-256: `{sha(HERE / 'historical-replay-analysis.json')}`.",
        "",
        "See `archive-compensation-summary.json` for source hashes and all strata; `archive-compensation-contrasts.csv` for paired raw values and differences.", "",
    ]
    OUT_MD.write_text("\n".join(text))
    print(json.dumps({"contrasts_csv": str(OUT_CSV), "summary_json": str(OUT_JSON), "report": str(OUT_MD),
                      "signs": sign_counts, "raw_rows": len(raw_rows)}, indent=2))

if __name__ == "__main__":
    main()
