"""Known-finite identity count-law rank test without small-n bootstrap."""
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
SEED=0x5143414f


def statistic(counts,n,means,variance):
    x=2*counts/np.array([6**g for g in SIZES])-1
    v=np.stack((x,x*x,x**4),axis=-1).reshape(-1,n,3,3).mean(axis=1)
    return np.max(np.abs(v-means)/np.sqrt(variance/n),axis=(1,2))


def rank_p(reference,observed):
    ordered=np.sort(reference)
    count=len(ordered)-np.searchsorted(ordered,observed,side="left")
    return (1+count)/(len(ordered)+1)


def main(directory):
    directory=Path(directory)
    with tempfile.TemporaryDirectory() as temp:
        temp=Path(temp)
        source=(HERE/"synthetic_urn.cpp").read_text()
        assert source.count("0x5143414c")==source.count("h<=16000")==1
        (temp/"source.cpp").write_text(source.replace("0x5143414c","0x5143414f").replace("h<=16000","h<=32000"))
        for source_path,name,file in ((temp/"source.cpp","draw","null-counts.csv"),(HERE/"moments8.cpp","moments","moments8.csv")):
            binary=temp/name
            subprocess.run(["g++","-O3","-std=c++17",str(source_path),"-o",str(binary)],check=True)
            with (directory/file).open("w") as stream:
                subprocess.run([str(binary)],stdout=stream,check=True)
    raw=np.loadtxt(directory/"null-counts.csv",delimiter=",",skiprows=1,dtype=int)
    assert raw.shape==(32000,4)
    with (directory/"moments8.csv").open() as stream:
        m8={int(r["g"]):r for r in csv.DictReader(stream)}
    with (HERE/"moments.csv").open() as stream:
        old={int(r["g"]):r for r in csv.DictReader(stream) if Fraction(int(r["numerator"]),int(r["denominator"]))==Fraction(1,8)}
    means=np.array([[float(m8[g][f"m{k}"]) for k in (1,2,4)] for g in SIZES])
    assert np.allclose(means,[[float(old[g][f"m{k}"]) for k in (1,2,4)] for g in SIZES],rtol=1e-12,atol=1e-14)
    variance=np.array([[float(m8[g][f"m{k}"]) for k in (2,4,8)] for g in SIZES])-means**2
    assert np.all(variance>0)
    archive=json.loads((HERE/"archive-identity.json").read_text())
    actual=np.array([[p["root1_D"] for p in next(r for r in archive["groups"] if r["f"]=="1/8" and r["g"]==g)["pairs"]] for g in SIZES]).T
    assert actual.shape==(8,3)
    results=[]
    for n in (8,32):
        reference=statistic(raw[:16000,1:],n,means,variance)
        validation=statistic(raw[16000:,1:],n,means,variance)
        p=rank_p(reference,validation)
        k=int((p<=.05).sum()); N=len(p)
        result=dict(n=n,reference_groups=len(reference),validation_groups=N,
                    rejected=k,rejection_fraction=k/N,
                    pointwise_mc95=[0. if k==0 else float(beta.ppf(.025,k,N-k+1)),
                                    1. if k==N else float(beta.ppf(.975,k+1,N-k))],
                    reference_statistics=reference.tolist(),validation_p_values=p.tolist())
        if n==8:
            observed=float(statistic(actual,8,means,variance)[0])
            result.update(retrospective_E2_statistic=observed,retrospective_E2_rank_p=float(rank_p(reference,[observed])[0]))
        results.append(result)
        print(n,result["rejected"],result["validation_groups"],result["rejection_fraction"],result.get("retrospective_E2_rank_p"),flush=True)
    (directory/"null-test.json").write_text(json.dumps(dict(seed=SEED,means=means.tolist(),variance=variance.tolist(),results=results),indent=2,allow_nan=False)+"\n")

if __name__=="__main__":
    main(Path(sys.argv[1]) if len(sys.argv)>1 else HERE)
