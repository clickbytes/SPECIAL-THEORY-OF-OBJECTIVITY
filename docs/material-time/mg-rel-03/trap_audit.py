"""Independent adjacency-list bridge audit and multi-scale smaller-side union."""
from collections import deque
from pathlib import Path
import hashlib
import json
import numpy as np
import run

HERE=run.HERE


def adjacency(edges,n):
    neighbors=[[] for _ in range(n)]
    seen=set()
    for a,b in edges:
        a,b=int(a),int(b)
        edge=(min(a,b),max(a,b))
        assert a!=b and edge not in seen
        seen.add(edge)
        neighbors[a].append(b)
        neighbors[b].append(a)
    assert max(map(len,neighbors))<=3
    return neighbors


def cut_intervals(neighbors):
    """DFS subtree interval of one side of each bridge."""
    n=len(neighbors)
    discovery=[-1]*n
    low=[0]*n
    parent=[-1]*n
    discovery[0]=0
    size=[1]*n
    stack=[(0,0)]
    visited=1
    cuts=[]
    while stack:
        node,offset=stack[-1]
        if offset<len(neighbors[node]):
            child=neighbors[node][offset]
            stack[-1]=(node,offset+1)
            if child==parent[node]:continue
            if discovery[child]<0:
                discovery[child]=visited
                low[child]=visited
                visited+=1
                parent[child]=node
                stack.append((child,0))
            else:
                low[node]=min(low[node],discovery[child])
        else:
            stack.pop()
            predecessor=parent[node]
            if predecessor>=0:
                if low[node]>discovery[predecessor]:
                    cuts.append((discovery[node],size[node],node,predecessor))
                low[predecessor]=min(low[predecessor],low[node])
                size[predecessor]+=size[node]
    assert visited==n
    return cuts


def union_counts(cuts,n,cutoffs):
    counts={}
    for radius in sorted(set(cutoffs)):
        diff=np.zeros(n+1,dtype=np.int32)
        for start,size,_,_ in cuts:
            if min(size,n-size)>radius:continue
            if size<=n-size:
                diff[start]+=1;diff[start+size]-=1
            else:
                diff[0]+=1;diff[start]-=1
                diff[start+size]+=1;diff[n]-=1
        counts[str(radius)]=int(np.count_nonzero(np.cumsum(diff[:-1])>0))
    return counts


def direct_small(neighbors,edges,cutoffs):
    n=len(neighbors); unions={str(r):set() for r in cutoffs}; bridge_count=0
    for a,b in edges:
        a,b=int(a),int(b)
        work=deque([a]); visited={a}
        while work:
            u=work.popleft()
            for v in neighbors[u]:
                if (u==a and v==b) or (u==b and v==a) or v in visited:continue
                visited.add(v);work.append(v)
        if b in visited:continue
        bridge_count+=1
        other=set(range(n))-visited
        if len(visited)>len(other):visited=other
        for radius in cutoffs:
            if len(visited)<=radius:unions[str(radius)].update(visited)
    return bridge_count,{key:len(val) for key,val in unions.items()}


def audit(path):
    row=json.loads(path.read_text())
    source=path.with_suffix(".npz")
    assert hashlib.sha256(source.read_bytes()).hexdigest()==row["snapshot_sha256"]
    with np.load(source) as d:
        n=int(d["n"]);edges=d["edges"]
    assert run.hash_edges(edges)==row["graph_sha256"]
    neighbors=adjacency(edges,n)
    cuts=cut_intervals(neighbors)
    cutoffs=[16,64,256,1024,int(.01*n),int(.05*n),n//2]
    counts=union_counts(cuts,n,cutoffs)
    assert len(cuts)==row["bridges"]["count"]
    for cutoff in (16,64):
        assert counts[str(cutoff)]==round(n*row["bridges"][f"F{cutoff}"])
    if n==174:
        c,d=direct_small(neighbors,edges,[16,64])
        assert c==len(cuts) and all(counts[k]==v for k,v in d.items())
    degrees=list(map(len,neighbors))
    if row["fraction"]:
        source_before=path.parent/path.name.replace("-10","-base")
        with np.load(source_before.with_suffix(".npz")) as base:
            initial_edges=base["edges"]
        assert np.array_equal(np.bincount(edges.ravel(),minlength=n),
                              np.bincount(initial_edges.ravel(),minlength=n))
        a={tuple(sorted(e)) for e in initial_edges.tolist()}
        b={tuple(sorted(e)) for e in edges.tolist()}
        assert len(a-b)==row["perturbation"]["changed"]
        assert len(a)==len(b) and abs(len(a-b)/len(a)-row["perturbation"]["achieved"])<1e-14
    return dict(path=str(path.relative_to(HERE)),p=row["p"],history=row["history"],family=row["family"],
                branch=row["branch"],generation=row["generation"],fraction=row["fraction"],n=n,
                actual_p=row["realized_p"],D_count=row["D_count"],bridge_count=len(cuts),
                max_smaller_side=max((min(s,n-s) for _,s,_,_ in cuts),default=0),
                F={key:value/n for key,value in counts.items()},degree_sum=sum(degrees))


def paired_summary(rows):
    summaries=[]
    families=sorted({(r["family"],r["p"],r["generation"],r["fraction"]) for r in rows})
    for family,p,g,fraction in families:
        subgroup=[r for r in rows if (r["family"],r["p"],r["generation"],r["fraction"])==(family,p,g,fraction)]
        paired=[]
        for r in subgroup:
            if r["branch"]!="lineage":continue
            matches=[x for x in subgroup if x["branch"]=="shuffle" and x["history"]==r["history"]]
            if not matches:continue
            s=matches[0]
            assert s["D_count"]==r["D_count"]
            paired.append({k:s["F"][k]-v for k,v in r["F"].items()})
        if not paired:continue
        means={}
        for key in paired[0]:
            arr=np.array([p[key] for p in paired])
            rng=run.seed(6,0,int(key)+1000*g+100*p+family)
            means[key]=dict(mean=float(arr.mean()),ci95=np.quantile(arr[rng.integers(0,len(arr),size=(10000,len(arr)))].mean(axis=1),[.025,.975]).tolist(),n=len(arr))
        summaries.append(dict(family=family,p=p,generation=g,fraction=fraction,benefit=means))
    return summaries


def main():
    paths=[]
    for base in (HERE/"data",HERE/"extension-data"):
        for p in (75,90,95):
            for d in base.glob(f"f*-p{p:03d}-h*-*"):
                if not (d.name.endswith("-lineage") or d.name.endswith("-shuffle")):continue
                for g in (3,6,7):
                    for tag in ("base","10"):
                        path=d/f"g{g}-{tag}.json"
                        if path.exists() and json.loads(path.read_text())["status"]=="COMPUTED":
                            paths.append(path)
    rows=[audit(path) for path in sorted(paths)]
    result=dict(rows=rows,paired=paired_summary(rows),count=len(rows),
                code_sha256=run.hash_file(Path(__file__)),
                protocol_sha256=run.hash_file(HERE/"ADDENDUM-01.md"))
    run.atomic_json(HERE/"trap-audit.json",result)
    for row in result["paired"]:
        if row["generation"]>=6 and row["fraction"]==.1:
            print(row["family"],row["p"],row["generation"],row["benefit"])


if __name__=="__main__":
    main()
