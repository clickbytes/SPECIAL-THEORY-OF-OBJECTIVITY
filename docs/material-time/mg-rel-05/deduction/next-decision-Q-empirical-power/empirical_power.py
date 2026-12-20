"""Full E1 prospective empirical-block power calculation, outside the release."""
import argparse
import hashlib
import json
from pathlib import Path
import resource
import sys
import time

import numpy as np
from scipy.stats import beta, binom

HERE = Path(__file__).resolve().parent
LAB = HERE.parents[1]
G1_ARMS = tuple(f"{k}:r{r}" for k in ("candidate","balanced","identity","shuffle") for r in (0,1))
HISTORIES = tuple(range(201,209))
ALPHA = .05/12
CONT_ALPHA = 4*ALPHA
FLOOR = .10
TARGET = .90


def source_hash(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def validate_design(design):
    n_values=design.get("candidate_n")
    if (not isinstance(n_values,list) or not n_values or
            any(type(n) is not int or n<32 or n>4096 for n in n_values) or
            n_values!=sorted(set(n_values))):
        raise ValueError("fixed sorted unique candidate_n in [32,4096] required")
    probabilities=design.get("g1_probability")
    if not isinstance(probabilities,dict) or set(probabilities)!=set(G1_ARMS):
        raise ValueError("explicit probabilities required for all eight eligible G1 arms")
    if any(not np.isfinite(p) or not 0<=p<=1 for p in probabilities.values()):
        raise ValueError("invalid design probability")
    effects=np.asarray(design.get("h2_effect"),float)
    if effects.shape!=(2,) or not np.isfinite(effects).all() or not np.all((effects>FLOOR)&(effects<=1)):
        raise ValueError("two H2 design effects strictly over the .10 sample-mean floor required")
    inflation=design.get("sd_inflation")
    if not isinstance(inflation,(int,float)) or not np.isfinite(inflation) or inflation<=0:
        raise ValueError("explicit positive residual inflation relative to sample SD required")
    for field in ("outer_replicates","inner_replicates"):
        if type(design.get(field)) is not int or design[field]<10_000:
            raise ValueError(f"{field} must be >=10000")
    if type(design.get("seed")) is not int or design["seed"]<0:
        raise ValueError("explicit nonnegative simulation seed required")
    return n_values


def pilot_matrix(summary):
    """Refuse incomplete source authorization before reading any contrast vector."""
    if (summary.get("authorization",{}).get("total_tasks")!=832 or
            summary["authorization"].get("status_counts")!={"COMPUTED":832}):
        raise ValueError("complete audited E1 authorization required")
    denominator=summary.get("denominator",{})
    if denominator.get("n")!=8 or tuple(denominator.get("histories",[]))!=HISTORIES:
        raise ValueError("require the fixed eight complete pilot histories")
    records=summary.get("records",[])
    index={(row["history"],row["kernel"],row["root"]):row for row in records}
    if len(index)!=len(records):
        raise ValueError("duplicate pilot arm")
    audit={}
    for arm in G1_ARMS:
        kernel,root=arm.split(":r")
        valid=eligible=0
        for history in HISTORIES:
            row=index.get((history,kernel,int(root)),{})
            status=row.get("g1_status")
            if status not in ("PASS","FAIL"):
                raise ValueError(f"incomplete native G1 outcome {history} {arm}")
            composition=row.get("composition",{}).get("7",{})
            fraction=composition.get("cumulative_D_fraction")
            if composition.get("status")!="COMPUTED" or fraction is None or not np.isfinite(fraction) or not 0<=fraction<=1:
                raise ValueError(f"unverified g7 cumulative composition {history} {arm}")
            valid+=status=="PASS"
            eligible+=status=="PASS" and min(fraction,1-fraction)>=.05
        audit[arm]={"native_pass":valid,"eligible_pass":eligible,"trials":8}
    # Reuse the native paired arm extraction, not a second scientific estimator.
    sys.path.insert(0,str(LAB))
    from pilot_review import build_contrast_vectors, PRIMARY_DIRECTED, PRIMARY_EQUIVALENCE
    names,values=build_contrast_vectors(records,HISTORIES)
    keys=(*PRIMARY_DIRECTED,*PRIMARY_EQUIVALENCE)
    matrix=values[:,[names.index(key) for key in keys]]
    if matrix.shape!=(8,4) or not np.isfinite(matrix).all():
        raise ValueError("require eight whole four-column primary vectors")
    return matrix,audit,list(keys)


def alternative(matrix, design):
    matrix=np.asarray(matrix,float)
    if matrix.shape!=(8,4) or not np.isfinite(matrix).all() or np.any(abs(matrix)>1):
        raise ValueError("expected finite eight-by-four valid contrast support")
    if np.any(np.std(matrix,axis=0,ddof=1)<=0):
        raise ValueError("unresolved nonpositive pilot variance")
    center=matrix-matrix.mean(axis=0)
    # Equal mass empirical atoms have population variance 7/8 of sample variance.
    scale=np.sqrt(8/7)*design["sd_inflation"]
    support=center*scale+np.array([*design["h2_effect"],0.,0.])
    if np.any(abs(support)>1):
        raise ValueError("declared centered alternative has impossible support")
    return support


def simultaneous_intervals(estimates, bootstrap, alpha=CONT_ALPHA):
    """Native fixed-bootstrap-SE max-absolute-deviation interval, batched."""
    se=np.std(bootstrap,axis=0,ddof=1)
    resolved=np.all((se>0)&np.isfinite(se),axis=-1)
    scaled=(bootstrap-estimates[None,:,:])/np.where(se>0,se,1)[None,:,:]
    maximum=np.max(np.abs(scaled),axis=-1)
    critical=np.quantile(maximum,1-alpha,axis=0,method="higher")
    return estimates-critical[:,None]*se, estimates+critical[:,None]*se, resolved


def conditions(estimates, lower, upper, resolved):
    floor=np.all(estimates[:,:2]>=FLOOR,axis=1)
    positive=np.all(lower[:,:2]>0,axis=1)
    equivalent=np.all((lower[:,2:]>-FLOOR)&(upper[:,2:]<FLOOR),axis=1)
    return floor,positive,equivalent,resolved&floor&positive&equivalent


def continuous_simulation(support,n,design,batch=32):
    outer,inner=design["outer_replicates"],design["inner_replicates"]
    # Independent deterministic streams per sample size and outer/inner stage.
    outer_rng=np.random.default_rng([design["seed"],n,0])
    inner_rng=np.random.default_rng([design["seed"],n,1])
    counts=outer_rng.multinomial(n,np.full(8,1/8),size=outer)
    totals=np.zeros(5,dtype=np.int64)
    start=time.monotonic()
    for i in range(0,outer,batch):
        selected=counts[i:i+batch]
        estimate=selected@support/n
        weights=inner_rng.multinomial(n,selected/n,size=(inner,len(selected)))
        bootstrap=weights@support/n
        lower,upper,valid=simultaneous_intervals(estimate,bootstrap)
        floor,positive,equivalent,passed=conditions(estimate,lower,upper,valid)
        totals += [floor.sum(),positive.sum(),equivalent.sum(),passed.sum(),(~valid).sum()]
    return dict(zip(("both_h2_mean_floor","both_h2_positive_lower","both_h1_equivalent",
                     "all_continuous_pass","degenerate_inner_samples"),map(int,totals)),
                outer=outer,inner=inner,seconds=time.monotonic()-start,
                process_peak_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)


def exact_g1(n, probabilities):
    target=2/3
    k=int(binom.isf(ALPHA,n,target))+1
    while k<=n and binom.sf(k-1,n,target)>=ALPHA:
        k+=1
    assert binom.sf(k-1,n,target)<ALPHA
    assert binom.sf(k-2,n,target)>=ALPHA
    return k,{name:float(binom.sf(k-1,n,p)) for name,p in probabilities.items()}


def monte_carlo_bounds(successes,total,alpha):
    lower=0. if successes==0 else float(beta.ppf(alpha,successes,total-successes+1))
    upper=1. if successes==total else float(beta.ppf(1-alpha,successes+1,total-successes))
    return lower,upper


def plan(matrix,design):
    candidates=validate_design(design)
    support=alternative(matrix,design)
    results=[]
    for n in candidates:
        continuous=continuous_simulation(support,n,design)
        k,marginal=exact_g1(n,design["g1_probability"])
        lower,upper=monte_carlo_bounds(continuous["all_continuous_pass"],continuous["outer"],.05/len(candidates))
        joint_lower=max(0.,lower-sum(1-p for p in marginal.values()))
        joint_upper=min(upper,*marginal.values())
        results.append(dict(n=n,continuous=continuous,continuous_monte_carlo_bounds=[lower,upper],
                            strict_g1_success_count=k,g1_marginal_powers=marginal,
                            joint_lower=joint_lower,joint_upper=joint_upper,
                            decision="LOWER_BOUND_REACHES_TARGET" if joint_lower>=TARGET else
                            "UPPER_BOUND_BELOW_TARGET" if joint_upper<TARGET else "JOINT_POWER_UNRESOLVED"))
    eligible=[r["n"] for r in results if r["joint_lower"]>=TARGET]
    return dict(scope="centered empirical whole-history primary gate design",
                candidate_n=candidates,first_tested_n_lower90=min(eligible) if eligible else None,
                requires_new_namespace=bool(eligible and min(eligible)>99),
                per_g1_alpha=ALPHA,continuous_alpha=CONT_ALPHA,
                mc_error_per_candidate=.05/len(candidates),support=support.tolist(),
                results=results)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    source=parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--pilot-summary",type=Path)
    source.add_argument("--synthetic",type=Path)
    parser.add_argument("--design",type=Path,required=True)
    parser.add_argument("--output",type=Path,required=True)
    args=parser.parse_args()
    design=json.loads(args.design.read_text())
    validate_design(design)
    if args.synthetic:
        matrix=np.array(json.loads(args.synthetic.read_text())["matrix"],float)
        audit,keys=None,["H2-r0","H2-r1","H1-active","H1-cumulative"]
        source_path=args.synthetic
        mode="SYNTHETIC_NO_PILOT_DATA"
    else:
        source_path=args.pilot_summary
        matrix,audit,keys=pilot_matrix(json.loads(source_path.read_text()))
        mode="AUTHORIZED_COMPLETE_PILOT_DESIGN_ONLY"
    result=plan(matrix,design)
    result.update(mode=mode,source_sha256=source_hash(source_path),design_sha256=source_hash(args.design),
                  design=design,primary_columns=keys,minority_audit=audit)
    args.output.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    print(json.dumps({key:result[key] for key in ("mode","first_tested_n_lower90","results")},indent=2))


if __name__=="__main__":
    main()
