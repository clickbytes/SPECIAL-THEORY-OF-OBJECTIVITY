"""Finite graph intrinsic symmetry regression."""
import json,sys,math
from pathlib import Path
import numpy as np
HERE=Path(__file__).resolve().parents[1]/"docs"/"material-time"
if not HERE.exists():HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from graph_symmetry import analyze

def test_protected_graph_multiplets():
    rows=json.loads((HERE/"graph-symmetry-results.json").read_text())["data"]
    assert sum(len(a["classes"]) for a in rows)==38
    assert sum(a["labeled"] for a in rows)==9060
    protected=[c for a in rows for c in a["classes"] if c["protected"]]
    assert len(protected)==7 and sum(c["orbit"] for c in protected)==360
    for a in rows:
        assert sum(c["orbit"] for c in a["classes"])==a["labeled"]
        for c in a["classes"]:
            assert c["orbit"]*c["automorphisms"]==math.factorial(6)
            assert c["representation_residual"]<1e-10
            if c["protected"]:
                assert c["d"]>=2 and c["invariant_dimension"]==1
                assert c["preserved_spread"]<1e-9 and c["broken_spread"]>1e-6
        for r in a["rows"]:
            assert -1e-12<=r["p_protected"]<=r["p_degenerate"]+1e-12<=1+2e-12
    a=analyze(4,4)
    assert a["labeled"]==15 and len(a["classes"])==2
