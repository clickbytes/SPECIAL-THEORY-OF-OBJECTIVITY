"""Fresh parameter transfer of the fixed interval comparison."""
from fractions import Fraction
from pathlib import Path
import csv
import json
import subprocess
import sys
import tempfile
import numpy as np
from interval_candidates import run
import interval_candidates

HERE=Path(__file__).resolve().parent

def main(directory):
    directory=Path(directory)
    with tempfile.TemporaryDirectory() as temp:
        binary=Path(temp)/"interval_transfer"
        subprocess.run(["g++","-O3","-std=c++17",str(HERE/"interval_transfer.cpp"),"-o",str(binary)],check=True)
        with (directory/"interval-transfer-counts.csv").open("w") as stream:
            subprocess.run([str(binary)],stdout=stream,check=True)
    raw=np.loadtxt(directory/"interval-transfer-counts.csv",delimiter=",",skiprows=1,dtype=int)
    assert raw.shape==(48000,4)
    with (HERE/"moments.csv").open() as stream:
        curves={Fraction(int(r["numerator"]),int(r["denominator"])):r
                for r in csv.DictReader(stream) if int(r["g"])==7}
    rows=[]
    for numerator,denominator in ((1,40),(5,24),(1,2)):
        f=Fraction(numerator,denominator)
        interval_candidates.SEED=0x5143414e+numerator*100+denominator
        subset=raw[(raw[:,0]==numerator)&(raw[:,1]==denominator)]
        assert len(subset)==16000 and np.array_equal(subset[:,2],np.arange(1,16001))
        truth=np.array([float(curves[f][k]) for k in ("m1","m2","m4")])
        result=run(subset[:,3],truth,64)
        rows.append(dict(f=str(f),truth=truth.tolist(),**result))
        print(f,{k:v["joint"]["coverage"] for k,v in result["methods"].items()},flush=True)
    result=dict(seed=0x5143414e,trajectories=len(raw),tests=rows)
    (directory/"interval-transfer.json").write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")

if __name__=="__main__":
    main(Path(sys.argv[1]) if len(sys.argv)>1 else HERE)
