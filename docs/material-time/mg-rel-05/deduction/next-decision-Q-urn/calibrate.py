"""Finite-sample bootstrap coverage against the known identity moment truth."""
import csv
from fractions import Fraction
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import numpy as np
from scipy.stats import beta

HERE=Path(__file__).resolve().parent
SIZES=(3,5,7)
REPLICATES=10_000


def coverage_summary(counts,target,available=None):
    counts=np.asarray(counts,bool)
    if available is None:
        available=np.ones(len(counts),bool)
    k=int((counts&available).sum())
    n=int(available.sum())
    if not n:
        return dict(covered=0,available=0,missing=len(counts),coverage=None,pointwise_mc95=[None,None])
    return dict(covered=k,available=n,missing=len(counts)-n,coverage=k/n,
                pointwise_mc95=[0. if k==0 else float(beta.ppf(.025,k,n-k+1)),
                                1. if k==n else float(beta.ppf(.975,k+1,n-k))])


def calibrate(raw,truth,n,batch=10):
    groups=len(raw)//n
    m=(2*raw-np.array([6**g for g in SIZES]))/np.array([6**g for g in SIZES])
    values=np.stack([m,m*m,m**4],axis=-1).reshape(groups,n,3,3)
    estimates=values.mean(axis=1)
    rng=np.random.default_rng([0x5143414c,n,1])
    percentile=np.empty((groups,3,3),bool)
    joint=np.empty((groups,3),bool)
    joint_valid=np.empty_like(joint)
    binder_cover=np.empty_like(joint)
    binder_valid=np.empty_like(joint)
    point_binder=1-estimates[:,:,2]/(3*estimates[:,:,1]**2)
    truth_binder=1-truth[:,2]/(3*truth[:,1]**2)
    undefined=0
    for start in range(0,groups,batch):
        v=values[start:start+batch]
        end=start+len(v)
        estimate=estimates[start:end]
        weights=rng.multinomial(n,np.full(n,1/n),size=(REPLICATES,len(v)))
        # Bootstrap means over n complete paired size vectors.
        sample=np.einsum("ibn,bngk->ibgk",weights,v,optimize=True)/n
        lo,hi=np.quantile(sample,[.025,.975],axis=0)
        percentile[start:end]=(lo<=truth)&(truth<=hi)
        se=sample.std(axis=0,ddof=1)
        valid=np.all(se>0,axis=-1)
        deviation=np.max(np.abs((sample-estimate[None,...])/np.where(se>0,se,1)[None,...]),axis=-1)
        critical=np.quantile(deviation,.95,axis=0,method="higher")
        low=estimate-critical[...,None]*se
        high=estimate+critical[...,None]*se
        joint[start:end]=np.all((low<=truth)&(truth<=high),axis=-1)
        joint_valid[start:end]=valid
        denom=sample[:,:,:,1]
        bad=denom<=0
        undefined+=int(bad.sum())
        binder=np.divide(sample[:,:,:,2],3*denom**2,out=np.full_like(denom,np.nan),where=~bad)
        binder=1-binder
        valid=np.all(~bad,axis=0)
        # A group with a missing replicate remains missing in the coverage table.
        low,high=np.nanquantile(binder,[.025,.975],axis=0)
        binder_cover[start:end]=(low<=truth_binder)&(truth_binder<=high)
        binder_valid[start:end]=valid
    result=[]
    for j,g in enumerate(SIZES):
        result.append(dict(g=g,truth_moments=truth[j].tolist(),
                           observed_estimator_bias=(estimates[:,j].mean(axis=0)-truth[j]).tolist(),
                           observed_estimator_sd=estimates[:,j].std(axis=0,ddof=1).tolist(),
                           pointwise={name:coverage_summary(percentile[:,j,k],truth[j,k])
                                      for k,name in enumerate(("m1","m2","m4"))},
                           joint_max_deviation=coverage_summary(joint[:,j],0,joint_valid[:,j]),
                           truth_binder=float(truth_binder[j]),
                           binder_bias=float(np.nanmean(point_binder[:,j])-truth_binder[j]),
                           binder_sd=float(np.nanstd(point_binder[:,j],ddof=1)),
                           binder_percentile=coverage_summary(binder_cover[:,j],truth_binder[j],binder_valid[:,j])))
    return dict(n=n,groups=groups,bootstrap_replicates=REPLICATES,undefined_binder_replicates=undefined,levels=result)


def main(directory):
    directory=Path(directory)
    with tempfile.TemporaryDirectory() as temp:
        binary=Path(temp)/"synthetic"
        subprocess.run(["g++","-O3","-std=c++17",str(HERE/"synthetic_urn.cpp"),"-o",str(binary)],check=True)
        with (directory/"synthetic-counts.csv").open("w") as stream:
            subprocess.run([str(binary)],stdout=stream,check=True)
    raw=np.loadtxt(directory/"synthetic-counts.csv",delimiter=",",skiprows=1,dtype=int)
    assert raw.shape==(16000,4) and np.array_equal(raw[:,0],np.arange(1,16001))
    assert np.all((raw[:,1:]>=0)&(raw[:,1:]<=np.array([6**g for g in SIZES])))
    with (HERE/"moments.csv").open() as stream:
        curves={int(row["g"]):row for row in csv.DictReader(stream)
                if Fraction(int(row["numerator"]),int(row["denominator"]))==Fraction(1,8)}
    truth=np.array([[float(curves[g][k]) for k in ("m1","m2","m4")] for g in SIZES])
    result=dict(seed_namespace=0x5143414c,synthetic_histories=16000,levels=list(SIZES),
                tests=[calibrate(raw[:,1:],truth,n) for n in (8,32)])
    (directory/"calibration.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    for test in result["tests"]:
        for row in test["levels"]:
            print(test["n"],row["g"],{k:round(v["coverage"],4) for k,v in row["pointwise"].items()},
                  "joint",row["joint_max_deviation"]["coverage"],"Binder",row["binder_percentile"]["coverage"])


if __name__=="__main__":
    main(Path(sys.argv[1]) if len(sys.argv)>1 else HERE)
