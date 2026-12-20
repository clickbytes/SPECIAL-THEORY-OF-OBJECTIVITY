"""Fresh A/B training graph generation with native tracked grammar semantics."""
import json
from pathlib import Path
import sys
import numpy as np

HERE=Path(__file__).resolve().parent
LAB=HERE.parents[1]
sys.path.insert(0,str(LAB))
import mechanisms as native

NS=0x45354447
RULES=("A","B")
KERNELS=("candidate","identity")
HISTORIES=tuple(range(1,9))


def grammars():
    spec=json.loads((LAB/"models.json").read_text())["grammars"]
    return {k:native.Grammar(k,tuple(map(tuple,spec[k]["T"])),tuple(map(tuple,spec[k]["D"]))) for k in RULES}


def snapshots(h,root,rule,kernel,gmax):
    grammar=grammars()[rule]
    graph=native.TrackedGraph(root,grammar)
    rng=[np.random.default_rng([NS,h,i]) for i in (0,1,2)]
    targets={6**g:g for g in range(3,gmax+1)}
    while len(graph.edges)<6**gmax:
        slot=int(rng[0].integers(len(graph.edges)))
        u,v=rng[1].random(2);proposal=rng[2].random()
        edge=graph.edges[slot]
        parent=graph.tags[edge];birth=parent
        if u>=.5:
            if v<.25:birth=1-parent
            elif kernel=="candidate":
                neighbors=sorted(graph.neighbors(edge))
                if neighbors:birth=graph.tags[neighbors[int(proposal*len(neighbors))]]
        graph.replace(slot,birth)
        if len(graph.edges) in targets:
            g=targets[len(graph.edges)]
            # Capture only the current prefix. No growth beyond stage bound.
            raw=np.asarray(graph.edges,dtype="<i4")
            assert np.count_nonzero([graph.tags[e] for e in graph.edges])==graph.d_count
            yield g,raw,float(graph.d_count/len(graph.edges))
