"""Independent selection and native slot-ancestry audit of enriched target sample."""
import argparse
import json
from pathlib import Path
import sys
import numpy as np

HERE=Path(__file__).resolve().parent
LAB=HERE.parents[1]
sys.path.insert(0,str(LAB/"review04"))
from check04 import Network
from rare import NS,N,CAPS,BANDS,digest,edits_for,switched,atomic


def advance(base,rng,limit,owner=None,slots=None):
    while len(base.edges)<limit:
        i=int(rng[0].integers(len(base.edges)))
        if slots is not None:slots.append(i)
        birth=base.branch(i,*(s.random() for s in rng[1:]))[1]
        base.change(i,birth)
        if owner is not None:
            label=owner[i];owner[i]=owner[-1];owner.pop();owner.extend([-1]*6)
            owner[-1 if birth else -5]=label


def audit(output):
    index=json.loads((output/"prediction-index.json").read_text())
    predictions={}
    for item in index["predictions"]:
        path=output/"predictions"/f"h{item['h']:03d}.json"
        assert digest(path.read_bytes())==item["sha256"]
        result=json.loads(path.read_text())
        assert result["status"]==item["status"]
        if result["status"]=="PREDICTED":
            for k,score in result["scores"].items():
                a=float(np.mean([np.log(r["prediction"]["arms"][1][k]/r["prediction"]["arms"][0][k]) for r in result["roots"]]))
                assert abs(a-score)<1e-14
            x=result["scores"]["harmonic5"]
            assert result["stratum"]==("negative" if x<-1e-12 else "near" if x<=np.log(1.1) else "strong")
        predictions[result["h"]]=result
    rng=np.random.default_rng([NS,12345,30])
    selected=[]
    for name,cap in CAPS.items():
        ids=[h for h in range(1,N+1) if predictions[h].get("stratum")==name]
        n=min(cap,len(ids));sample=sorted(map(int,rng.choice(ids,size=n,replace=False))) if n<len(ids) else ids
        actual=index["strata"][name]
        assert actual["population_ids"]==ids and actual["selected_ids"]==sample
        assert actual["inclusion_probability"]==(n/len(ids) if ids else None)
        selected.extend(sample)
    hashes=[]
    controls=0
    for h in sorted(selected):
        pred=predictions[h]
        target=json.loads((output/"targets"/f"h{h:03d}.json").read_text())
        for pr,tr in zip(pred["roots"],target["roots"]):
            root=pr["root"];assert root==tr["root"]
            rng=[np.random.default_rng([NS,h,s]) for s in range(4)]
            base=Network(root);slots=[]
            advance(base,rng,216,slots=slots)
            original=np.asarray(base.edges,dtype="<i4")
            assert digest(original.tobytes())==pr["choice"]["edges_sha256"]
            ends={arm:switched(original,edits_for(pr["choice"],arm))[:,1] for arm in BANDS}
            owner=list(range(216))
            advance(base,rng,6**5,owner,slots)
            assert digest(np.asarray(base.edges,dtype="<i4").tobytes())==pr["prediction"]["control5_sha256"]
            assert digest(bytes(base.bits))==pr["prediction"]["births5_sha256"]
            assert digest(np.asarray(slots,dtype="<i4").tobytes())==pr["prediction"]["slots5_sha256"]
            controls+=1
            advance(base,rng,6**6,owner,slots)
            raw=np.asarray(base.edges,dtype="<i4");labels=np.asarray(owner)
            positions=np.flatnonzero(labels>=0)
            assert np.array_equal(np.sort(labels[positions]),np.arange(216))
            degree=np.bincount(raw.ravel())
            for arm in tr["arms"]:
                if "edges_sha256" not in arm:continue
                edges=raw.copy();edges[positions,1]=ends[arm["arm"]][labels[positions]]
                assert np.array_equal(degree,np.bincount(edges.ravel()))
                value=digest(edges.tobytes());assert value==arm["edges_sha256"]
                hashes.append(dict(h=h,root=root,arm=arm["arm"],sha256=value))
    atomic(output/"audit.json",dict(predictions_verified=len(predictions),selected_verified=len(selected),
                                    control_prefix_hashes=controls,target_graph_hashes=len(hashes),hashes=hashes))


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--out",type=Path,default=HERE)
    audit(parser.parse_args().out)
