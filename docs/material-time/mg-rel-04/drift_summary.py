"""Whole-history summaries of composition and integrated conditional drift."""
import successor as s
from summarize import row, measured, interval, root_null


def main():
    groups = []
    for pair in s.PAIRS:
        for branch in s.BRANCHES:
            for g in (6, 7):
                for root in s.ROOTS:
                    records = []
                    for rep in s.HISTORIES:
                        value = row(pair, root, rep, branch, g, "base")
                        if not measured(value):
                            continue
                        local = value["local"]
                        records.append(dict(history=rep, active=local["active_D_share"], cumulative=value["realized_p"],
                                            delta=local["delta"], F64=value["bridges"]["F64"],
                                            **{key: local["cumulative_drift"][key] for key in ("interface", "innovation", "realized")},
                                            residual=local["drift_residual"]))
                    code = s.namespace(pair, root)*1000 + g*100 + 10*s.BRANCHES.index(branch) + 1
                    fields = {key: interval([r[key] for r in records if r[key] is not None], code)
                              for key in ("active", "cumulative", "delta", "F64", "interface", "innovation", "realized", "residual")}
                    groups.append(dict(pair=pair, branch=branch, generation=g, root=root, records=records,
                                       balanced_null_active_root_gap=root_null(pair, g), **fields))
    s.run.atomic_json(s.HERE/"drift-summary.json", dict(groups=groups, code_sha256=s.run.hash_file(s.HERE/"drift_summary.py")))
    for item in groups:
        if item["generation"] == 7 and item["branch"] in ("candidate", "balanced", "identity"):
            print(item["pair"], item["branch"], item["root"], {k: item[k]["mean"] if item[k] else None for k in ("active", "cumulative", "delta", "interface", "innovation", "realized", "residual")})


if __name__ == "__main__":
    main()
