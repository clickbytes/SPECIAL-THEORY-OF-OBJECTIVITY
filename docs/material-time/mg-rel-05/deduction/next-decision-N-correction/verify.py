"""Semantic replay comparators, excluding performance timing."""
import json
import math
from pathlib import Path
import sys


def compare(a,b):
    if isinstance(a,float):
        assert math.isclose(a,b,abs_tol=1e-12,rel_tol=1e-7),(a,b)
    elif isinstance(a,dict):
        assert a.keys()==b.keys()
        for k in a:
            compare(a[k],b[k])
    elif isinstance(a,list):
        assert len(a)==len(b)
        for x,y in zip(a,b):
            compare(x,y)
    else:
        assert a==b


if __name__=="__main__":
    expected=json.loads(Path("benchmark.json").read_text())
    actual=json.loads(Path(sys.argv[1]).read_text())
    compare(expected["comparisons"],actual["comparisons"])
    for a,b in zip(expected["rows"],actual["rows"]):
        compare({k:v for k,v in a.items() if k not in ("seconds","peak_kib","bytes")},
                {k:v for k,v in b.items() if k not in ("seconds","peak_kib","bytes")})
    print("Matched benchmark input and output parity reproduced; timing may vary")
