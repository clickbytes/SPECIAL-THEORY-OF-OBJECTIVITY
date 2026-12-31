"""Audit the coverage extension. Recompute the table without fitting a model."""
import argparse
from collections import Counter
import csv
import json
from pathlib import Path
import re

from extend import COLUMNS, HISTORIES, record
from review import CASES, HERE, check, graph
from sensitivity import SIZES, DRAWS, wilson


def read_records(extra, primary):
    with extra.open() as stream:
        reader = csv.DictReader(stream)
        check(reader.fieldnames==COLUMNS,"columns")
        rows = list(reader)
    expected = [f"h{h}-g{g}-{c}" for h in HISTORIES for g in (6,7) for c in CASES]
    check([r["id"] for r in rows]==expected,"extension keys")
    for line in primary.read_bytes().splitlines():
        r = json.loads(line)
        rows.append(dict(zip(COLUMNS,record(r["id"],r))))
    data = {r["id"]:r for r in rows}
    keys = {f"h{h}-g{g}-{c}" for h in range(201,209) for g in (6,7) for c in CASES}
    check(len(rows)==128 and keys==set(data),"complete denominators")
    return data


def summarize(data, intervals=False):
    totals = Counter()
    mistakes, missing = [], []
    passing = {}
    means = {}
    stats = Counter()
    for key,r in sorted(data.items()):
        h,g,case = key.split("-",2)
        h,g = int(h[1:]),int(g[1:])
        if r["status"]!="COMPLETE":
            missing.append((key,r["status"]))
            continue
        n,_,_,proof = graph(case,g,h)
        check(r["graph"]==proof["graph"] and r["snapshot"]==proof["snapshot"],"graph digest")
        check(re.fullmatch("[a-f0-9]{64}",r["sizes_sha256"]),"size vector digest")
        a = [int(r["S"+str(i)]) for i in (8,16,32,64)]
        check(a==sorted(a) and all(n<=x<=n*n and (x-n)%2==0 for x in a),"pair totals")
        ok = (10*a[3]<=n*n)
        sampled = (10*int(r["native_S64"])<=32*n)
        passing[(h,g,case)] = ok
        means[(h,g,case)] = a[3]/n
        stats[(h,g)] += int(ok)
        if ok!=sampled:
            mistakes.append((key, "false exclusion" if ok else "false inclusion"))
        for size in SIZES:
            errors = int(r["errors"+str(size)])
            check(0<=errors<=DRAWS,"Monte Carlo count")
            totals[size] += errors
            if intervals:
                print(key,size,errors,DRAWS,*wilson(errors))
    print("history, g6 passes, g7 passes, transition counts")
    aggregate = Counter()
    for h in range(201,209):
        trans = Counter()
        for case in CASES:
            pair = tuple(passing.get((h,g,case)) for g in (6,7))
            trans["incomplete" if None in pair else
                  "/".join("pass" if x else "fail" for x in pair)] += 1
        print(h,stats[(h,6)],stats[(h,7)],dict(trans))
        aggregate.update(trans)
    print("all pairs",dict(aggregate))
    for g in (6,7):
        values = [value for (_,generation,_),value in means.items() if generation==g]
        if values:
            print(g,"V64 range",min(values),max(values))
    print("V64 increases",sum(means[h,7,c]>means[h,6,c] for h in range(201,209)
                              for c in CASES if (h,7,c) in means and (h,6,c) in means))
    print("missing",missing)
    print("native sample disagreements",mistakes)
    print("conditional errors per",len(passing)*DRAWS,"draws",dict(totals))


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primary",type=Path,default=HERE/"sensitivity.jsonl")
    parser.add_argument("--extra",type=Path,default=HERE/"extra.csv")
    parser.add_argument("--intervals",action="store_true")
    args = parser.parse_args()
    summarize(read_records(args.extra,args.primary),args.intervals)
