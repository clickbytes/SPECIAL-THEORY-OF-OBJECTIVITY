"""Audit exact rational sign-certificate receipts."""
from pathlib import Path
from fractions import Fraction
import json
import sys
from native import digest,sha

HERE=Path(__file__).resolve().parent


def rational(record):
    return Fraction(int(record["numerator"]),int(record["denominator"]))


def verify(path):
    d=json.loads(Path(path).read_bytes())
    assert d["n02_sha256"]==sha(HERE/"gap-large.json")
    assert len(d["exact_controls"])==50
    for row in d["exact_controls"]:
        assert not row["wrong"]
        if row["status"]=="CERTIFIED":
            assert row["exact_nullity"]==0 and row["count"]==row["exact_negative"]
            assert rational(row["bound"])<1
    outputs=[]
    for f in d["fixtures"]:
        assert f["status"]=="CERTIFIED_INDEX_BRACKET"
        bracket=f["brackets"][-1]
        assert bracket["certified"]
        lower,upper=bracket["endpoints"]
        assert lower["count"]==1 and upper["count"]>=2
        for e in bracket["endpoints"]:
            assert e["status"]=="CERTIFIED" and rational(e["bound"])<1
            assert rational(e["exact_threshold"])==Fraction(e["threshold"])
            assert rational(e["min_scaled_diagonal"])>=1
            assert e["permutation"]=="verified_equal_row_and_column"
            outputs.append(dict(g=f["g"],probe=f["probe"],side=e["side"],threshold=e["exact_threshold"],
                                count=e["count"],bound=e["bound"],receipt_sha256=digest(e)))
    assert {row["g"] for row in outputs}=={6,7} and len(outputs)==4
    return outputs


if __name__=="__main__":
    original=verify(HERE/"certificate-large.json")
    index=json.loads((HERE/"certificate-index.json").read_bytes())
    assert original==index
    if len(sys.argv)>1:
        replay=verify(sys.argv[1])
        assert [(x["g"],x["side"],x["threshold"],x["count"]) for x in original]==[
            (x["g"],x["side"],x["threshold"],x["count"]) for x in replay]
    print("All 50 exact controls and four exact dyadic endpoint certificates audited")
