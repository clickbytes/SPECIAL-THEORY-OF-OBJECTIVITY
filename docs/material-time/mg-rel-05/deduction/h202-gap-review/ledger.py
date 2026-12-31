"""Read-only reconciliation of the pinned release against its status summaries."""
from collections import Counter
import json
from review import LAB, census, check, sha

EXPECTED = {
    "PILOT-RELEASE.json":"c89a1a3d837d939e0d92014b94b54a8238c4d356b25fc4e854bf96aae491ee70",
    "campaign-status.json":"98e718fe11f9477d0678eb495bc67ac978281b9234335d1d6950160114f413e2",
    "campaign-audit.json":"82f475dec362db1ea499fed4e464e3e282af33005630dbb2b6578e8248b6498f",
}


def reconcile():
    for name,value in EXPECTED.items():
        check(sha(LAB/name)==value,"use pinned release for ledger comparison")
    manifest,status,audit = (json.loads((LAB/name).read_bytes()) for name in EXPECTED)
    groups = Counter()
    seen, probes = set(), set()
    for item in manifest["ledger_files"]:
        path = LAB/item["path"]
        check(sha(path)==item["sha256"],"ledger digest")
        for line in path.read_bytes().splitlines():
            row = json.loads(line)
            check(row["id"] not in seen,"duplicate task")
            seen.add(row["id"])
            key = tuple(sorted(row["experiments"]))
            groups[(key,row["kind"])] += 1
            if key==("E5","E6","E7") and row["kind"]=="probe":
                probes.add(row["id"])
    check(len(seen)==status["pilot_tasks"]==sum(status["counts"].values()),"union")
    check(audit==dict(checked=status["counts"]["COMPUTED"],errors=[]),"archive audit")
    check(status["confirm"]==status["blind"]=="NOT_RELEASED","scope")
    for experiment,counts in status["by_experiment"].items():
        check(sum(counts.values())==sum(v for (key,_),v in groups.items()
                                        if experiment in key),experiment)
    check(probes=={row["native_probe_id"] for row in census()["rows"]},"probe keys")
    pending = status["counts"]["PENDING"]
    check(pending==status["by_experiment"]["E5"]["PENDING"],"pending attribution")
    check(len(probes)==status["by_experiment"]["E6"]["PENDING"]
          ==status["by_experiment"]["E7"]["PENDING"],"probe overlap")
    growth = sum(count for (experiments,kind),count in groups.items()
                 if kind=="growth" and "E5" in experiments)
    check(growth==768 and pending-len(probes)==growth-
          status["by_experiment"]["E5"]["COMPUTED"],"growth subtotal")
    print("Release",len(seen),"reported computed",audit["checked"],
          "pending growth",pending-len(probes),"pending shared probes",len(probes))


if __name__=="__main__":
    reconcile()
