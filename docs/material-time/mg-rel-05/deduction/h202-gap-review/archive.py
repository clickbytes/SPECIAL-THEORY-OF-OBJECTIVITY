"""Match sampled 64-hop decisions to completed published R3 receipts."""
import gzip
import json
import re
from collections import Counter

from pilot import read_records
from review import ENGINE, HERE, check, sha

REPORTS = {
    "native-g7-results/report.json":"96296da3a42771d1dd5ce15c72470c7294712b7d2b5af566971cfcde5e88db95",
    "native-g56-results/report.json":"fe4fe34bfcc04f19bfa4ed3e65e51c5805135f363eff0646f17547330b883770",
    "native-g56-368-results/report-1.json":"81d3d614b27cfa44da1ca72e407e0e7b227144254995390e0e1146a456425ee5",
    "native-g56-368-results/report-2.json":"69578e60322c7b065b4281054a4c264923d9fae2806da574f237689cbf8065ed",
    "native-g56-368-results/report-3.json":"8c78170a2cb364f42d21d8ff883a828fbc252dc9b38f8d66c252314119e0d25b",
}
PATTERN = r"probe:f50-(h20[1-8])-r([01])-q05000-a02500-b02500-(B|TD)-candidate:(g[67]):(base|10)"


def historical():
    receipts = {}
    for rel, expected in REPORTS.items():
        path = ENGINE/"executor-evidence"/rel
        check(sha(path)==expected,"historical report")
        data = json.loads(path.read_bytes())
        root = path.parent
        if path.stem!="report":
            root = root/("batch-"+path.stem.split("-")[-1])
        for r in data["rows"]:
            match = re.fullmatch(PATTERN,r["native_probe_id"])
            if not match:
                continue
            h,initial,grammar,g,tag = match.groups()
            label = f"{h}-{g}-{grammar}{initial}-{tag}"
            check(r["status"]=="COMPUTED" and label not in receipts,"historical status")
            result = root/"results"/(r["id"]+".json.gz")
            check(sha(result)==r["result_sha256"],"R3 result checksum")
            with gzip.open(result) as f:
                obj = json.load(f)
            check(obj["id"]==r["id"] and obj["manifest_sha256"]==data["manifest_sha256"],"R3 ID")
            view = obj["native_compatibility_view"]
            check(view["radii"][:4]==[8,16,32,64],"native grid")
            receipts[label] = view
    check(Counter(k.split("-")[1] for k in receipts)=={"g6":50,"g7":8},"R3 sample count")
    return receipts


def compare():
    table = read_records(HERE/"extra.csv",HERE/"sensitivity.jsonl")
    mismatch = []
    archive = historical()
    for key,view in archive.items():
        row = table[key]
        check(view["source_graph_sha256"]==row["graph"] and
              view["snapshot_sha256"]==row["snapshot"],"historical graph")
        check(view["ball_volume"][3]*32==int(row["native_S64"]),"historical mean")
        n = view["n"]
        if (10*int(row["S64"])<=n*n)!=(10*int(row["native_S64"])<=n*32):
            mismatch.append(key)
    print("Matching historical means",len(archive),"different exact decisions",sorted(mismatch))


if __name__=="__main__":
    compare()
