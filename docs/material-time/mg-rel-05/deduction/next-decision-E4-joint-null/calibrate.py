"""Cross-check finite moments and validate global rank statistic."""
import csv
import json
from fractions import Fraction
from pathlib import Path
import sys
import numpy as np
from scipy.stats import binomtest

HERE=Path(__file__).resolve().parent


def rank_p(reference,observed):
    sorted_ref=np.sort(reference)
    return (1+len(sorted_ref)-np.searchsorted(sorted_ref,observed,side="left"))/(1+len(sorted_ref))


def calibrate(directory):
    directory=Path(directory)
    with (directory/"moments.csv").open() as f:
        moments={(int(r["q"]),int(r["epsilon"]),int(r["g"])):r for r in csv.DictReader(f)}
    original={}
    with (HERE.parent/"next-decision-Q-urn/moments.csv").open() as f:
        for r in csv.DictReader(f):
            original[Fraction(int(r["numerator"]),int(r["denominator"])),int(r["g"])]=r
    max_error=0.
    for (q,e,g),r in moments.items():
        old=original[Fraction((100-q)*e,10000),g]
        for k in (1,2,4):
            new,prior=float(r[f"m{k}"]),float(old[f"m{k}"])
            assert np.isclose(new,prior,rtol=1e-10,atol=1e-13),(q,e,g,k,new,prior)
            max_error=max(max_error,abs(new-prior))
    assert len(moments)==500
    stats=list(csv.DictReader((directory/"groups.csv").open()))
    assert [int(r["group"]) for r in stats]==list(range(2560))
    ref=np.array([float(r["statistic"]) for r in stats if r["role"]=="reference"])
    val=np.array([float(r["statistic"]) for r in stats if r["role"]=="validation"])
    assert len(ref)==2048 and len(val)==512
    p=rank_p(ref,val)
    rejected=int(sum(p<=.05))
    ci=binomtest(rejected,len(val)).proportion_ci(method="exact")
    r=moments[0,50,6]
    injected=max(abs(1-float(r[f"m{k}"]))/np.sqrt((float(r[f"m{2*k}"])-float(r[f"m{k}"])**2)/8)
                 for k in (1,2,4))
    result=dict(reference_groups=len(ref),validation_groups=len(val),rejected=rejected,
                rejection_fraction=rejected/len(val),mc95=[ci.low,ci.high],
                reference_quantiles=np.quantile(ref,[.5,.9,.95,.99,.999]).tolist(),
                calibration_max_moment_error=max_error,validation_p_values=p.tolist(),
                injected_all_d_f_half_statistic=float(injected),injected_rank_p=float(rank_p(ref,[injected])[0]))
    (directory/"calibration.json").write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print({k:v for k,v in result.items() if k!="validation_p_values"})


if __name__=="__main__":
    calibrate(Path(sys.argv[1]) if len(sys.argv)>1 else HERE)
