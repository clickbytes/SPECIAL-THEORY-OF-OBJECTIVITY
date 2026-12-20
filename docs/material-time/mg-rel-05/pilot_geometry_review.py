"""Result-blind pilot geometry readouts over an explicit frozen input manifest.

This module never scans campaign data or infers missing jobs from filenames.
The caller supplies a versioned JSON bundle containing only admitted readout
records. Grammar C is deliberately withheld from E5 summary computation.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import numpy as np

SCHEMA = "mgrel05.pilot-geometry-input"
SCHEMA_VERSION = 1
CONDITION_FIELDS = ("q", "epsilon", "a", "b", "kernel", "grammar", "schedule", "initial_graph")
EQUIVALENCE_MARGIN = 0.10
FSS_BETAS = (0.25, 0.5, 1.0)


def _condition(record: dict[str, Any]) -> tuple:
    c = record.get("condition", {})
    return tuple((key, c.get(key)) for key in CONDITION_FIELDS)


def _condition_dict(key: tuple) -> dict[str, Any]:
    return dict(key)


def _finite_size(sizes, values, holdout=-1):
    n = np.asarray(sizes, float); y = np.asarray(values, float)
    if len(n) != len(y) or len(n) < 4 or np.any(n <= 0) or not np.all(np.isfinite(y)):
        return {"status": "UNRESOLVED", "reason": "need >=4 finite paired positive sizes"}
    h = int(holdout) % len(n); mask = np.arange(len(n)) != h; models = []
    for beta in FSS_BETAS:
        x = n[mask] ** -beta
        coef = np.polyfit(x, y[mask], 1)
        prediction = float(np.polyval(coef, n[h] ** -beta))
        models.append({"model": f"y_inf + c/N^{beta:g}", "beta": beta,
                       "training_indices": np.flatnonzero(mask).tolist(), "holdout_index": h,
                       "prediction": prediction, "observed": float(y[h]),
                       "holdout_error": float(y[h] - prediction),
                       "training_rmse": float(np.sqrt(np.mean((np.polyval(coef, x) - y[mask]) ** 2)))})
    return {"status": "COMPUTED", "holdout_index": h, "models": models}


def finite_size_scaling_curves(records):
    """Heldout normalized curves using independent training-only dimensions.

    Fits each global exponent as y_inf + c/N^beta, choosing beta from the frozen
    .25/.5/1 grid by training RMSE. It computes the protocol NP return scale and
    an independent ds-aware return amplitude as a separately reported alternative.
    No identity among dH, ds and dw is imposed.
    """
    grouped = {}; missing = []
    for r in records:
        c=r.get("condition",{}); grammar=c.get("grammar")
        if grammar == "C": continue
        if r.get("status") != "COMPUTED":
            missing.append({"id":r.get("id"),"status":r.get("status","MISSING")});continue
        context=tuple((k,c.get(k)) for k in ("q","epsilon","a","b","kernel","grammar","schedule","initial_graph"))
        key=(context,int(r.get("history",-1)),int(r.get("root",-1)),int(r.get("generation",-1)),
             float(r.get("size",0) or 0),r.get("tag","base"))
        grouped.setdefault(key,{})[r.get("observable")]=r
    contexts=sorted({key[0] for key in grouped},key=str); results=[]
    for context in contexts:
        graphs={key[1:]:row for key,row in grouped.items() if key[0]==context}
        train=[(key,row) for key,row in graphs.items() if key[2]<=6]
        held=[(key,row) for key,row in graphs.items() if key[2]>=7]
        exponents={}; exponent_models={}
        for obs in ("dH","ds","dw"):
            by_size={}
            for key,row in train:
                value=row.get(obs,{}).get("summary_value")
                if value is not None and np.isfinite(value):by_size.setdefault(key[3],[]).append(float(value))
            sizes=np.array(sorted(by_size),float); values=np.array([np.mean(by_size[n]) for n in sizes],float)
            if len(sizes)<3:
                exponent_models[obs]={"status":"UNRESOLVED","reason":"need >=3 distinct training sizes"};continue
            alts=[]
            for beta in FSS_BETAS:
                x=sizes**(-beta);coef=np.polyfit(x,values,1)
                alts.append({"beta":beta,"asymptote":float(coef[1]),"correction":float(coef[0]),
                             "training_rmse":float(np.sqrt(np.mean((np.polyval(coef,x)-values)**2)))})
            best=min(alts,key=lambda a:(a["training_rmse"],a["beta"]))
            exponent_models[obs]={"status":"COMPUTED","selected_beta":best["beta"],"global_exponent":best["asymptote"],"alternatives":alts}
            if best["asymptote"]>0:exponents[obs]=best["asymptote"]
        if not all(k in exponents for k in ("dH","ds","dw")):
            results.append({"condition":dict(context),"status":"UNRESOLVED_GLOBAL_EXPONENTS","exponent_models":exponent_models,
                            "heldout":[],"identity_residual":None});continue
        dH,ds,dw=(exponents[k] for k in ("dH","ds","dw"));residuals=[]
        for key,row in graphs.items():
            vals=[row.get(x,{}).get("summary_value") for x in ("dH","ds","dw")]
            if all(v is not None and np.isfinite(v) and v>0 for v in vals): residuals.append(float(vals[1]-2*vals[0]/vals[2]))
        curves={}
        for key,row in graphs.items():
            size=key[3]; built={}
            for obs in ("dH","ds","dw"):
                raw=row.get(obs,{}).get("raw_curve",{});x=np.asarray(raw.get("x",[]),float);y=np.asarray(raw.get("y",[]),float);mask=np.asarray(raw.get("window",[]),bool)
                if x.shape!=y.shape or mask.shape!=x.shape or np.count_nonzero(mask)<4:continue
                x=x[mask];y=y[mask]
                if obs=="dH": xs=x/size**(1/dH); base=y/size; variants={"volume_over_N":base}
                elif obs=="ds":
                    xs=x/size**(dw/dH);base= y*size
                    independent=y*size**(ds*dw/(2*dH))
                    variants={"return_NP":base,"return_ds_aware":independent}
                else:
                    xs=x/size**(dw/dH);variants={"msd_over_N_2_over_dH":y/size**(2/dH)}
                for name,yy in variants.items():
                    if np.all(np.isfinite(xs)) and np.all(np.isfinite(yy)) and np.all(xs>0) and np.all(yy>0):built[name]={"x":xs.tolist(),"raw_y":yy.tolist()}
            curves[key]=built
        scale_names=("volume_over_N","return_NP","return_ds_aware","msd_over_N_2_over_dH")
        prefactors={};normalized={key:{} for key in curves}
        for name in scale_names:
            vals=[v for key,cur in curves.items() if key[2]<=6 for v in cur.get(name,{}).get("raw_y",[])]
            factor=float(np.sqrt(np.mean(np.square(vals)))) if vals else 0.
            prefactors[name]=factor if factor>0 and len(vals)>=4 else None
            if factor>0:
                for key,cur in curves.items():
                    if name in cur:normalized[key][name]={"x":cur[name]["x"],"y":(np.asarray(cur[name]["raw_y"])/factor).tolist()}
        held_rows=[]
        for key,curves_norm in normalized.items():
            if key[2]<7:continue
            for name,curve in curves_norm.items():
                training=[normalized[k][name] for k in normalized if k[2]<=6 and name in normalized[k]]
                if not training or prefactors.get(name) is None:
                    held_rows.append({"history":key[0],"root":key[1],"generation":key[2],"size":key[3],"tag":key[4],"observable_scale":name,"status":"UNRESOLVED_NO_TRAINING_PREF"});continue
                lo=max([min(curve["x"])] + [min(t["x"]) for t in training]);hi=min([max(curve["x"])] + [max(t["x"]) for t in training])
                if not lo<hi:
                    held_rows.append({"history":key[0],"root":key[1],"generation":key[2],"size":key[3],"tag":key[4],"observable_scale":name,"status":"UNRESOLVED_NO_COMMON_DOMAIN"});continue
                grid=np.geomspace(lo,hi,32)
                def interp(c):return np.exp(np.interp(np.log(grid),np.log(c["x"]),np.log(c["y"])))
                ref=np.mean([interp(t) for t in training],axis=0);obs=interp(curve)
                rel=float(np.sqrt(np.mean((obs-ref)**2))/max(np.sqrt(np.mean(ref**2)),1e-15))
                held_rows.append({"history":key[0],"root":key[1],"generation":key[2],"size":key[3],"tag":key[4],
                    "observable_scale":name,"status":"DESCRIPTIVE_WITHIN_10_PERCENT" if rel<=.10 else "DESCRIPTIVE_OUTSIDE_10_PERCENT",
                    "relative_rmse":rel,"margin":.10,"common_x_domain":[float(lo),float(hi)],"points":32,
                    "normalized_x":grid.tolist(),"training_reference":ref.tolist(),"heldout_prediction":obs.tolist()})
        # Descriptive exponent shift versus finite heldout estimates; no interval means no equivalence claim.
        exponent_checks={}
        for obs,global_value in exponents.items():
            vals=[row.get(obs,{}).get("summary_value") for key,row in held if row.get(obs,{}).get("summary_value") is not None]
            held_mean=float(np.mean(vals)) if vals else None
            rel=None if held_mean is None else abs(held_mean-global_value)/global_value
            exponent_checks[obs]={"training_global":global_value,"heldout_mean":held_mean,"relative_difference":rel,
                "status":"UNRESOLVED_NO_SIMULTANEOUS_INTERVAL" if rel is None else ("DESCRIPTIVE_WITHIN_5_PERCENT" if rel<=.05 else "DESCRIPTIVE_OUTSIDE_5_PERCENT"),"margin":.05}
        results.append({"condition":dict(context),"status":"COMPUTED","training_exponents":exponent_models,
            "global_prefactors":prefactors,"identity_residual_ds_minus_2dH_over_dw":{"n":len(residuals),"mean":float(np.mean(residuals)) if residuals else None,
                "sd":float(np.std(residuals,ddof=1)) if len(residuals)>1 else None,"values":residuals,"interpretation":"reported independently; equality not imposed"},
            "heldout_exponent_checks":exponent_checks,"heldout_curve_checks":held_rows,
            "return_normalization_alternative":{"standard":"N*P(t), x=t/N^(dw/dH)","independent":"N^(ds*dw/(2*dH))*P(t)",
                "comparison":"both reported; independent ds is not replaced by 2*dH/dw"}})
    return {"status":"COMPUTED" if results else "UNRESOLVED","contexts":results,"missing":missing,
            "domain_rule":"exact overlap of transformed fixed-window x domains; no extrapolation; >=4 input fixed-window points per curve",
            "decision_scope":"descriptive pilot scaling readout only; 5% exponents and 10% curve RMSE are point labels, not equivalence tests"}


def _common_curve(a, b):
    """Point RMSE on exact common points after global training-only scaling."""
    ax = np.asarray(a.get("x", []), float); ay = np.asarray(a.get("y", []), float)
    bx = np.asarray(b.get("x", []), float); by = np.asarray(b.get("y", []), float)
    if ax.shape != ay.shape or bx.shape != by.shape or not len(ax) or not len(bx):
        return {"status": "UNRESOLVED", "reason": "invalid normalized curve"}
    if not np.all(np.isfinite(ay)) or not np.all(np.isfinite(by)):
        return {"status": "UNRESOLVED", "reason": "nonfinite curve values"}
    common = np.intersect1d(ax, bx)
    if len(common) < 4: return {"status": "UNRESOLVED", "reason": "fewer than four exact common fixed-window points"}
    ay = ay[np.searchsorted(ax, common)]; by = by[np.searchsorted(bx, common)]
    relative = float(np.sqrt(np.mean((ay - by) ** 2)) / max(np.sqrt(np.mean(ay ** 2)), 1e-15))
    return {"status": "DESCRIPTIVE_WITHIN_MARGIN" if relative <= EQUIVALENCE_MARGIN else "DESCRIPTIVE_OUTSIDE_MARGIN",
            "relative_rmse": relative, "margin": EQUIVALENCE_MARGIN, "points": len(ax),
            "uncertainty": "not computed; point RMSE is not an equivalence test"}


def _e4(records):
    groups: dict[tuple, dict[tuple, dict[int, float]]] = {}
    missing = []
    for r in records:
        key = (_condition(r), r.get("generation"))
        if r.get("status") != "COMPUTED" or r.get("active_D_share") is None:
            missing.append({"id": r.get("id"), "condition": _condition_dict(key[0]),
                            "generation": key[1], "status": r.get("status", "BLOCKED_ACTIVE_SHARE_MISSING")})
            continue
        h = int(r["history"]); root = int(r["root"])
        groups.setdefault(key, {}).setdefault(h, {})[root] = float(r["active_D_share"])
    summaries = []
    for (cond, generation), histories in sorted(groups.items(), key=lambda z: (str(z[0][0]), str(z[0][1]))):
        paired = [(h, roots) for h, roots in histories.items() if set(roots) == {0, 1}]
        gaps = [((2 * v[0] - 1) - (2 * v[1] - 1)) for _, v in paired]
        means = [np.mean([2 * x - 1 for x in roots.values()]) for roots in histories.values()]
        m = np.asarray(means, float); second = float(np.mean(m ** 2)) if len(m) else 0.
        binder = None if second == 0 else float(1 - np.mean(m ** 4) / (3 * second ** 2))
        summaries.append({"condition": _condition_dict(cond), "generation": generation,
            "history_count": len(histories), "paired_history_count": len(paired),
            "root_gap_values": gaps, "mean_root_gap": float(np.mean(gaps)) if gaps else None,
            "order_parameter_mean": float(np.mean(m)) if len(m) else None,
            "order_parameter_variance": float(np.var(m, ddof=1)) if len(m) > 1 else None,
            "binder": binder, "binder_status": "COMPUTED" if binder is not None else "UNRESOLVED_ZERO_SECOND_MOMENT"})
    return {"groups": summaries, "missing": missing}


def _densification(records):
    """Frozen adjacent E4 grid ranking over matched history IDs."""
    cells: dict[tuple, dict[int, dict[int, dict[str, dict[str, Any]]]]] = {}
    for r in records:
        c = r.get("condition", {})
        if r.get("status") != "COMPUTED" or r.get("active_D_share") is None or c.get("q") is None or c.get("epsilon") is None:
            continue
        context=tuple((k,c.get(k)) for k in ("a","b","grammar","schedule","initial_graph"))
        cell = (context,float(c["q"]), float(c["epsilon"]))
        item = cells.setdefault(cell, {}).setdefault(int(r["history"]), {}).setdefault(int(r["root"]), {})
        item[str(c.get("kernel"))] = {"active_D_share": float(r["active_D_share"]), "f64_10": r.get("f64_10")}
    contexts={key[0] for key in cells};candidates=[]
    for context in contexts:
      nodes={(key[1],key[2]) for key in cells if key[0]==context}
      qgrid=sorted({q for q,_ in nodes});egrid=sorted({e for _,e in nodes})
      for q,e in sorted(nodes):
        cell=(context,q,e)
        for q2,e2 in ((q,next((x for x in egrid if x>e),None)),(next((x for x in qgrid if x>q),None),e)):
            if q2 is None or e2 is None: continue
            other=(context,q2,e2)
            if other not in cells: continue
            shared = sorted(set(cells[cell]) & set(cells[other])); scores = []
            for h in shared:
                left, right = cells[cell][h], cells[other][h]
                if 0 not in left or 1 not in left or 0 not in right or 1 not in right: continue
                if any(k not in left[root] or k not in right[root] for root in (0, 1) for k in ("candidate", "shuffle")): continue
                gap0 = (2 * left[0]["candidate"]["active_D_share"] - 1) - (2 * left[1]["candidate"]["active_D_share"] - 1)
                gap1 = (2 * right[0]["candidate"]["active_D_share"] - 1) - (2 * right[1]["candidate"]["active_D_share"] - 1)
                contrast0 = [left[root]["shuffle"]["f64_10"] - left[root]["candidate"]["f64_10"] for root in (0, 1)]
                contrast1 = [right[root]["shuffle"]["f64_10"] - right[root]["candidate"]["f64_10"] for root in (0, 1)]
                if any(x is None for x in contrast0 + contrast1): continue
                delta_f64 = float(np.mean(contrast1) - np.mean(contrast0))
                components = [abs(gap1 - gap0) / EQUIVALENCE_MARGIN, abs(delta_f64) / EQUIVALENCE_MARGIN]
                scores.append(float(np.median(components)))
            if scores:
                candidates.append({"score": float(np.median(scores)), "matched_histories": len(scores),
                    "condition":dict(context),"edge": [[q, e], [float(q2), float(e2)]]})
    candidates.sort(key=lambda x: (-x["score"], x["edge"]))
    return {"status": "COMPUTED" if candidates else "UNRESOLVED", "rule": "median across matched histories of normalized root-gap change and [F64_10(shuffle)-F64_10(candidate)] change; lexicographic ties",
            "selected": candidates[:2], "candidates": candidates}


def _e5(records):
    grouped = {}; missing = []; blind = []
    for r in records:
        c = r.get("condition", {}); grammar = c.get("grammar")
        if grammar == "C":
            blind.append({"id": r.get("id"), "status": "BLIND_NOT_READ"}); continue
        key = (_condition(r), r.get("observable"))
        if r.get("status") != "COMPUTED":
            missing.append({"id": r.get("id"), "condition": _condition_dict(key[0]), "status": r.get("status")}); continue
        grouped.setdefault(key, []).append(r)
    # Fit one pooled RMS prefactor per observable/rule from training generations only.
    pool = {}
    for r in records:
        c = r.get("condition", {}); grammar = c.get("grammar")
        if grammar not in ("A", "B") or int(r.get("generation", 999)) > 6: continue
        raw = r.get("raw_curve", {}); x=np.asarray(raw.get("x", []),float); y=np.asarray(raw.get("y", []),float); w=np.asarray(raw.get("window", []),bool)
        if x.shape != y.shape or w.shape != x.shape: continue
        valid = y[w & np.isfinite(y)]
        pool.setdefault((r.get("observable"),grammar),[]).extend(valid.tolist())
    prefactors = {}
    for key, values in pool.items():
        scale=float(np.sqrt(np.mean(np.square(values)))) if values else 0.
        prefactors[key]=scale if scale>0 and len(values)>=4 else None
    for r in records:
        if r.get("condition",{}).get("grammar") == "C": continue
        key=(r.get("observable"),r.get("condition",{}).get("grammar")); scale=prefactors.get(key)
        raw=r.get("raw_curve",{}); x=np.asarray(raw.get("x", []),float); y=np.asarray(raw.get("y", []),float); w=np.asarray(raw.get("window", []),bool)
        if scale is not None and x.shape==y.shape==w.shape:
            valid=w & np.isfinite(x) & np.isfinite(y)
            r["normalized_curve"]={"x":x[valid].tolist(),"y":(y[valid]/scale).tolist(),"prefactor":scale,
                "training_generations":"<=6","normalization":"one pooled training RMS per observable/rule; no per-graph scale"}
        else: r["curve_status"]="UNRESOLVED_NO_TRAINING_PREFACTOR_OR_FIXED_WINDOW"
    summaries = []
    for (cond, observable), rows in sorted(grouped.items(), key=lambda z: (str(z[0][0]), str(z[0][1]))):
        by_size = {}
        for r in rows:
            if r.get("size") is not None and r.get("summary_value") is not None:
                by_size.setdefault(float(r["size"]), []).append(float(r["summary_value"]))
        sizes = sorted(by_size); vals = [float(np.mean(by_size[n])) for n in sizes]
        fit = _finite_size(sizes, vals) if len(sizes) >= 4 else {"status": "UNRESOLVED", "reason": "need >=4 distinct sizes with finite values"}
        curves = [r["normalized_curve"] for r in rows if r.get("normalized_curve")]
        summaries.append({"condition": _condition_dict(cond), "generations": sorted({r.get("generation") for r in rows}), "observable": observable,
                          "records": len(rows), "finite_size_fit": fit, "curve_count": len(curves),
                          "common_curve_status": "AVAILABLE" if curves else "MISSING_CURVE"})
    comparisons = []
    by_grammar = {}
    for r in records:
        c = r.get("condition", {}); g = c.get("grammar")
        if g in ("A", "B") and r.get("status") == "COMPUTED" and r.get("normalized_curve"):
            condition_without_grammar = tuple((k, c.get(k)) for k in CONDITION_FIELDS if k != "grammar")
            by_grammar.setdefault((g, condition_without_grammar, r.get("observable"), r.get("generation"), r.get("size"), r.get("history"), r.get("root"), r.get("tag")), []).append(r["normalized_curve"])
    keys={(c,o,g,n,h,root,tag) for _,c,o,g,n,h,root,tag in by_grammar}
    for condition, observable, generation, size, history, root, tag in sorted(keys, key=str):
        a = by_grammar.get(("A", condition, observable, generation, size, history, root, tag), []); b = by_grammar.get(("B", condition, observable, generation, size, history, root, tag), [])
        if len(a) == len(b) == 1:
            comparisons.append({"condition_without_grammar": dict(condition), "history": history, "root": root, "tag": tag, "observable": observable, "generation": generation, "size": size, "comparison": _common_curve(a[0], b[0])})
        else:
            comparisons.append({"condition_without_grammar": dict(condition), "history": history, "root": root, "tag": tag, "observable": observable, "generation": generation, "size": size,
                                "comparison": {"status": "UNRESOLVED", "reason": "need one A and one B globally normalized curve"}})
    return {"groups": summaries, "comparisons": comparisons, "missing": missing, "blind": blind,
            "normalization": {"method":"one pooled RMS prefactor per observable and training rule, fitted on generations <=6 and applied unchanged to heldout generations",
                "prefactors":[{"observable":k[0],"grammar":k[1],"value":v,"status":"COMPUTED" if v is not None else "UNRESOLVED"} for k,v in prefactors.items()]}}


def _e6(records):
    rows = [r.get("probe", {}).get("E6", {}) for r in records if r.get("probe")]
    corr = []; cross = []; relax = []; missing = []
    for i, e6 in enumerate(rows):
        c = e6.get("tag_correlation_length", {})
        if c: corr.append({"record_index": i, "status": c.get("status"), "length": c.get("length"), "length_status": c.get("length_status")})
        t = e6.get("transport_crossover", {})
        if t: cross.append({"record_index": i, "status": t.get("status"), "cut_time": t.get("cut_time")})
        r = e6.get("relaxation", {})
        if r: relax.append({"record_index": i, "status": r.get("status"), "gap": r.get("gap"), "residual": r.get("residual")})
    if not rows: missing.append({"status": "MISSING_E6_PROBES"})
    return {"correlation_lengths": corr, "transport_crossovers": cross, "relaxation_gaps": relax, "missing": missing,
            "censored_count": sum(x.get("length_status") == "CENSORED" for x in corr)}


def _e7(records):
    out = []; missing = []
    for i, r in enumerate(records):
        p = r.get("probe", {}).get("propagation")
        if not p:
            missing.append({"id": r.get("id"), "status": "MISSING_E7_PROPAGATION"}); continue
        sources = p.get("sources", {})
        summary = {"record_index": i, "sources": {}}
        for name, source in sources.items():
            waves = source.get("wave", [])
            summary["sources"][name] = {"heat_arrival": source.get("heat_arrival", []),
                "wave_energy_residual_max": max((x.get("relative_energy_residual", 0.) for block in waves for x in block.get("rows", [])), default=None),
                "dt_halving_max": max((x.get("relative_l2_difference", 0.) for x in source.get("dt_halving", [])), default=None)}
        out.append(summary)
    censored = sum(1 for row in out for source in row["sources"].values() for a in source["heat_arrival"] if a.get("censored", 0) > 0)
    return {"records": out, "missing": missing, "source_curve_sets": len(out), "censored_arrival_curves": censored}


def review(bundle: dict[str, Any]) -> dict[str, Any]:
    if bundle.get("schema") != SCHEMA or bundle.get("schema_version") != SCHEMA_VERSION:
        raise ValueError("unsupported pilot geometry input schema")
    records = bundle.get("records")
    if not isinstance(records, list): raise ValueError("records must be a list")
    seen = set(); duplicates = []
    for r in records:
        rid = r.get("id")
        if rid is None: raise ValueError("each record requires a stable id")
        if rid in seen: duplicates.append(rid)
        seen.add(rid)
    expected = bundle.get("expected_ids", [])
    missing_ids = sorted(set(expected) - seen)
    e5_records=[r for r in records if r.get("experiment")=="E5"]
    return {"schema": "mgrel05.pilot-geometry-review", "schema_version": 1,
            "input_ids": len(seen), "duplicate_ids": duplicates, "missing_expected_ids": missing_ids,
            "E4": _e4([r for r in records if r.get("experiment") == "E4"]),
            "E4_densification": _densification([r for r in records if r.get("experiment") == "E4"]),
            "E5": _e5(e5_records),"E5_finite_size_scaling":finite_size_scaling_curves(e5_records),
            "E6": _e6(records), "E7": _e7(records),
            "decision_scope": "pilot method/readout only; no thresholds or decisions learned from these aggregates"}


def write_artifacts(result: dict[str, Any], outdir: Path) -> dict[str, str]:
    """Write stable CSV/JSON phase-map and normalized heldout-curve artifacts."""
    import csv
    outdir.mkdir(parents=True,exist_ok=True); paths={}
    phase_path=outdir/"e4-phase-map.csv"
    with phase_path.open("w",newline="") as f:
        fields=("condition","generation","history_count","paired_history_count","mean_root_gap","order_parameter_mean","order_parameter_variance","binder","binder_status")
        w=csv.DictWriter(f,fieldnames=fields);w.writeheader()
        for row in result.get("E4",{}).get("groups",[]):
            w.writerow({**row,"condition":json.dumps(row["condition"],sort_keys=True),"root_gap_values":None})
    paths["e4_phase_map"]=str(phase_path)
    dense_path=outdir/"e4-densification.json";dense_path.write_text(json.dumps(result.get("E4_densification",{}),indent=2,allow_nan=False)+"\n")
    paths["e4_densification"]=str(dense_path)
    scaling_path=outdir/"e5-finite-size-scaling.json";scaling_path.write_text(json.dumps(result.get("E5_finite_size_scaling",{}),indent=2,allow_nan=False)+"\n")
    paths["e5_finite_size_scaling"]=str(scaling_path)
    e6e7_path=outdir/"e6-e7-aggregate.json";e6e7_path.write_text(json.dumps({"E6":result.get("E6",{}),"E7":result.get("E7",{})},indent=2,allow_nan=False)+"\n")
    paths["e6_e7"]=str(e6e7_path)
    return paths


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="explicit versioned pilot readout bundle JSON")
    parser.add_argument("output", type=Path, help="new review JSON path")
    parser.add_argument("--artifacts-dir", type=Path, help="optional directory for phase map and curve artifacts")
    args = parser.parse_args(argv)
    result = review(json.loads(args.input.read_text()))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n")
    artifacts=write_artifacts(result,args.artifacts_dir) if args.artifacts_dir else {}
    print(json.dumps({"status": "COMPUTED", "output": str(args.output), "records": result["input_ids"],"artifacts":artifacts}))


if __name__ == "__main__":
    main()
