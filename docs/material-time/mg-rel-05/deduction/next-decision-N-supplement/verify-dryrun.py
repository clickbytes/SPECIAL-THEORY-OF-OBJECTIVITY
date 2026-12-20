"""Reproduce the exact scientific result identity, excluding attempt/timing."""
from pathlib import Path
import json
import sys
import math

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"next-decision-N-correction"))
from verify import compare


def compare_archive(path):
    archive=HERE/"dryrun-evidence/archive"
    a=json.loads((archive/"tasks.jsonl").read_text())
    b=json.loads((path/"tasks.jsonl").read_text())
    assert a==b
    x=json.loads((archive/"results"/(a["id"]+".json")).read_text())
    y=json.loads((path/"results"/(a["id"]+".json")).read_text())
    assert x["identity_sha256"]==y["identity_sha256"]
    compare(x["observation"],y["observation"])
    state=json.loads((path/"state"/(a["id"]+".json")).read_text())
    assert state["payload"]["status"]=="COMPUTED"
    print("Native development result identity and corrected observation reproduced")


if __name__=="__main__":
    compare_archive(Path(sys.argv[1]))
