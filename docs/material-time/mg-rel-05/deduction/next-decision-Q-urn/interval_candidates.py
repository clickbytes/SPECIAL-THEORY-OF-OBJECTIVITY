"""Independent synthetic comparison of simultaneous moment interval methods."""
import csv
from fractions import Fraction
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import numpy as np
from scipy.stats import norm

from calibrate import coverage_summary

HERE=Path(__file__).resolve().parent
REPLICATES=10_000
SEED=0x5143414d
METHODS=("fixed_se_max","studentized_max","bonferroni_bca","hoeffding")


def quantiles_by_cell(sorted_samples,probabilities):
    index=np.clip(probabilities,0,1)*(len(sorted_samples)-1)
    left=np.floor(index).astype(int)
    right=np.minimum(left+1,len(sorted_samples)-1)
    positions=np.indices(left.shape)
    low=sorted_samples[left,positions[0],positions[1]]
    high=sorted_samples[right,positions[0],positions[1]]
    return low+(index-left)*(high-low)


def bca(sample,estimate,bootstrap,n):
    rate=((bootstrap<estimate[None,...]).sum(axis=0)+.5*(bootstrap==estimate[None,...]).sum(axis=0))/len(bootstrap)
    z0=norm.ppf(np.clip(rate,.5/len(bootstrap),1-.5/len(bootstrap)))
    difference=sample-estimate[:,None,:]
    sum2=np.sum(difference**2,axis=1)
    acc=np.divide(np.sum(difference**3,axis=1),6*sum2**1.5,
                  out=np.full_like(sum2,np.nan),where=sum2>0)
    adjusted=[]
    valid=np.isfinite(acc)
    for alpha in (.05/6,1-.05/6):
        z=z0+norm.ppf(alpha)
        denominator=1-acc*z
        p=norm.cdf(z0+np.divide(z,denominator,out=np.full_like(z,np.nan),where=denominator>0))
        valid &= np.isfinite(p)&(denominator>0)
        adjusted.append(p)
    valid &= adjusted[0]<=adjusted[1]
    sorted_samples=np.sort(bootstrap,axis=0)
    lower=quantiles_by_cell(sorted_samples,np.where(valid,adjusted[0],0.))
    upper=quantiles_by_cell(sorted_samples,np.where(valid,adjusted[1],1.))
    return lower,upper,valid.all(axis=1)


def compute_methods(sample,weights):
    n=sample.shape[1]
    estimate=sample.mean(axis=1)
    bootstrap=np.einsum("ibn,bnk->ibk",weights,sample,optimize=True)/n
    fixed_se=bootstrap.std(axis=0,ddof=1)
    diff=bootstrap-estimate[None,...]
    valid=np.all(fixed_se>0,axis=1)
    maxdev=np.max(abs(diff/np.where(fixed_se>0,fixed_se,1)[None,...]),axis=-1)
    q=np.quantile(maxdev,.95,axis=0,method="higher")
    methods={"fixed_se_max":(estimate-q[:,None]*fixed_se,estimate+q[:,None]*fixed_se,valid)}
    squares=np.einsum("ibn,bnk->ibk",weights,sample**2,optimize=True)/n
    variance=squares-bootstrap**2
    if np.min(variance)<-1e-13:
        raise ArithmeticError("negative resampled variance above roundoff")
    se=np.sqrt(np.clip(variance,0,None)/(n-1))
    # Identify exactly constant resamples by the min/max of their support.
    # A row weight of zero excludes that support value.
    support_range=np.max(np.where(weights[...,None]>0,sample[None,...],-np.inf),axis=2)-np.min(
        np.where(weights[...,None]>0,sample[None,...],np.inf),axis=2)
    se=np.where(support_range==0,0.,se)
    studentized=np.divide(abs(diff),se,out=np.where(diff==0,0.,np.inf),where=se>0)
    inf_count=int(np.isinf(studentized).sum())
    max_stat=studentized.max(axis=-1)
    critical=np.quantile(max_stat,.95,axis=0,method="higher")
    actual_se=sample.std(axis=1,ddof=1)/np.sqrt(n)
    valid=np.all(actual_se>0,axis=1)
    width=np.multiply(critical[:,None],actual_se,out=np.full_like(actual_se,np.inf),where=actual_se>0)
    methods["studentized_max"]=(estimate-width,estimate+width,valid)
    methods["bonferroni_bca"]=bca(sample,estimate,bootstrap,n)
    radius=np.array([2.,1.,1.])*np.sqrt(np.log(6/.05)/(2*n))
    methods["hoeffding"]=(estimate-radius,estimate+radius,np.ones(len(sample),bool))
    return methods,inf_count


