"""Audit matched benchmark receipts and optional rerun on identical inputs."""
import json
from pathlib import Path
import sys
import hashlib

HERE=Path(__file__).resolve().parent


def read(path):
    data=json.loads(Path(path).read_bytes())
    fixtures=data["fixtures"]
    assert len(fixtures)==8
    keys={(x["g"],x["root"],x["tag"]) for x in fixtures}
    assert keys=={(g,r,tag) for g in (6,7) for r in (0,1) for tag in ("base","10")}
    for row in fixtures:
        assert row["status"]=="PARITY_PASS"
        ref=row["input"]
        assert ref["native_release_sha256"]==data["native_release_sha256"]
        assert ref["n"]==2+4*(6**row["g"]-1)//5
        assert ref["m"]==6**row["g"]
        assert ref["generation"]==row["g"] and ref["tag"]==row["tag"]
        archive=HERE/"native-inputs"/f'growth-root{row["root"]}.json'
        raw=archive.read_bytes()
        assert hashlib.sha256(raw).hexdigest()==ref["growth_state_sha256"]
        state=json.loads(raw)
        assert state["id"]==ref["native_growth_id"] and state["status"]=="COMPUTED"
        entries={x["path"]:x for x in state["output_manifest"]}
        for obj in ref["inputs"].values():
            assert entries[obj["path"]]["sha256"]==obj["sha256"]
            assert entries[obj["path"]]["size"]==obj["size"]
        methods={m["method"]:m for m in row["methods"]}
        assert set(methods)=={"legacy","corrected"}
        assert all(m["status"]=="COMPUTED" and m["source_ids"]==row["source_ids"] for m in methods.values())
        assert all(m["headroom"]["ok"] for m in methods.values())
        parity=row["comparison"]
        assert parity["max_numeric_discrepancy"]<=1e-10
        assert not parity["legacy_amplitude_mismatches"] and not parity["legacy_energy_radius_mismatches"]
    return {(r["g"],r["root"],r["tag"]):r["input"] for r in fixtures}


if __name__=="__main__":
    archived=read(HERE/"benchmark-large.json")
    if len(sys.argv)>1:
        assert archived==read(sys.argv[1])
    print("All 8 verified native input identities and matched parity receipts passed")
