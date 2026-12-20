"""Post-readout independent small-graph checks, and descriptive score sensitivity."""
import csv
import json
from pathlib import Path
import sys
import numpy as np
from scipy.linalg import eigh

from replay import (HERE, LAB, cases, digest, library, score, switched, replay_prefix,
                    conductance, graph_laplacian, ARCHIVE, canonical, bridge_partitions)
sys.path.insert(0,str(LAB/"review04"))
from check04 import Network


def native_control(ns, h, root):
    rng = [np.random.default_rng([ns,h,s]) for s in range(4)]
    graph = Network(root)
    for i in range(43):
        slot = int(rng[0].integers(1+5*i))
        birth = graph.branch(slot, *(s.random() for s in rng[1:]))[1]
        graph.change(slot,birth)
    return np.asarray(graph.edges,dtype="<i4")


def independent_gap(raw):
    n = int(raw.max()) + 1
    incidence = np.zeros((len(raw),n))
    for i,(u,v) in enumerate(raw):
        incidence[i,u],incidence[i,v] = 1,-1
    degree = np.diag((incidence**2).sum(axis=0))
    values = eigh(incidence.T@incidence,degree,eigvals_only=True,subset_by_index=[0,2])
    assert abs(values[0])<1e-12 and values[1]>1e-12
    return values[1]


def audit_graphs():
    max_error = 0.
    minimum_boundary = float("inf")
    count = 0
    roots = 0
    minimum_ritz_ratio = float("inf")
    exact_tie_roots = 0
    flipped_score_differences = []
    flipped_single_differences = []
    for cohort,h,root,ns,edits,index,_ in cases():
        original=native_control(ns,h,root)
        assert np.array_equal(original,replay_prefix(ns,h,root))
        d,cuts,single,vectors=library(original)
        roots += 1
        values = eigh(graph_laplacian(original,d),eigvals_only=True,subset_by_index=[0,9])
        minimum_boundary=min(minimum_boundary,float((values[9]-values[8])/values[8]))
        assert (values[9]-values[8])/values[8]>1e-8
        if any(len(np.unique(vectors[:,j]/np.sqrt(d)))<len(d) for j in range(4)):
            exact_tie_roots+=1
        # A legal eigenvector sign reversal tests sensitivity of exact-tie prefix rules.
        flipped_subsets={}
        flipped_first=set()
        for j in range(4):
            potential=-vectors[:,j]/np.sqrt(d)
            order=np.lexsort((np.arange(len(d)),potential))
            side=np.zeros(len(d),dtype=bool)
            for i in order[:-1]:
                side[i]=True
                part=canonical(side)
                flipped_subsets[part.tobytes()]=part
                if j==0:
                    flipped_first.add(part.tobytes())
        for part in bridge_partitions(original,len(d)):
            flipped_subsets[part.tobytes()]=part
        flipped_keys=sorted(flipped_subsets)
        flipped=np.stack([flipped_subsets[k] for k in flipped_keys])
        phi=conductance(flipped,original,d)
        flipped_single=min((i for i,k in enumerate(flipped_keys) if k in flipped_first),
                           key=lambda i:(phi[i],flipped_keys[i]))
        for arm,raw in [("control",original),*((k,switched(original,x)) for k,x in edits.items())]:
            assert digest(raw.tobytes())==index[root,3,arm]["edges_sha256"]
            target=index[root,3,arm]["gap"]
            gap=independent_gap(raw)
            max_error=max(max_error,abs(gap/target-1))
            assert abs(gap/target-1)<1e-7
            # Verify cut crossing count of the selected witness by explicit edge iteration.
            result=score(raw,d,cuts,single,vectors)
            flipped_phi=conductance(flipped,raw,d)
            flipped_score_differences.append(abs(float(np.log(flipped_phi.min()/result["multiple"]))))
            flipped_single_differences.append(abs(float(np.log(flipped_phi[flipped_single]/result["single"]))))
            winner=next(i for i,cut in enumerate(cuts) if digest(cut.tobytes())==result["winning_cut"])
            cut=cuts[winner]
            crossing=sum(cut[u]!=cut[v] for u,v in raw)
            mass=sum(int(d[i]) for i in range(len(d)) if cut[i])
            assert abs(crossing/min(mass,d.sum()-mass)-result["multiple"])<1e-14
            minimum_ritz_ratio=min(minimum_ritz_ratio,result["ritz"]/gap)
            assert result["ritz"]/gap >= 1-1e-9
            count+=1
    return dict(graphs=count,roots=roots,max_g3_gap_relative_error=max_error,
                min_relative_ritz_boundary_separation=minimum_boundary,
                exact_potential_tie_roots=exact_tie_roots,min_ritz_gap_ratio=minimum_ritz_ratio,
                flipped_multiple_changed=sum(x>1e-12 for x in flipped_score_differences),
                flipped_single_changed=sum(x>1e-12 for x in flipped_single_differences),
                flipped_multiple_max_log_delta=max(flipped_score_differences),
                flipped_single_max_log_delta=max(flipped_single_differences))


