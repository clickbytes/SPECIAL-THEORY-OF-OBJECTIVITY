"""Independent slot reconstruction and raw curve semantics, plus fixed probe replay."""
import argparse
import json
from pathlib import Path
import numpy as np

from growth import NS,RULES,KERNELS,HISTORIES,grammars
from probes import RADII,TIMES,measure,sha

HERE=Path(__file__).resolve().parent


def native_independent(h,root,rule,kernel):
    grammar=grammars()[rule]
    edges=[(0,1)];tags=[root];incident=[{0},{0}]
    rng=[np.random.default_rng([NS,h,i]) for i in (0,1,2)]
    while len(edges)<6**6:
        slot=int(rng[0].integers(len(edges)))
        inherit,innovate=rng[1].random(2);proposal=rng[2].random()
        a,b=edges[slot];parent=tags[slot];birth=parent
        if inherit>=.5:
            if innovate<.25:birth=1-parent
            elif kernel=="candidate":
                neighbors=sorted((incident[a]|incident[b])-{slot},key=edges.__getitem__)
                if neighbors:birth=tags[neighbors[int(proposal*len(neighbors))]]
        for v in (a,b):incident[v].remove(slot)
        last=len(edges)-1
        if slot!=last:
            edges[slot]=edges[last];tags[slot]=tags[last]
            for v in edges[slot]:
                incident[v].remove(last);incident[v].add(slot)
        edges.pop();tags.pop()
        n=len(incident);mapping=[a,b,*range(n,n+4)]
        incident.extend(set() for _ in range(4))
        for u,v in grammar.patch(birth):
            e=(mapping[u],mapping[v])
            for w in e:incident[w].add(len(edges))
            edges.append(e);tags.append(birth)
        if len(edges) in (216,1296,7776,46656):
            g={6**g:g for g in range(3,7)}[len(edges)]
            raw=np.asarray(edges,dtype="<i4")
            yield g,raw,float(sum(tags)/len(tags))


def independent_fit(x,y,mask,obs):
    if mask.sum()<4 or np.any(y[mask]<=0):return None
    a=np.log(x[mask]);b=np.log(y[mask]);a-=a.mean();b-=b.mean()
    slope=float(a@b/(a@a))
    if obs=="ds":return -2*slope if slope<0 else None
    if slope<=0:return None
    return slope if obs=="dH" else 2/slope


def raw_semantics(probe):
    n=probe["n"]
    sources=probe["sources"]
    assert len(set(sources))==len(sources) and min(sources)>=0 and max(sources)<n
    assert len(sources)==(n if n<=256 else 32)
    assert probe["mass_error"]<1e-10
    for status in ("uniform","stationary"):
        for obs,r in probe[status].items():
            values=np.asarray(r["raw"]);mean=values.mean(axis=0)
            np.testing.assert_allclose(mean,r["curve"],rtol=1e-12,atol=1e-13)
            mask=np.asarray(r["mask"])
            condition=mean<=n/10 if obs=="dH" else mean>=10/n if obs=="ds" else mean<=.1*probe["distance_q90"]**2
            fixed=np.cumprod(condition.astype(int)).astype(bool)
            assert np.array_equal(mask,fixed)
            fit=independent_fit(np.asarray(r["x"]),mean,mask,obs)
            if fit is None:assert r["estimate"] is None
            else:assert abs(fit/r["estimate"]-1)<1e-10
            if obs=="ds":
                assert np.all(values>=0) and np.all(np.diff(values,axis=1)<=1e-12)
            if obs=="dH":
                assert np.all(np.diff(values,axis=1)>=0)
    estimates=[probe["uniform"][obs]["estimate"] for obs in ("dH","ds","dw")]
    if all(v is not None for v in estimates):
        assert abs(probe["ds_minus_2dh_over_dw"]-(estimates[1]-2*estimates[0]/estimates[2]))<1e-12


def compare(a,b,key=""):
    if isinstance(a,dict):
        assert isinstance(b,dict) and set(a)==set(b),key
        for k in a:compare(a[k],b[k],k)
    elif isinstance(a,list):
        assert len(a)==len(b),key
        for x,y in zip(a,b):compare(x,y,key)
    elif isinstance(a,float):
        assert np.isclose(a,b,rtol=1e-9,atol=1e-12),(key,a,b)
    else:assert a==b,(key,a,b)


def audit(directory,replay_subset):
    checks=0;replayed=0
    for h in HISTORIES:
        for root in (0,1):
            for rule in RULES:
                for kernel in KERNELS:
                    name=f"h{h:02d}-r{root}-{rule}-{kernel}.json"
                    train=json.loads((directory/"train"/name).read_text())
                    hold=json.loads((directory/"holdout"/name).read_text())
                    assert train["status"]==hold["status"]=="COMPUTED"
                    index={r["g"]:r for r in train["rows"]+hold["rows"]}
                    for g,raw,share in native_independent(h,root,rule,kernel):
                        row=index[g]
                        assert sha(raw)==row["edges_sha256"] and share==row["active_D_share"]
                        raw_semantics(row["probe"])
                        checks+=1
                        if replay_subset and h in (1,8) and root==0 and kernel=="candidate":
                            replay=measure(raw,int(raw.max())+1,[NS,h,20,root,g],[NS,h,21,root,g],
                                          NS+1000*h+100*root+g)
                            compare(row["probe"],replay)
                            replayed+=1
    assert checks==256
    result=dict(graph_hashes_and_raw_curve_checks=checks,full_probe_replay_subset=replayed,
                subset_definition="first and last history, root0 candidate, both rules, all g3-g6")
    (directory/"audit.json").write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(result)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--out",type=Path,default=HERE)
    parser.add_argument("--replay-subset",action="store_true")
    args=parser.parse_args();audit(args.out,args.replay_subset)
