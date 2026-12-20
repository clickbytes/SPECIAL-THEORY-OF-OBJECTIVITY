"""Audit full old/new probe artifacts and exact shared-field compatibility."""
from pathlib import Path
import argparse
import gzip
import json
import math
import sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"next-decision-N-supplement"))

from native import sha,digest,canonical


def difference(a,b,path="",out=None):
    if out is None:
        out=dict(numeric=0,max_abs=0.,mismatches=[])
    if isinstance(a,dict) and isinstance(b,dict):
        if a.keys()!=b.keys():
            out["mismatches"].append((path,"keys",sorted(a.keys()^b.keys())))
        for key in a.keys()&b.keys():
            difference(a[key],b[key],f"{path}.{key}",out)
    elif isinstance(a,list) and isinstance(b,list):
        if len(a)!=len(b):
            out["mismatches"].append((path,"length",len(a),len(b)))
        for i,(x,y) in enumerate(zip(a,b)):
            difference(x,y,f"{path}[{i}]",out)
    elif isinstance(a,float) and isinstance(b,(float,int)):
        out["numeric"]+=1
        error=abs(a-b)
        out["max_abs"]=max(out["max_abs"],error)
        if not math.isfinite(error) or error>1e-10:
            out["mismatches"].append((path,"numeric",a,b))
    elif a!=b:
        out["mismatches"].append((path,"category",a,b))
    return out


def load_result(directory,case,tag,mode,generation=7):
    label=f"case{case}-{tag}-{mode}" if generation==7 else f"case{case}-g{generation}-{tag}-{mode}"
    receipt=json.loads((directory/(label+".receipt.json")).read_bytes())
    if receipt["status"]!="COMPUTED":
        return receipt,None
    path=directory/(label+".json.gz")
    if sha(path)!=receipt["record_sha256"]:
        raise ValueError("archive receipt hash mismatch")
    wrapped=json.loads(gzip.decompress(path.read_bytes()))
    if (wrapped["id"]!=receipt["id"] or wrapped["identity"]!=receipt["identity"]
            or wrapped["id"]!="MG5-D01-R3-X-"+digest(wrapped["identity"])):
        raise ValueError("benchmark artifact identity mismatch")
    return receipt,wrapped["native_compatibility_view"]


def split_record(record):
    core=dict(record)
    core.pop("elapsed_seconds")
    core.pop("corrected_propagation",None)
    e6=dict(core["E6"])
    gap=e6.pop("relaxation")
    core["E6"]=e6
    propagation=dict(core["propagation"])
    e7=propagation.pop("sources")
    core["propagation"]=propagation
    return core,gap,e7