def run(raw,truth,n,batch=4):
    m=(2*raw-6**7)/(6**7)
    values=np.stack([m,m*m,m**4],axis=1).reshape(-1,n,3)
    groups=len(values)
    rng=np.random.default_rng([SEED,n,1])
    accum={name:dict(intervals=[],valid=[]) for name in METHODS}
    infinite_studentized=0
    for start in range(0,groups,batch):
        sample=values[start:start+batch]
        weights=rng.multinomial(n,np.full(n,1/n),size=(REPLICATES,len(sample)))
        methods,count=compute_methods(sample,weights)
        infinite_studentized+=count
        for name,(lo,hi,valid) in methods.items():
            accum[name]["intervals"].append(np.stack([lo,hi]))
            accum[name]["valid"].append(valid)
    out={}
    for name,value in accum.items():
        lo,hi=np.concatenate(value["intervals"],axis=1)
        valid=np.concatenate(value["valid"])
        covered=(lo<=truth)&(truth<=hi)&valid[:,None]
        width=hi-lo
        finite=np.isfinite(width)&valid[:,None]
        out[name]=dict(joint=coverage_summary(np.all(covered,axis=1),None),
                       component=[coverage_summary(covered[:,j],None) for j in range(3)],
                       unresolved=int((~valid).sum()),infinite_intervals=int((valid&(~finite).any(axis=1)).sum()),
                       median_finite_width=[float(np.median(width[finite[:,j],j])) if finite[:,j].any() else None for j in range(3)])
    return dict(n=n,groups=groups,infinite_studentized_replicate_components=infinite_studentized,methods=out)


def main(directory):
    directory=Path(directory)
    with tempfile.TemporaryDirectory() as temp:
        path=Path(temp)/"synthetic.cpp"
        source=(HERE/"synthetic_urn.cpp").read_text()
        assert source.count("0x5143414c")==1 and source.count("h<=16000")==1
        path.write_text(source.replace("0x5143414c","0x5143414d").replace("h<=16000","h<=32000"))
        binary=Path(temp)/"synthetic"
        subprocess.run(["g++","-O3","-std=c++17",str(path),"-o",str(binary)],check=True)
        with (directory/"interval-counts.csv").open("w") as stream:
            subprocess.run([str(binary)],stdout=stream,check=True)
    raw=np.loadtxt(directory/"interval-counts.csv",delimiter=",",skiprows=1,dtype=int)
    assert raw.shape==(32000,4)
    with (HERE/"moments.csv").open() as stream:
        row=next(row for row in csv.DictReader(stream)
                 if Fraction(int(row["numerator"]),int(row["denominator"]))==Fraction(1,8) and int(row["g"])==7)
    truth=np.array([float(row[k]) for k in ("m1","m2","m4")])
    result=dict(seed=SEED,trajectories=len(raw),truth=truth.tolist(),g=7,bootstrap=REPLICATES,
                tests=[run(raw[:,3],truth,n) for n in (32,64)])
    (directory/"interval-comparison.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
    for test in result["tests"]:
        print(test["n"],{k:(v["joint"]["coverage"],v["median_finite_width"]) for k,v in test["methods"].items()},flush=True)

if __name__=="__main__":
    main(Path(sys.argv[1]) if len(sys.argv)>1 else HERE)