def sensitivity():
    rows=list(csv.DictReader((HERE/"forecasts.csv").open()))
    output={}
    for cohort, contrasts in (("A4r2",("middle/short","far/middle","far/short")),
                               ("cut8pilot",("high/low",))):
        for contrast in contrasts:
            selected=[r for r in rows if r["cohort"]==cohort and r["contrast"]==contrast]
            selected.sort(key=lambda r:(int(r["history"]),int(r["root"])))
            keys=["target","single","multiple","ritz","zero","gap3",
                  "original" if cohort=="cut8pilot" else "distance"]
            data=np.array([[float(r[k]) for k in keys] for r in selected]).reshape(-1,2,len(keys))
            loss_root=(data[:,:,1:]-data[:,:,:1])**2
            loss_pooled=(data[:,:,1:].mean(axis=1)-data[:,:,:1].mean(axis=1))**2
            idx=np.random.default_rng(20261220).integers(len(data),size=(20000,len(data)))
            tests={}
            for name in ("multiple","ritz","gap3"):
                j=keys.index(name)-1
                comp={}
                for baseline in (keys[-1],"gap3"):
                    b=keys.index(baseline)-1
                    delta=loss_pooled[:,j]-loss_pooled[:,b]
                    comp[baseline]=dict(delta_mse=float(delta.mean()),ci95=np.quantile(delta[idx].mean(axis=1),[.025,.975]).tolist())
                tests[name]=comp
            result=dict(root_balanced_rmse=dict(zip(keys[1:],np.sqrt(loss_root.mean(axis=(0,1))).tolist())),
                        root_rmse=[dict(zip(keys[1:],np.sqrt(loss_root[:,r,:].mean(axis=0)).tolist())) for r in (0,1)],
                        paired_tests=tests)
            if cohort=="A4r2" and contrast=="far/short":
                reversals=[]
                for h in np.flatnonzero(data[:,:,0].mean(axis=1)<0)+1:
                    rec=json.loads((ARCHIVE/"A4r2/history"/f"h{h:03d}.json").read_text())["record"]
                    gap={(r["g"],r["root"],r["band"]):r["gap"] for r in rec["measurements"]}
                    earlier=float(np.mean([np.log(gap[5,r,"far"]/gap[5,r,"short"]) for r in (0,1)]))
                    item=dict(history=int(h),gap5=earlier,**dict(zip(keys,data[h-1].mean(axis=0).tolist())),
                              changed_cut_roots=sum(r["cut_high"]!=r["cut_low"] for r in selected if int(r["history"])==h))
                    reversals.append(item)
                result["negative_histories"]=reversals
            output[cohort+" "+contrast]=result
    return output


if __name__=="__main__":
    result=dict(graphs=audit_graphs(),scores=sensitivity())
    (HERE/"audit.json").write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
