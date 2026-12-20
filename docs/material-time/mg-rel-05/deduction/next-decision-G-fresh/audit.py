"""Independent native Network replay and passive terminal-ancestry hash audit."""
import argparse
import json
from pathlib import Path
import sys

import numpy as np

HERE=Path(__file__).resolve().parent
LAB=HERE.parents[1]
sys.path.insert(0,str(LAB/"review04"))
from check04 import Network
sys.path.insert(0,str(HERE.parent/"next-decision-G-modes"))
from modes import digest,switched
from fresh import NAMESPACE,ATTEMPTS,edits_for,atomic


def advance(base,rng,limit,owner=None):
    while len(base.edges)<limit:
        slot=int(rng[0].integers(len(base.edges)))
        birth=base.branch(slot,*(stream.random() for stream in rng[1:]))[1]
        base.change(slot,birth)
        if owner is not None:
            label=owner[slot]
            owner[slot]=owner[-1]
            owner.pop()
            owner.extend([-1]*6)
            owner[-1 if birth else -5]=label


def audit(directory):
    checked=0
    roots=0
    skipped=[]
    hashes=[]
    for h in range(1,ATTEMPTS+1):
        p=json.loads((directory/"predictions"/f"h{h:02d}.json").read_text())
        t=json.loads((directory/"targets"/f"h{h:02d}.json").read_text())
        if not p["eligible"] or any(r["status"]!="SELECTED" for r in p["roots"]):
            skipped.append(h)
            continue
        for proot,troot in zip(p["roots"],t["roots"]):
            root=proot["root"]
            assert root==troot["root"]
            rng=[np.random.default_rng([NAMESPACE,h,s]) for s in range(4)]
            base=Network(root)
            advance(base,rng,216)
            initial=np.asarray(base.edges,dtype="<i4")
            assert digest(initial.tobytes())==proot["choice"]["edges_sha256"]
            assert digest(np.asarray(base.tags(),dtype="<i4").tobytes())==proot["choice"]["tags_sha256"]
            ends={band:switched(initial,edits_for(proot["choice"],band))[:,1] for band in ("short","middle","far")}
            owner=list(range(216))
            for g in (5,6):
                advance(base,rng,6**g,owner)
                raw=np.asarray(base.edges,dtype="<i4")
                labels=np.asarray(owner)
                positions=np.flatnonzero(labels>=0)
                assert np.array_equal(np.sort(labels[positions]),np.arange(216))
                if g==5:
                    assert digest(raw.tobytes())==proot["prediction"]["control5_sha256"]
                    assert digest(bytes(base.bits))==proot["prediction"]["births5_sha256"]
                degree=np.bincount(raw.ravel())
                for target in troot["arms"]:
                    arm=target["arm"]
                    levels=[r for r in target["levels"] if r["g"]==g]
                    if not levels:
                        continue
                    edges=raw.copy()
                    edges[positions,1]=ends[arm][labels[positions]]
                    assert np.array_equal(degree,np.bincount(edges.ravel()))
                    expected=levels[0]["edges_sha256"]
                    assert digest(edges.tobytes())==expected
                    checked+=1
                    hashes.append(dict(h=h,root=root,arm=arm,g=g,sha256=expected))
            roots+=1
    atomic(directory/"graph-audit.json",dict(roots=roots,checked_target_graphs=checked,skipped_history=skipped,hashes=hashes))


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--out",type=Path,default=HERE)
    audit(parser.parse_args().out)
