"""Audit N02 exact-control and native numerical index receipts."""
import json
from pathlib import Path
import sys
import math
from native import sha

HERE=Path(__file__).resolve().parent


def read(path):
    data=json.loads(Path(path).read_bytes())
    benchmark=json.loads((HERE/"benchmark-large.json").read_bytes())
    expected={row["probe"]:row["input"] for row in benchmark["fixtures"]}
    assert data["source_benchmark_sha256"]==sha(HERE/"benchmark-large.json")
    controls=data["exact_controls"]
    assert len(controls)==100 and not any(row["wrong"] for row in controls)
    for row in controls:
        if row["status"]=="RESOLVED":
            assert row["count"]==row["exact_negative"] and row["exact_nullity"]==0
    fixtures=data["fixtures"]
    assert len(fixtures)==8 and {row["probe"] for row in fixtures}==set(expected)
    for row in fixtures:
        assert row["input"]==expected[row["probe"]]
        assert row["status"]=="NUMERIC_INDEX_BRACKET"
        est=row["estimate"]
        assert est["status"]=="NUMERICALLY_RESOLVED" and est["max_gap_rel_error"]<=1e-7
        brackets=row["brackets"]
        assert brackets[-1]["success"]
        bracket=brackets[-1]
        assert bracket["relative_halfwidth"] in (1e-4,1e-3,1e-2)
        assert [x["count"] for x in bracket["lower_counts"]]==[1,1]
        assert len(set(x["count"] for x in bracket["upper_counts"]))==1
        assert all(x["count"]>=2 for x in bracket["upper_counts"])
        for x in bracket["lower_counts"]+bracket["upper_counts"]:
            assert x["congruent"] and x["status"]=="RESOLVED"
            assert x["min_scaled_pivot"]>=1e-10 and x["max_scaled_pivot"]<=1e8
            assert x["relative_symmetry_error"]<=1e-10 and x["max_relative_action_error"]<=1e-10
    return {row["probe"]:row["estimate"]["gap"] for row in fixtures}


if __name__=="__main__":
    original=read(HERE/"gap-large.json")
    if len(sys.argv)>1:
        result=read(sys.argv[1])
        assert original.keys()==result.keys()
        assert all(math.isclose(original[key],result[key],rel_tol=1e-7,abs_tol=0.) for key in original)
    print("All 100 exact control queries and 8 numerical index brackets audited")
