"""Audit and summarize every paired D01-R2 supplemental result."""
import argparse
import csv
import json
from pathlib import Path
from collections import Counter

from native import HERE,sha,digest
import supplement as s


def write_csv(path,rows):
    with path.open("w") as stream:
        writer=csv.DictWriter(stream,fieldnames=list(rows[0]),lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def archived(archive):
    archive=Path(archive).resolve()
    manifest=json.loads((archive/"manifest.json").read_bytes())
    manifest_sha=sha(archive/"manifest.json")
    assert manifest_sha==(archive/"manifest.sha256").read_text().strip()
    assert manifest_sha==sha(HERE/"admission-evidence/manifest.json")
    assert sha(archive/"tasks.jsonl")==manifest["task_sha256"]
    assert sha(archive/"tasks.jsonl")==sha(HERE/"admission-evidence/tasks.jsonl")
    tasks=[json.loads(line) for line in (archive/"tasks.jsonl").read_text().splitlines()]
    assert len(tasks)==8
    results={}
    incomplete=[]
    for task in tasks:
        ident=task["identity"]
        probe=ident["native"]["native_probe_id"]
        id=task["id"]
        assert id==s.PREFIX+digest(ident)
        try:
            state=s.validate_state(archive,task,manifest_sha)
            result=s.validate_result(archive,task,manifest_sha)
            assert state is not None and result is not None
            assert state["status"]=="COMPUTED" and state["attempt_id"]==result["attempt_id"]
            assert state["result_sha256"]==sha(archive/"results"/(id+".json"))
        except (ValueError,TypeError,KeyError,OSError,AssertionError) as error:
            incomplete.append(dict(id=id,probe=probe,reason=repr(error)))
            continue
        assert result["observation"]["source_reference_graph_sha256"]==ident["source_reference"]["graph_sha256"]
        assert result["observation"]["supplement_source_policy"]==s.CONFIG["source_policy"]
        root=int(probe.split("-r")[1].split("-")[0])
        key=(ident["native"]["generation"],root,ident["native"]["tag"])
        assert key not in results
        results[key]=(ident,result)
    return manifest_sha,results,incomplete


def compare_rows(results):
    heat=[];tail=[];wave=[];arrivals=[];energy_diagnostics=[]
    for g in (6,7):
        for root in (0,1):
            if (g,root,"base") not in results or (g,root,"10") not in results:
                continue
            id0,r0=results[(g,root,"base")]
            id1,r1=results[(g,root,"10")]
            assert id0["source_ids"]==id1["source_ids"] and id0["seed_words"]==id1["seed_words"]
            sources0=r0["observation"]["sources"]; sources1=r1["observation"]["sources"]
            for name in sorted(sources0):
                a=sources0[name]; b=sources1[name]
                key=dict(g=g,root=root,source_class=name,source_vertex=a["source_vertex"])
                assert a["source_vertex"]==b["source_vertex"]
                for x,y in zip(a["heat"],b["heat"]):
                    assert x["time"]==y["time"]
                    for q in ("0.5","0.9","0.99"):
                        p=x["probability_mass"]["quantile_radius"][q]; z=y["probability_mass"]["quantile_radius"][q]
                        p_old=x["squared_field"]["quantile_radius"][q]; z_old=y["squared_field"]["quantile_radius"][q]
                        heat.append(dict(**key,time=x["time"],quantile=q,base_probability_radius=p,disturbed_probability_radius=z,
                                         delta_probability_radius=z-p,base_squared_field_radius=p_old,
                                         disturbed_squared_field_radius=z_old,delta_squared_field_radius=z_old-p_old))
                    for metric in ("probability_mass","squared_field"):
                        for t,value in x[metric]["tail_fraction"].items():
                            other=y[metric]["tail_fraction"][t]
                            tail.append(dict(**key,time=x["time"],measure=metric,threshold=t,
                                             base=value,disturbed=other,delta=other-value))
                for x,y in zip(a["wave"],b["wave"]):
                    assert (x["kappa"],x["dt"])==(y["kappa"],y["dt"])
                    for p,z in zip(x["rows"],y["rows"]):
                        assert p["time"]==z["time"]
                        energy_diagnostics.append(dict(**key,time=p["time"],kappa=x["kappa"],dt=x["dt"],
                            base_centered_error=p["centered_relative_energy_error"],
                            disturbed_centered_error=z["centered_relative_energy_error"],
                            base_legacy_error=abs(p["legacy_half_step_energy"]-p["energy0"])/p["energy0"],
                            disturbed_legacy_error=abs(z["legacy_half_step_energy"]-z["energy0"])/z["energy0"]))
                        for q in ("0.5","0.9","0.99"):
                            for metric in ("centered_energy_quantile_radius","legacy_energy_quantile_radius"):
                                m=p[metric][q]; n=z[metric][q]
                                wave.append(dict(**key,time=p["time"],kappa=x["kappa"],dt=x["dt"],
                                                 measure=metric,quantile=q,base=m,disturbed=n,delta=n-m))
                            m=p["amplitude"]["quantile_radius"][q]; n=z["amplitude"]["quantile_radius"][q]
                            wave.append(dict(**key,time=p["time"],kappa=x["kappa"],dt=x["dt"],
                                             measure="amplitude_squared_radius",quantile=q,base=m,disturbed=n,delta=n-m))
                    for p,z in zip(x["amplitude_arrivals"],y["amplitude_arrivals"]):
                        append_arrival(arrivals,key,"wave_amplitude",p,z,kappa=x["kappa"],dt=x["dt"])
                for metric in ("heat_probability_arrivals","heat_amplitude_arrivals"):
                    for p,z in zip(a[metric],b[metric]):
                        append_arrival(arrivals,key,metric,p,z,kappa=None,dt=None)
    return heat,tail,wave,arrivals,energy_diagnostics


def append_arrival(rows,key,metric,a,b,*,kappa,dt):
    assert a["threshold"]==b["threshold"] and a["right_censor_time"]==b["right_censor_time"]
    rows.append(dict(**key,measure=metric,kappa=kappa,dt=dt,threshold=a["threshold"],
                     base_detected=a["detected"],disturbed_detected=b["detected"],delta_detected=b["detected"]-a["detected"],
                     base_censored=a["censored"],disturbed_censored=b["censored"],
                     base_initial=a["intervals"][0]["count"],disturbed_initial=b["intervals"][0]["count"],
                     final_time=a["right_censor_time"]))


def summarize(results,heat,tail,wave,arrivals,energy,incomplete):
    checks=[row["mass_check"] for _,result in results.values()
            for source in result["observation"]["sources"].values() for row in source["heat"]]
    active=[row for row in heat if row["time"]>0]
    pdelta=[row["delta_probability_radius"] for row in active]
    sqdelta=[row["delta_squared_field_radius"] for row in active]
    measure_delta=[row[f"{tag}_probability_radius"]-row[f"{tag}_squared_field_radius"]
                   for row in active for tag in ("base","disturbed")]
    centered=[x for x in wave if x["measure"]=="centered_energy_quantile_radius" and x["time"]>0]
    legacy=[x for x in wave if x["measure"]=="legacy_energy_quantile_radius" and x["time"]>0]
    pairs_energy=[centered[i][tag]-legacy[i][tag] for i in range(len(centered)) for tag in ("base","disturbed")]
    def deltas(values):
        return dict(n=len(values),negative=sum(v<0 for v in values),zero=sum(v==0 for v in values),
                    positive=sum(v>0 for v in values),max_abs=max(map(abs,values),default=0))
    by_dt={}
    for dt in (.125,.0625):
        e=[r for r in energy if r["dt"]==dt]
        by_dt[str(dt)]={name:max((r[name] for r in e),default=None) for name in
                       ("base_centered_error","disturbed_centered_error","base_legacy_error","disturbed_legacy_error")}
    return dict(result_count=len(results),pair_count=len(heat)//(3*5*3),incomplete=incomplete,
                total_solver_seconds=sum(result["seconds"] for _,result in results.values()),
                max_peak_kib=max((result["peak_kib"] for _,result in results.values()),default=None),
                mass_checks=len(checks),max_relative_mass_error=max((c["relative_mass_error"] for c in checks),default=None),
                total_clipped_negative_mass=sum(c["clipped_negative_mass"] for c in checks),
                probability_minus_squared_radius=deltas(measure_delta),
                paired_probability_radius=deltas(pdelta),paired_squared_radius=deltas(sqdelta),
                paired_centered_wave_energy_radius=deltas([r["delta"] for r in centered]),
                centered_minus_legacy_energy_radius=deltas(pairs_energy),
                arrival_count_difference_by_measure={metric:deltas([r["delta_detected"] for r in arrivals if r["measure"]==metric])
                                                     for metric in sorted({r["measure"] for r in arrivals})},
                energy_error_max_by_dt=by_dt,heat_rows=len(heat),tail_rows=len(tail),wave_rows=len(wave),
                energy_diagnostic_rows=len(energy),arrival_rows=len(arrivals))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--archive",required=True)
    p.add_argument("--output",type=Path,required=True)
    args=p.parse_args()
    manifest_sha,results,incomplete=archived(args.archive)
    heat,tail,wave,arrivals,energy=compare_rows(results)
    summary=summarize(results,heat,tail,wave,arrivals,energy,incomplete)
    summary["manifest_sha256"]=manifest_sha
    receipt_dir=Path(args.archive).resolve().parent
    receipts={stage:json.loads((receipt_dir/f"{stage}.json").read_bytes())
              for stage in ("run","audit","resume","report")}
    summary["command_receipts"]={stage:dict(counts=value["counts"],actions=value.get("actions"))
                                for stage,value in receipts.items()}
    for key,ident_result in results.items():
        ident,result=ident_result
        for stage in ("audit","resume","report"):
            row=next(row for row in receipts[stage]["rows"] if row["id"]==result["id"])
            assert row["status"]=="COMPUTED"
            assert row["result_sha256"]==sha(Path(args.archive)/"results"/(result["id"]+".json"))
    args.output.mkdir(exist_ok=True)
    for name,rows in (("paired-heat.csv",heat),("paired-heat-tail.csv",tail),("paired-wave.csv",wave),
                      ("arrivals.csv",arrivals),("energy-diagnostics.csv",energy)):
        if rows:
            write_csv(args.output/name,rows)
    (args.output/"summary.json").write_text(json.dumps(summary,indent=2,allow_nan=False)+"\n")
    print(json.dumps(summary,indent=2))


if __name__=="__main__":
    main()
