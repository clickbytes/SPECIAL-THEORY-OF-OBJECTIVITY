"""Paired whole-history uncertainty for the primary matched perturbation controls."""
from pathlib import Path
import hashlib
import json

import numpy as np

HERE = Path(__file__).resolve().parent
DATA = HERE/"data/b0.5-l1"
HISTORIES = tuple(range(51,59))
SEED = [20261220,3,1,0,901]


def bootstrap(values):
    values = np.asarray(values)
    index = np.random.default_rng(np.random.SeedSequence(SEED)).integers(len(values),size=(10000,len(values)))
    means = values[index].mean(axis=1)
    return {"n": len(values),"mean":float(values.mean()),"range":[float(values.min()),float(values.max())],
            "95_percentile_interval":np.quantile(means,[.025,.975]).tolist()}


def run():
    rows = []
    summary = {}
    for energy in ("False","True"):
        for fraction in ("0.0","0.02","0.1","0.25"):
            paired = []
            for history in HISTORIES:
                records = []
                for variant in ("C1","C2"):
                    path = DATA/str(history)/variant/"37326.json"
                    row = json.loads(path.read_text())
                    r = row.get("robustness",{}).get(energy,{}).get(fraction,{})
                    if "basic_geometry" in r:
                        g = r["basic_geometry"]
                        records.append({"variant":variant,"F64":g["bridges"]["F64"],
                                        "mean_distance":g["mean_distance"],"dh":g["dh"],
                                        "perturbation":r["perturbation"],"snapshot_sha256":r["snapshot_sha256"]})
                if len(records)==2:
                    a,b=records
                    pair = {"history":history,"energy_accepted":energy=="True","fraction":float(fraction),
                            "C1":a,"C2":b,"F64_improvement":b["F64"]-a["F64"],
                            "distance_difference_C1_minus_C2":a["mean_distance"]-b["mean_distance"]}
                    paired.append(pair)
                    rows.append(pair)
            if paired:
                summary[f"{energy}/{fraction}"] = {"paired_histories":len(paired),
                           "F64_improvement":bootstrap([r["F64_improvement"] for r in paired]),
                           "distance_difference":bootstrap([r["distance_difference_C1_minus_C2"] for r in paired])}
    full_pairs = all(summary.get(f"{a}/0.1",{}).get("paired_histories")==8 for a in ("False","True"))
    fail = full_pairs and all(summary[f"{a}/0.1"]["F64_improvement"]["95_percentile_interval"][1]<.1
                              for a in ("False","True"))
    report = {"model_id":"MG2-SPIN-GROWTH","status":"COMPUTED", "seed":SEED,"bootstrap_replicates":10000,
              "paired_rows":rows,"bootstrap_summary":summary,
              "robustness_F64_improvement_screen":"REFUTED" if fail else "OPEN",
              "code_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    (HERE/"robustness-results.json").write_text(json.dumps(report,indent=2)+"\n")
    for a in ("False","True"):
        print(a,summary.get(f"{a}/0.1"))


if __name__=="__main__":
    run()
