"""Metadata-only E5 family50 trace manifest count projection.

Reads only PILOT-RELEASE.json and family50-matching lines from its two task
ledgers. It never opens state, graph, probe, family51, or family52 artifacts.
"""
from __future__ import annotations
import hashlib,json,subprocess
from collections import Counter
from pathlib import Path

HERE=Path(__file__).resolve().parent
def _sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def _f50_rows(path):
    text=subprocess.check_output(["rg",'"family": 50',str(path)],text=True)
    return [json.loads(line) for line in text.splitlines()]
def _hash_ids(rows):return hashlib.sha256(("\n".join(sorted(r["id"] for r in rows))+"\n").encode()).hexdigest()
def project():
    release_path=HERE/"PILOT-RELEASE.json";release=json.loads(release_path.read_text())
    ledgers={}
    for name in ("tasks.jsonl","tasks-addendum.jsonl"):
        path=HERE/name;actual=_sha(path);expected=next(x["sha256"] for x in release["ledger_files"] if x["path"]==name)
        if actual!=expected:raise ValueError(f"release ledger hash mismatch: {name}")
        f50=_f50_rows(path);probes=[r for r in f50 if r.get("kind")=="probe" and "E5" in r.get("experiments",[])]
        selected=[r for r in probes if r["task"].get("grammar") in ("TD","B") and r["task"].get("kernel")=="candidate" and r.get("tag")=="base"]
        combos=Counter(((r["task"].get("schedule") or "uniform_edge"),(r["task"].get("initial_graph") or "single_edge")) for r in selected)
        ledgers[name]={"sha256":actual,"family50_ledger_rows":len(f50),"family50_E5_probe_rows":len(probes),
            "selected_candidate_base_rows":len(selected),"selected_id_sha256":_hash_ids(selected),
            "generation_counts":dict(sorted(Counter(r["generation"] for r in selected).items())),
            "grammar_counts":dict(Counter(r["task"]["grammar"] for r in selected)),
            "schedule_initial_counts":{"|".join(k):v for k,v in sorted(combos.items())},
            "selected_task_ids":sorted(r["id"] for r in selected)}
    current=sum(x["selected_candidate_base_rows"] for x in ledgers.values())
    result={"schema":"mgrel05.e5-trace-manifest-metadata-projection","schema_version":1,
        "release_id":release["release_id"],"release_stage":release["stage"],"release_json_sha256":_sha(release_path),
        "scope":"metadata only; family50 matching task rows only; no state, outcome, graph, family51 or family52 artifact reads",
        "selection":{"experiments":["E5"],"actual_ledger_grammar_labels":["TD","B"],"kernel":"candidate","tag":"base",
            "history_range":[201,208],"roots":[0,1],"generation_range_present":[3,7],
            "baseline_defaults":{"schedule":"uniform_edge","initial_graph":"single_edge"}},
        "ledgers":ledgers,"current_selected_rows_across_release":current,
        "proposed_narrow_core_rows":{"rows":160,"formula":"2 ledger grammar labels × 8 histories × 2 roots × 5 released generations × 1 candidate × 1 base tag"},
        "proposed_all_released_schedule_initial_cells":{"rows":960,"formula":"six schedule×initial cells × 160 rows each"},
        "missing_future_generations":{"g8_rows_for_narrow_core":32,"g8_rows_for_all_six_cells":192,
            "g9_rows_for_narrow_core":32,"g9_rows_for_all_six_cells":192,
            "status":"not present in frozen pilot task ledgers; future proposal only"},
        "superseded_prior_projection":{"rows":192,"scope":"narrow core through g8","status":"SUPERSEDED by current frozen g3-g7 narrow core count of 160"},
        "protocol_label_alias":{"ledger_label":"TD","protocol_label":"A","status":"VERIFIED_GENEALOGY_ALIAS","basis":"models.json A and legacy mechanisms.mg4.run.GADGETS['T'][0] have the same T/D edge lists; campaign.py routes TD through m.TD"},
        "completion_status":"NOT_READ; counts indicate task-ledger presence only, not verified or completed outputs",
        "real_trace_jobs_run":0,"manifest_released":False}
    return result
def main():
    result=project();path=HERE/"e5-trace-family50-metadata-projection.json";path.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    print(json.dumps({"output":str(path),"sha256":_sha(path),"selected_rows":result["current_selected_rows_across_release"]},indent=2))
if __name__=="__main__":main()
