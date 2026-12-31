"""Reconcile both histories. Rates are conditional on fixed graphs."""
from collections import Counter
import json
from pathlib import Path
import sys

from review import CASES, HERE, check, graph
from sensitivity import DRAWS, SIZES, choose_history, wilson


def summarize(path):
    records = [json.loads(line) for line in path.read_bytes().splitlines()]
    expected = [f"h{h}-g{g}-{c}" for h in (203,202) for g in (6,7) for c in CASES]
    check(choose_history()==203 and [r["id"] for r in records]==expected, "missing or reordered case")
    old = json.loads((HERE/"paired.json").read_bytes())
    totals = Counter()
    by_id = {}
    mismatches = []
    for record in records:
        name = record["id"]
        check("status" not in record, name+" unresolved")
        h,g,case = name.split("-",2)
        n,_,_,identity = graph(case,int(g[1:]),int(h[1:]))
        row = record["row"]
        check(row["n"]==n and row["graph"]==identity["graph"] and
              row["snapshot"]==identity["snapshot"],"snapshot")
        if h=="h202":
            check(row==old[g+"-"+case],"h202 replay")
        sums = row["sums"]
        check(len(sums)==4 and sums==sorted(sums) and
              all(n<=s<=n*n and (s-n)%2==0 for s in sums),"undirected counts")
        check(row["pass_exact"]==(10*sums[3]<=n*n) and
              row["pass_sample"]==(10*row["sample_sums"][3]<=32*n),"gate")
        if row["pass_exact"]!=row["pass_sample"]:
            mismatches.append(name)
        by_id[name] = row["pass_exact"]
        check(record["draws"]==DRAWS,"sample size")
        rates = []
        for size in SIZES:
            data = record["rates"][str(size)]
            e = data["errors"]
            check(0<=e<=DRAWS and data["interval"]==wilson(e),"Wilson interval")
            totals[size] += e
            rates.append(e)
        print(name,round(sums[3]/n,3),row["sample_sums"][3]/32,row["pass_exact"],rates)
    for h in (202,203):
        transitions = Counter(tuple(by_id[f"h{h}-g{g}-{case}"] for g in (6,7))
                              for case in CASES)
        print(h,dict(transitions))
    print("Native sample mismatches",mismatches)
    print("Monte Carlo errors per",len(records)*DRAWS,"draws",dict(totals))


if __name__=="__main__":
    summarize(Path(sys.argv[1]) if len(sys.argv)>1 else HERE/"sensitivity.jsonl")