def compare_pair(directory,case,tag,reference_mode="reference",candidate_mode="corrected",generation=7):
    a,old=load_result(directory,case,tag,reference_mode,generation)
    b,new=load_result(directory,case,tag,candidate_mode,generation)
    summary=dict(case=case,tag=tag,reference_status=a["status"],corrected_status=b["status"],
                 reference_seconds=a.get("overall_seconds"),corrected_seconds=b.get("overall_seconds"),
                 reference_peak_kib=a.get("peak_kib"),corrected_peak_kib=b.get("peak_kib"))
    if generation!=7:
        summary["generation"]=generation
    if old is None or new is None:
        return dict(summary,status="INCOMPLETE_PAIR")
    if a["identity"]["source"]!=b["identity"]["source"] or a["identity"]["seed_words"]!=b["identity"]["seed_words"]:
        raise ValueError("paired fixture or probe seed mismatch")
    old_core,old_gap,old_e7=split_record(old)
    new_core,new_gap,new_e7=split_record(new)
    core_exact=canonical(old_core)==canonical(new_core)
    e7=difference(old_e7,new_e7)
    old_values=old_gap.get("eigenvalues",[])
    old_positive=old_gap.get("gap")
    old_residuals=old_gap.get("residuals",[])
    old_gap_admissible=(old_gap.get("status")=="COMPUTED" and old_positive is not None
                        and len(old_values)>=2 and len(old_residuals)>=2 and old_positive>0
                        and abs(old_values[0])<min(1e-12,1e-4*old_positive)
                        and max(old_residuals[:2])<min(1e-10,1e-4*old_positive))
    verified=new_gap.get("status")=="NUMERIC_INDEX_BRACKET"
    gap_comparison=None
    matched_gap=True
    if reference_mode=="gap_only":
        matched_gap=(old_gap.get("status")==new_gap.get("status")=="NUMERIC_INDEX_BRACKET"
                     and abs(old_gap["gap"]/new_gap["gap"]-1)<=1e-7)
        summary.update(reference_mode=reference_mode,candidate_mode=candidate_mode,
                       matched_n02_gap=bool(matched_gap),
                       matched_gap_relative_difference=abs(old_gap["gap"]/new_gap["gap"]-1) if matched_gap else None)
    if old_gap_admissible and verified:
        gap_comparison=abs(old_gap["gap"]/new_gap["gap"]-1)
    corrected=new["corrected_propagation"]
    checks=[row["mass_check"] for item in corrected["sources"].values() for row in item["heat"]]
    return dict(summary,status="PASS" if core_exact and not e7["mismatches"] and verified and matched_gap else "HELD",
                core_exact=core_exact,old_core_sha256=digest(old_core),new_core_sha256=digest(new_core),
                core_differences=None if core_exact else difference(old_core,new_core),
                legacy_propagation=e7,old_gap_status=old_gap.get("status"),
                old_gap_metadata_admissible=bool(old_gap_admissible),new_gap_status=new_gap.get("status"),
                old_gap_relative_difference=gap_comparison,max_heat_mass_error=max(x["relative_mass_error"] for x in checks),
                total_clipped_negative_mass=sum(x["clipped_negative_mass"] for x in checks),
                overall_wall_ratio=a["overall_seconds"]/b["overall_seconds"],
                full_job_ratio=a["timing"]["full_native_job_interface_seconds"]/b["timing"]["full_native_job_interface_seconds"],
                old_archive_bytes=a["compressed_bytes"],new_archive_bytes=b["compressed_bytes"])


def compare_cache(directory,case,tag):
    a,old=load_result(directory,case,tag,"corrected")
    b,new=load_result(directory,case,tag,"cached")
    shared=compare_pair(directory,case,tag,"corrected","cached")
    if old is None or new is None:
        return shared
    corrected=difference(old["corrected_propagation"],new["corrected_propagation"])
    old_gap=old["E6"]["relaxation"];new_gap=new["E6"]["relaxation"]
    gap_agreement=(old_gap["status"]==new_gap["status"]=="NUMERIC_INDEX_BRACKET"
                   and abs(old_gap["gap"]/new_gap["gap"]-1)<=1e-7)
    stats=b["distance_cache"];bounded=(stats["peak_entries"]<=32 and stats["peak_cache_bytes"]<=32*b["n"]*4
                                       and stats["uniform_cache_cleared"])
    shared.update(corrected_propagation=corrected,gap_agreement=bool(gap_agreement),distance_cache=stats,
                  bounded_cache=bool(bounded),
                  status="PASS" if shared["status"]=="PASS" and not corrected["mismatches"] and gap_agreement and bounded else "HELD")
    return shared


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--directory",type=Path,required=True)
    p.add_argument("--case",type=int,required=True)
    p.add_argument("--tag",required=True)
    p.add_argument("--output",type=Path,required=True)
    p.add_argument("--candidate-mode",choices=("corrected","cached"),default="corrected")
    p.add_argument("--reference-mode",choices=("reference","gap_only"),default="reference")
    p.add_argument("--cache-only",action="store_true")
    p.add_argument("--generation",type=int,choices=(3,4,5,6,7),default=7)
    args=p.parse_args()
    result=compare_cache(args.directory,args.case,args.tag) if args.cache_only else compare_pair(args.directory,args.case,args.tag,reference_mode=args.reference_mode,candidate_mode=args.candidate_mode,generation=args.generation)
    if args.output.exists():
        raise ValueError("comparison evidence already exists")
    args.output.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    print(json.dumps({key:result.get(key) for key in ("case","tag","status","core_exact","old_gap_status",
                                                   "new_gap_status","overall_wall_ratio","full_job_ratio")}))
