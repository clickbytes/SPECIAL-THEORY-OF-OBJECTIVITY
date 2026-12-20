"""Reweight untreated g3 partitions using only the later untreated control."""
import csv
import json
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "next-decision-G"
sys.path.insert(0,str(BASE))
from replay import cases, library, replay_prefix, digest, switched, Growth, Draws


def ancestor_pairs(edges, labels):
    pairs=np.sort(labels[edges],axis=1)
    pairs=pairs[pairs[:,0]!=pairs[:,1]]
    return sorted(map(tuple,pairs.tolist()))


def prefix_control(namespace,h,root,edits,index):
    rng = [np.random.default_rng([namespace,h,s]) for s in range(4)]
    size=(6**5-1)//5
    draws=Draws(np.array([rng[0].integers(1+5*i) for i in range(size)]),
                *(s.random(size) for s in rng[1:]))
    control=Growth(root)
    control.grow(draws,3)
    initial=np.asarray(control.edges,dtype="<i4")
    assert np.array_equal(initial,replay_prefix(namespace,h,root))
    arms={"control":control}
    start_edges={"control":initial}
    for arm,switches in edits.items():
        net=Growth(root)
        net.grow(draws,3)
        changed=switched(initial,switches)
        net.edges=[tuple(e) for e in changed.tolist()]
        net.reindex(len(control.incident))
        arms[arm]=net
        start_edges[arm]=changed
    labels=list(range(len(control.incident)))
    for t in range(43,size):
        slot=int(draws.slots[t])
        first=control.edges[slot][0]
        assert all(net.edges[slot][0]==first for net in arms.values())
        labels.extend([labels[first]]*4)
        control.step(draws)
        for arm,net in arms.items():
            if arm!="control":
                net.step(draws,control.births)
    labels=np.array(labels)
    mass=np.bincount(labels,weights=np.bincount(np.ravel(control.edges))).astype(int)
    assert mass.sum()==2*6**5
    for arm,net in arms.items():
        raw=np.asarray(net.edges,dtype="<i4")
        assert digest(raw.tobytes())==index[root,5,arm]["edges_sha256"]
        assert digest(start_edges[arm].tobytes())==index[root,3,arm]["edges_sha256"]
        assert ancestor_pairs(raw,labels)==ancestor_pairs(start_edges[arm],np.arange(len(mass)))
        arm_mass=np.bincount(labels,weights=np.bincount(raw.ravel())).astype(int)
        assert np.array_equal(mass,arm_mass)
    return initial,start_edges,mass


def weighted_phi(cuts,edges,mass):
    volume=cuts@mass
    assert np.all((volume>0)&(volume<mass.sum()))
    u,v=edges.T
    crossing=np.count_nonzero(cuts[:,u]!=cuts[:,v],axis=1)
    assert np.all(crossing>0)
    return crossing/np.minimum(volume,mass.sum()-volume)


def readout():
    original={}
    with (BASE/"forecasts.csv").open() as f:
        for row in csv.DictReader(f):
            original[row["cohort"],int(row["history"]),int(row["root"]),row["contrast"]]=row
    output=[]
    checked=0
    for cohort,h,root,namespace,edits,index,_ in cases():
        initial,start,mass=prefix_control(namespace,h,root,edits,index)
        d,cuts,single,_=library(initial)
        pred={}
        for arm in edits:
            values={}
            for level,m in ((3,d),(5,mass)):
                phi=weighted_phi(cuts,start[arm],m)
                winner=int(np.argmin(phi))
                values[f"single{level}"]=float(phi[single])
                values[f"multiple{level}"]=float(phi[winner])
                values[f"winner{level}"]=digest(cuts[winner].tobytes())
            pred[arm]=values
        comparisons=(("middle","short"),("far","middle"),("far","short")) if cohort=="A4r2" else (("high","low"),)
        for high,low in comparisons:
            contrast=high+"/"+low
            prior=original[cohort,h,root,contrast]
            a,b=pred[high],pred[low]
            row=dict(cohort=cohort,history=h,root=root,contrast=contrast)
            for k in ("single3","multiple3","single5","multiple5"):
                row[k]=float(np.log(a[k]/b[k]))
            for k in ("target","gap3","ritz"):
                row[k]=float(prior[k])
            row["distance"]=float(prior["distance"]) if prior["distance"] else ""
            row["gap5"]=float(np.log(index[root,5,high]["gap"]/index[root,5,low]["gap"]))
            for arm_id,arm in (("high",a),("low",b)):
                row[arm_id+"_winner3"]=arm["winner3"]
                row[arm_id+"_winner5"]=arm["winner5"]
            assert abs(row["single3"]-float(prior["single"]))<1e-12
            assert abs(row["multiple3"]-float(prior["multiple"]))<1e-12
            output.append(row)
        checked+=len(start)
    assert len(output)==800 and checked==1120
    return output,checked


def analysis(rows):
    results={}
    for cohort,contrasts in (("A4r2",("middle/short","far/middle","far/short")),
                               ("cut8pilot",("high/low",))):
        for contrast in contrasts:
            records=sorted([row for row in rows if row["cohort"]==cohort and row["contrast"]==contrast],
                           key=lambda r:(r["history"],r["root"]))
            keys=["target","single3","multiple3","single5","multiple5","ritz","gap3","gap5"]
            if cohort=="A4r2":
                keys.append("distance")
            data=np.array([[r[k] for k in keys] for r in records]).reshape(-1,2,len(keys))
            x=data.mean(axis=1)
            y=x[:,0]
            loss=(x[:,1:]-y[:,None])**2
            root_loss=(data[:,:,1:]-data[:,:,:1])**2
            idx=np.random.default_rng(20261220).integers(len(y),size=(20000,len(y)))
            scores={}
            for j,k in enumerate(keys[1:]):
                negative=x[:,j+1]<-1e-12
                scores[k]=dict(rmse=float(np.sqrt(loss[:,j].mean())),
                               root_balanced_rmse=float(np.sqrt(root_loss[:,:,j].mean())),
                               detected=int(np.sum(negative&(y<-1e-12))),
                               false_alarms=int(np.sum(negative&(y>=-1e-12))),
                               ties=int(np.sum(abs(x[:,j+1])<=1e-12)))
            deltas={}
            for k in ("single5","multiple5"):
                j=keys.index(k)-1
                comparisons={}
                for b in (k[:-1]+"3","gap3","gap5"):
                    delta=loss[:,j]-loss[:,keys.index(b)-1]
                    comparisons[b]=dict(delta_mse=float(delta.mean()),ci95=np.quantile(delta[idx].mean(axis=1),[.025,.975]).tolist())
                deltas[k]=comparisons
            adverse=[dict(history=int(i+1),**dict(zip(keys,x[i].tolist()))) for i in np.flatnonzero(y<-1e-12)]
            results[cohort+" "+contrast]=dict(histories=len(y),adverse=adverse,scores=scores,deltas=deltas,
                winners_changed_high=sum(r["high_winner3"]!=r["high_winner5"] for r in records),
                winners_changed_low=sum(r["low_winner3"]!=r["low_winner5"] for r in records))
    return results


def main():
    rows,checked=readout()
    with (HERE/"forecasts.csv").open("w") as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    (HERE/"summary.json").write_text(json.dumps(dict(g5_graphs_checked=checked,contrasts=analysis(rows)),indent=2,sort_keys=True)+"\n")


if __name__=="__main__":
    main()
