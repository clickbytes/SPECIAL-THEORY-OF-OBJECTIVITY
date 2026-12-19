"""Summarize measured cheap rows without promoting an unperformed G1 gate."""
from collections import Counter
import numpy as np
import successor as s


def row(pair, root, rep, branch, g, tag):
    return s.load_row(s.folder(pair, root, rep, branch) / f"g{g}-{tag}.json")


def measured(value):
    return value is not None and value["status"] == "COMPUTED"


def gate(pair, root, rep, branch):
    # Exact A1 extension gate. Distance fit trains g4–g6 and holds out g7.
    rows = {(g, tag): row(pair, root, rep, branch, g, tag)
            for g in s.GENERATIONS for tag in ("base", "10")}
    if not all(measured(r) for r in rows.values()):
        return dict(status="UNAVAILABLE", reason="missing or blocked extension row")
    a, b = (s.run.fit([rows[g, tag] for g in (4, 5, 6, 7)]) for tag in ("base", "10"))
    checks = [a["alpha"] > 0, b["alpha"] > 0,
              a["power_relative_error"] < a["logarithmic_relative_error"],
              b["power_relative_error"] < b["logarithmic_relative_error"]]
    changes = [s.run.relative(a["alpha"], b["alpha"])]
    missing = False
    for g in (6, 7):
        x, y = rows[g, "base"], rows[g, "10"]
        changes.append(s.run.relative(x["geometry"]["mean_distance"], y["geometry"]["mean_distance"]))
        for key in ("dh", "dw"):
            ax, ay = s.run.exponent(x, key), s.run.exponent(y, key)
            if ax is None or ay is None:
                missing = True
            elif key == "dh":
                checks.extend([ax > 0, ay > 0])
            changes.append(s.run.relative(ax, ay))
    if not all(checks) or any(c is not None and c > .20 for c in changes):
        status = "FAIL"
    elif missing or not s.run.valid_changes(changes):
        status = "UNAVAILABLE"
    else:
        status = "PASS"
    return dict(status=status, base_fit=a, perturbed_fit=b, relative_changes=changes,
                checks=checks, volume_fit_missing=missing)


def interval(values, code):
    values = np.asarray(values, dtype=float)
    if not len(values):
        return None
    boot = s.rng(0, 800, code)
    lo, hi = np.quantile(values[boot.integers(0, len(values), size=(10000, len(values)))].mean(axis=1), [.025, .975])
    return dict(n=len(values), mean=float(values.mean()), min=float(values.min()),
                max=float(values.max()), ci95=[float(lo), float(hi)])


def root_null(pair, g):
    q, epsilon = (v / 100 for v in pair)
    t = (s.TARGETS[g-3] - 2) // 4
    j = np.arange(t)
    return float(np.exp(np.log1p(-12 * (1-q) * epsilon / (6+5*j)).sum()))


def paired(pair, root, g, tag, branch):
    records = []
    for rep in s.HISTORIES:
        x, y = (row(pair, root, rep, b, g, tag) for b in ("candidate", branch))
        if not measured(x) or not measured(y):
            continue
        if branch == "shuffle":
            assert x["D_count"] == y["D_count"]
        record = dict(history=rep, F64=y["bridges"]["F64"] - x["bridges"]["F64"],
                      active_D_share=x["local"]["active_D_share"] - y["local"]["active_D_share"],
                      cumulative_D_share=x["realized_p"] - y["realized_p"],
                      delta=x["local"]["delta"] - y["local"]["delta"])
        if g in (6, 7):
            audits = [s.load_row(s.folder(pair, root, rep, b) / f"g{g}-{tag}-trap.json")
                      for b in ("candidate", branch)]
            if all(audits):
                record["multi_scale"] = {key: audits[1]["F"][key] - val for key, val in audits[0]["F"].items()}
        records.append(record)
    code = s.namespace(pair, root)*1000 + g*100 + 10*s.BRANCHES.index(branch) + (tag == "10")
    result = dict(records=records)
    for key in ("F64", "active_D_share", "cumulative_D_share", "delta"):
        result[key] = interval([r[key] for r in records], code)
    multi = [r["multi_scale"] for r in records if "multi_scale" in r]
    if multi:
        result["multi_scale"] = {key: interval([r[key] for r in multi], code) for key in multi[0]}
    return result


def roots(pair, branch, g):
    records = []
    for rep in s.HISTORIES:
        d, t = (row(pair, root, rep, branch, g, "base") for root in (1, 0))
        if not measured(d) or not measured(t):
            continue
        records.append(dict(history=rep,
                            active=d["local"]["active_D_share"] - t["local"]["active_D_share"],
                            cumulative=d["realized_p"] - t["realized_p"]))
    code = s.namespace(pair, 0)*1000 + g*10 + s.BRANCHES.index(branch)
    output = dict(records=records, balanced_null_active_gap=root_null(pair, g))
    for key in ("active", "cumulative"):
        output[key] = interval([r[key] for r in records], code)
    output["equivalence_screen"] = len(records) == 6 and all(
        -.10 <= output[key]["ci95"][0] <= output[key]["ci95"][1] <= .10 for key in ("active", "cumulative"))
    return output


def main():
    summaries = []
    for pair in s.PAIRS:
        by_branch = {}
        for branch in s.BRANCHES:
            classes = {}
            for root in s.ROOTS:
                gates = {str(rep): gate(pair, root, rep, branch) for rep in s.HISTORIES}
                classes[str(root)] = dict(gates=gates, counts=dict(Counter(g["status"] for g in gates.values())))
            by_branch[branch] = dict(classes=classes,
                                     eligible=all(c["counts"].get("PASS", 0) >= 4 for c in classes.values()),
                                     roots={str(g): roots(pair, branch, g) for g in s.GENERATIONS})
        comparisons = {str(root): {str(g): {tag: {b: paired(pair, root, g, tag, b) for b in s.BRANCHES[1:]}
                                               for tag in ("base", "10")} for g in s.GENERATIONS} for root in s.ROOTS}
        summaries.append(dict(parameters=pair, branches=by_branch, comparisons=comparisons))
    statuses = Counter()
    for task in s.tasks():
        for path in s.expected_paths(*task):
            value = s.load_row(path)
            statuses[value["status"] if value else "PENDING"] += 1
    references = {branch: {str(rep): gate(None, root, rep, branch) for rep in s.HISTORIES}
                  for branch, root in (("pure_d", 1), ("pure_t", 0))}
    output = dict(rows=dict(statuses), expected_rows=2040, pairs=summaries, references=references,
                  protocol_sha256=s.run.hash_file(s.HERE/"PROTOCOL.md"),
                  code_sha256=s.run.hash_file(s.HERE/"successor.py"),
                  summary_code_sha256=s.run.hash_file(s.HERE/"summarize.py"))
    s.run.atomic_json(s.HERE/"cheap-results.json", output)
    print(dict(statuses))
    for item in summaries:
        print(item["parameters"], {b: {"eligible": v["eligible"], "counts": {r: c["counts"] for r, c in v["classes"].items()}}
                                  for b, v in item["branches"].items()})


if __name__ == "__main__":
    main()
