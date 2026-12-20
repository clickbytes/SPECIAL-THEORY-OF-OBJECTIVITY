"""Compare semantic benchmark output, not nondeterministic wall-clock observations."""
import json
import math
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
a=json.loads((HERE/"benchmark.json").read_text())
b=json.loads(Path(sys.argv[1]).read_text())
assert len(a["records"])==len(b["records"])==36
for x,y in zip(a["records"],b["records"]):
    for key in ("h","root","g","arm","graph_sha256","admitted","upper_method"):
        assert x[key]==y[key],key
    for key in ("harmonic","quadratic","reference","lower","upper","relative_width"):
        assert math.isclose(x[key],y[key],rel_tol=1e-7,abs_tol=1e-12),(key,x[key],y[key])
    for key in ("harmonic_seconds","quadratic_seconds","bracket_seconds","exact_graph_seconds","single_shift_seconds","full_reference_seconds"):
        assert x[key]>0 and y[key]>0
for g in ("5","6"):
    for key in ("root_blocks","arms","admitted_brackets","same_size_rule"):
        assert a["summary"][g][key]==b["summary"][g][key],key
assert a["abstention"]==b["abstention"]
print("Matched semantic benchmark and abstention audit verified")
