"""Fresh reference comparison with fixed structural identities and numerical tolerance."""
import json
import math
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
SCRATCH=Path(sys.argv[1])


def compare(a,b,key=""):
    if isinstance(a,dict):
        assert isinstance(b,dict) and set(a)==set(b),key
        for k in a:
            compare(a[k],b[k],k)
    elif isinstance(a,list):
        assert isinstance(b,list) and len(a)==len(b),key
        for x,y in zip(a,b):
            compare(x,y,key)
    elif isinstance(a,float):
        assert isinstance(b,(float,int)),key
        tolerance=1e-14 if key=="gap" else 1e-10
        assert math.isclose(a,b,rel_tol=1e-7,abs_tol=tolerance),(key,a,b)
    else:
        assert a==b,(key,a,b)


for filename in ["report.json",*(f"targets/h{h:02d}.json" for h in range(1,17))]:
    compare(json.loads((HERE/filename).read_text()),json.loads((SCRATCH/filename).read_text()))
print("Fresh target hashes, statuses and numerical results agree")
