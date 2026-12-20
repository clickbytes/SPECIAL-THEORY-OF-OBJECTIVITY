"""Illustrative full-workload arithmetic, not an actual queue ETA."""
import json
from pathlib import Path
from compare import HERE,sha


def calculate():
    directory=HERE/"evidence"
    coverage_path=HERE/"coverage-evidence/coverage-summary.json"
    coverage=json.loads(coverage_path.read_bytes())
    rows=[];sources={}
    for g in (3,4,5,6,7):
        stem=f"case0-g{g}-base-" if g!=7 else "case0-base-"
        paths={mode:directory/(stem+mode+".receipt.json") for mode in ("reference","cached")}
        a,b=[json.loads(paths[mode].read_bytes()) for mode in ("reference","cached")]
        pair_path=directory/(stem+"reference-cached-comparison.json")
        pair=json.loads(pair_path.read_bytes())
        assert pair["status"]=="PASS" and pair["core_exact"] and not pair["legacy_propagation"]["mismatches"]
        count=coverage["counts"]["generation"][str(g)]
        values=dict(g=g,n=a["n"],ledger_ids=count,old_attempt_s=a["overall_seconds"],cached_s=b["overall_seconds"],
                    old_gap_status=a["relaxation"]["status"],old_gap_metadata_admissible=pair["old_gap_metadata_admissible"],
                    new_gap_status=b["relaxation"]["status"],old_gap_s=a["stages"]["_relaxation"]["seconds"],
                    new_gap_s=b["stages"]["_relaxation"]["seconds"])
        values["old_attempt_scenario_hours"]=count*values["old_attempt_s"]/3600
        values["cached_scenario_hours"]=count*values["cached_s"]/3600
        values["old_stage_subtraction_hours"]=count*(values["old_attempt_s"]-values["old_gap_s"])/3600
        values["cached_stage_subtraction_hours"]=count*(values["cached_s"]-values["new_gap_s"])/3600
        rows.append(values)
        for path in (*paths.values(),pair_path):
            sources[path.name]=sha(path)
    totals={key:sum(row[key] for row in rows) for key in
            ("ledger_ids","old_attempt_scenario_hours","cached_scenario_hours",
             "old_stage_subtraction_hours","cached_stage_subtraction_hours")}
    sync_paths=[directory/f"case1-base-{mode}.receipt.json" for mode in ("reference","cached")]
    sync=[json.loads(path.read_bytes()) for path in sync_paths]
    for path in sync_paths:
        sources[path.name]=sha(path)
    exact=[]
    for case in (0,1):
        path=directory/f"case{case}-base-gap-certificate.json"
        data=json.loads(path.read_bytes())
        exact.append(dict(case=case,status=data["exact_status"],
                          certificate_seconds=sum(e.get("seconds",0.) for e in data["endpoints"]),
                          fast_candidate_seconds=data["fast_candidate"]["seconds"],n02_seconds=data["n02_seconds"]))
        sources[path.name]=sha(path)
    out=dict(status="ILLUSTRATIVE_SINGLE_HISTORY_CELLS_NO_ETA",assumption="Each released size has the same measured wall as case0 B uniform single-edge root0 base; failed original gap costs included, no completed-gap equivalence",
             rows=rows,totals=totals,source_sha256=sources,coverage_sha256=sha(coverage_path),
             g7_two_schedule_range=dict(old_attempt_s=[min(rows[-1]["old_attempt_s"],sync[0]["overall_seconds"]),
                                                           max(rows[-1]["old_attempt_s"],sync[0]["overall_seconds"])],
                                        cached_s=[min(rows[-1]["cached_s"],sync[1]["overall_seconds"]),
                                                  max(rows[-1]["cached_s"],sync[1]["overall_seconds"])]),
             exact_certificate_calibration=exact)
    return out


if __name__=="__main__":
    import sys
    result=calculate()
    if len(sys.argv)>1:
        target=Path(sys.argv[1])
    else:
        target=HERE/"workload-scenario.json"
    if target.exists():
        raise ValueError("scenario already exists")
    target.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    print(result["totals"],result["g7_two_schedule_range"],result["exact_certificate_calibration"])
