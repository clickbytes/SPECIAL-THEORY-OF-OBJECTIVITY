"""Semantic replay with explicit numerical tolerances; archived files untouched."""
import csv
import json
import math
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent


def compare(expected,observed,key):
    if isinstance(expected,float):
        assert isinstance(observed,(float,int)),key
        assert math.isclose(expected,observed,rel_tol=1e-7,abs_tol=1e-12),(key,expected,observed)
    elif isinstance(expected,dict):
        assert expected.keys()==observed.keys(),key
        for k in expected:
            compare(expected[k],observed[k],f"{key}.{k}")
    elif isinstance(expected,list):
        assert len(expected)==len(observed),key
        for i,(a,b) in enumerate(zip(expected,observed)):
            compare(a,b,f"{key}[{i}]")
    else:
        assert expected==observed,(key,expected,observed)


def csv_rows(file):
    with file.open() as stream:
        return list(csv.DictReader(stream))


if __name__=="__main__":
    scratch=Path(sys.argv[1])
    for name in ("gap-results.json","regression.json","fronts.json","stratified.json"):
        compare(json.loads((HERE/"numerics"/name).read_text()),json.loads((scratch/name).read_text()),name)
    # CSV mirrors: string-valued keys and integer quantiles must match exactly;
    # all floating values were already checked, except heat error columns.
    orig,new=(csv_rows(p/"fronts.csv") for p in (HERE/"numerics",scratch))
    assert len(orig)==len(new)
    for a,b in zip(orig,new):
        for k in a:
            if k in ("mass_error","heat_error"):
                compare(float(a[k]),float(b[k]),k)
            else:
                assert a[k]==b[k],k
    print("All deterministic numerical and front results reproduced.")
