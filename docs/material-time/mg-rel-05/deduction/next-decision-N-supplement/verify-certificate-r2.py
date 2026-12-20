"""Audit N03-R2 exact endpoint and factor-witness receipts."""
from pathlib import Path
from fractions import Fraction
import json
import sys
from native import digest,sha

HERE=Path(__file__).resolve().parent


def rational(record):
    return Fraction(int(record["numerator"]),int(record["denominator"]))


def verify(path):
    report=json.loads(Path(path).read_bytes())
    original=json.loads((HERE/"certificate-large.json").read_bytes())
    n02=json.loads((HERE/"gap-large.json").read_bytes())
    assert report["n02_sha256"]==sha(HERE/"gap-large.json")
    assert report["original_n03_sha256"]==sha(HERE/"certificate-large.json")
    assert len(report["exact_controls"])==50
    for row in report["exact_controls"]:
        assert not row["wrong"]
        if row["status"]=="CERTIFIED":
            assert row["exact_nullity"]==0 and row["count"]==row["exact_negative"]
            assert rational(row["bound"])<1
    expected={row["probe"]:row["input"] for row in n02["fixtures"] if not (row["root"]==0 and row["tag"]=="base")}
    fixtures=report["fixtures"]
    assert {f["probe"] for f in fixtures}==set(expected) and len(fixtures)==6
    receipts=[];certified=0;held=[]
    for f in fixtures:
        if "input" in f:
            assert f["input"]==expected[f["probe"]]
        for bracket in f["brackets"]:
            for endpoint in bracket["endpoints"]:
                payload=dict(endpoint)
                assert payload.pop("receipt_sha256")==digest(payload)
                witness=dict(endpoint.get("factor_witness",{}))
                if witness:
                    stored=witness.pop("factor_witness_sha256")
                    assert stored==digest(witness)
                    assert witness["row_perm_sha256"]==witness["column_perm_sha256"]
                    assert witness["shape"]==[f["input"]["n"],f["input"]["n"]]
                    assert all(len(value)==64 for key,value in witness.items() if key.endswith("_sha256"))
                if endpoint["status"]=="CERTIFIED":
                    assert witness and rational(endpoint["bound"])<1
                    assert rational(endpoint["exact_threshold"])==Fraction(endpoint["threshold"])
                    assert rational(endpoint["min_scaled_diagonal"])>=1
                    assert endpoint["permutation"]=="verified_equal_row_and_column"
                receipts.append(dict(probe=f["probe"],width=bracket["width"],side=endpoint["side"],
                                     status=endpoint["status"],exact_threshold=endpoint.get("exact_threshold"),
                                     bound=endpoint.get("bound"),count=endpoint.get("count"),
                                     factor_witness_sha256=endpoint.get("factor_witness",{}).get("factor_witness_sha256"),
                                     receipt_sha256=endpoint["receipt_sha256"]))
        if f["status"]=="CERTIFIED_INDEX_BRACKET":
            bracket=f["brackets"][-1]
            assert bracket["certified"] and len(bracket["endpoints"])==2
            lower,upper=bracket["endpoints"]
            assert lower["status"]==upper["status"]=="CERTIFIED"
            assert lower["count"]==1 and upper["count"]>=2
            certified+=1
        else:
            held.append(dict(probe=f["probe"],status=f["status"]))
    return dict(extension_certified=certified,extension_held=held,
                combined_certified=certified+len(original["fixtures"]),receipts=receipts)


if __name__=="__main__":
    archived=verify(HERE/"certificate-r2-large.json")
    assert archived==json.loads((HERE/"certificate-r2-index.json").read_bytes())
    if len(sys.argv)>1:
        replay=verify(sys.argv[1])
        assert archived["extension_certified"]==replay["extension_certified"]
        assert [(x["probe"],x["side"],x["exact_threshold"],x["count"],x["status"]) for x in archived["receipts"]]==[
            (x["probe"],x["side"],x["exact_threshold"],x["count"],x["status"]) for x in replay["receipts"]]
    print(f'{archived["combined_certified"]}/8 certified native index brackets, extension endpoint hashes verified')
