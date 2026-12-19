"""Finite-size geometry comparison with held-out largest-size predictions."""
from pathlib import Path
import hashlib
import json

import numpy as np

HERE = Path(__file__).resolve().parent
DATA = HERE/"data/b0.5-l1"
SIZES = np.array([174,1038,6222,37326])
HISTORIES = tuple(range(51,59))
VARIANTS = ("C0","C1","C2","C3","C4")
SEED = [20261220,3,1,0,902]


def block_bootstrap(values):
    values=np.asarray(values)
    index=np.random.default_rng(np.random.SeedSequence(SEED)).integers(len(values),size=(10000,len(values)))
    means=values[index].mean(axis=1)
    return {"histories":len(values),"mean":float(values.mean()),
            "95_percentile_interval":np.quantile(means,[.025,.975]).tolist()}


def metric_values(row):
    g=row["full_geometry"]
    d=g["distance_diffusion"]
    plateau=g["spectrum"].get("plateau",{})
    bridge=g["bridges"]
    modes=g["modes"]
    result={"L":d["mean_distance"],"L_source_se":d["source_se"],
            "dH":d["dh"]["exponent"] if d["dh"] else None,
            "dw":d["dw"]["exponent"] if d["dw"] else None,
            "F16":bridge["F16"],"F64":bridge["F64"],
            "bridge_count":bridge["count"],
            "bridge_min_conductance":min(bridge["conductances"]) if bridge["conductances"] else None,
            "spectral_sweep_conductance":modes.get("spectral_sweep_conductance"),
            "plateau_octaves":plateau.get("octaves"),"plateau_ds":plateau.get("median"),
            "mode8_status":modes.get("8",{}).get("status"),"mode16_status":modes.get("16",{}).get("status")}
    for rank in ("8","16"):
        result[f"PR{rank}"]=modes.get(rank,{}).get("PR")
        result[f"mode{rank}_trap64_share"]=modes.get(rank,{}).get("trap_share",{}).get("64")
    if result["dH"] is not None and result["dw"] and result["plateau_ds"] is not None:
        result["2dH_over_dw"]=2*result["dH"]/result["dw"]
        result["ds_minus_2dH_over_dw"]=result["plateau_ds"]-result["2dH_over_dw"]
    else:
        result["2dH_over_dw"]=result["ds_minus_2dH_over_dw"]=None
    return result


def distance_scaling(rows):
    x=np.log(SIZES)
    y=np.array([r["L"] for r in rows])
    power,cov=np.polyfit(x[:3],np.log(y[:3]),1,cov=True)
    log_fit=np.polyfit(x[:3],y[:3],1)
    power_prediction=float(np.exp(np.polyval(power,x[3])))
    log_prediction=float(np.polyval(log_fit,x[3]))
    return {"alpha":float(power[0]),"alpha_fit_se":float(np.sqrt(cov[0,0])),
            "power_prediction":power_prediction,"log_prediction":log_prediction,
            "observed_largest":float(y[3]),
            "power_relative_error":float(abs(power_prediction-y[3])/y[3]),
            "log_relative_error":float(abs(log_prediction-y[3])/y[3])}


def run():
    rows={}
    for variant in VARIANTS:
        for history in HISTORIES:
            for n in SIZES:
                path=DATA/str(history)/variant/f"{n}.json"
                row=json.loads(path.read_text())
                if row["full_geometry_status"]=="COMPUTED":
                    rows[variant,history,int(n)]=metric_values(row)
    fits=[]
    for variant in VARIANTS:
        for history in HISTORIES:
            keys=[(variant,history,int(n)) for n in SIZES]
            if all(key in rows for key in keys):
                fits.append({"variant":variant,"history":history,**distance_scaling([rows[key] for key in keys])})
    fit_summary={}
    for variant in VARIANTS:
        selected=[f for f in fits if f["variant"]==variant]
        if selected:
            fit_summary[variant]={key:block_bootstrap([r[key] for r in selected])
                                  for key in ("alpha","power_relative_error","log_relative_error")}
            fit_summary[variant]["power_better_count"]=sum(r["power_relative_error"]<r["log_relative_error"] for r in selected)
    pairs=[]
    paired_summary={}
    for n in SIZES:
        comparisons={}
        for history in HISTORIES:
            a,b=rows.get(("C1",history,int(n))),rows.get(("C2",history,int(n)))
            if a is None or b is None:
                continue
            differences={key:a[key]-b[key] for key in a if isinstance(a[key],(int,float)) and isinstance(b.get(key),(int,float))}
            pairs.append({"n":int(n),"history":history,"C1_minus_C2":differences})
            for key,delta in differences.items():
                comparisons.setdefault(key,[]).append(delta)
        paired_summary[str(n)]={key:block_bootstrap(values) for key,values in comparisons.items()}
    report={"status":"COMPUTED" if len(rows)==160 else "OPEN","model_id":"MG2-SPIN-GROWTH",
            "seed":SEED,"bootstrap_replicates":10000,"source_records":len(rows),
            "fits":fits,"distance_scaling_summary":fit_summary,"paired_geometry":pairs,
            "paired_geometry_summary_C1_minus_C2":paired_summary,
            "observations":[{"variant":key[0],"history":key[1],"n":key[2],**r} for key,r in rows.items()],
            "code_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    (HERE/"geometry-results.json").write_text(json.dumps(report,indent=2,allow_nan=False)+"\n")
    for variant,summary in fit_summary.items():
        print(variant,summary)


if __name__=="__main__":
    run()
