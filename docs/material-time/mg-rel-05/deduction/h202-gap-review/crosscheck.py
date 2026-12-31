"""Follow-up controls after observing the g6 sample discrepancy."""
import csv
import json
from pathlib import Path
import subprocess
import sys
import tempfile

from review import CASES, HERE, check, graph, np
from volume import attach, sum_balls, RADII
from scipy.sparse.csgraph import breadth_first_order


def verify(paired, history, cases=CASES):
    with tempfile.TemporaryDirectory() as tmp:
        binary = Path(tmp)/"balls.so"
        subprocess.run(["cc","-O3","-std=c11","-Wall","-Wextra","-Werror",
                        "-fPIC","-shared",HERE/"balls.c","-o",binary],check=True)
        func = attach(binary)
        for g in (6,7):
            for case,(grammar,root,tag) in cases.items():
                key = f"g{g}-{case}"
                row = paired[key]
                n,_,a,_ = graph(case,g,history)
                if g==6 or history!=202:
                    order = breadth_first_order(a,0,directed=False,return_predecessors=False)
                    used, sums = sum_balls(func,a[order][:,order].tocsr(),False)
                    check(used==n and sums==row["sums"],"scalar BFS mismatch")
                words = [20261222,50,history,root,5000,2500,2500,g,int(tag=="10")]
                origins = np.random.default_rng(words).choice(n,32,replace=False)
                counts = np.zeros(4,dtype=np.int64)
                for origin in origins:
                    order, parent = breadth_first_order(a, int(origin), directed=False)
                    # Follow the predecessor tree level by level via sorted search.
                    parent_rank = np.empty(n,dtype=np.int32)
                    parent_rank[order] = np.arange(n)
                    rank = parent_rank[parent[order[1:]]]
                    check(np.all(np.diff(rank)>=0),"BFS parent order")
                    end = 1
                    for hop in range(1,65):
                        end = 1 + np.searchsorted(rank,end,side="left")
                        if hop in RADII:
                            counts[RADII.index(hop)] += end
                if history in (201,204):
                    check(counts[3]==row["native_S64"], "32-source mismatch")
                else:
                    check(counts.tolist()==row["sample_sums"], "32-source mismatch")
                print(history,key,"PASS",flush=True)


if __name__=="__main__":
    path = Path(sys.argv[1]) if len(sys.argv)>1 else HERE/"paired.json"
    if path.suffix==".csv":
        for h in (204,201):
            with path.open() as stream:
                spot = {r["id"][5:]:dict(native_S64=int(r["native_S64"]),
                        sums=[int(r["S"+str(k)]) for k in RADII])
                        for r in csv.DictReader(stream)
                        if r["id"] in {f"h{h}-g6-B0-base",f"h{h}-g7-B0-base"}}
            verify(spot,h,{"B0-base":CASES["B0-base"]})
    elif path.suffix==".jsonl":
        records = [json.loads(l) for l in path.read_bytes().splitlines()]
        second = {r["id"][5:]:r["row"] for r in records if r["id"].startswith("h203-")}
        verify(second,203)
    else:
        verify(json.loads(path.read_bytes()),202)
