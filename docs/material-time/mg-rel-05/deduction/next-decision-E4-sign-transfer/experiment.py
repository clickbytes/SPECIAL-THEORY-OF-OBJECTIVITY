"""Fresh targeted passive sequence-matching pilot at three fixed grid cells."""
import argparse
import ctypes
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile

import numpy as np
from scipy.stats import binomtest,t

HERE=Path(__file__).resolve().parent
LAB=HERE.parents[1]
sys.path.insert(0,str(LAB))
import mechanisms as native
from recovery01.experiment import Growth,Draws

NS=0x45345447
CELLS=((0,100),(30,10),(50,25))
HISTORIES={6:range(1,33),7:range(1,9)}
CHECKS={6:{1,16,32},7:{1,8}}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def atomic(path,value):
    raw=json.dumps(value,indent=2,sort_keys=True,allow_nan=False)+"\n"
    if path.exists():assert path.read_text()==raw
    else:
        path.parent.mkdir(parents=True,exist_ok=True)
        tmp=path.with_suffix(".tmp");tmp.write_text(raw);tmp.replace(path)


def draws(h,g):
    size=(6**g-1)//5
    parent=np.random.default_rng([NS,h,0])
    branch=np.random.default_rng([NS,h,1]).random((size,2))
    neighbor=np.random.default_rng([NS,h,2]).random(size)
    return Draws(np.array([parent.integers(1+5*i) for i in range(size)]),branch[:,0],branch[:,1],neighbor)


def candidate(root,stream,q,e):
    graph=Growth(root);births=[];prefix=None
    for t,slot in enumerate(stream.slots):
        slot=int(slot);parent=graph.tags[slot];birth=parent
        if stream.inherit[t]>=q:
            if stream.innovate[t]<e:
                birth=1-parent
            else:
                u,v=graph.edges[slot]
                adjacent=sorted((graph.incident[u]|graph.incident[v])-{slot},key=graph.edges.__getitem__)
                if adjacent:
                    birth=graph.tags[adjacent[int(stream.neighbor[t]*len(adjacent))]]
        births.append(birth)
        graph.step(stream,births)
        if len(graph.edges)==6**6:
            prefix=sha(np.asarray(graph.edges,dtype="<i4").tobytes())
    assert graph.births==births
    return graph,np.asarray(births,dtype=np.uint8),prefix


def shuffled(h,births,g):
    rng=np.random.default_rng([NS,h,4])
    result=births.copy();start=0;counts=[]
    for level in range(3,g+1):
        stop=(6**level-1)//5
        result[start:stop]=rng.permutation(births[start:stop])
        a,b=int(births[start:stop].sum()),int(result[start:stop].sum())
        assert a==b
        counts.append(dict(g=level,start=start,stop=stop,D_count=a,changed=int(np.count_nonzero(result[start:stop]!=births[start:stop]))))
        start=stop
    assert start==len(births)
    return result,counts


class Mask:
    def __init__(self,tmp):
        path=Path(tmp)/"mask.so"
        subprocess.run(["g++","-O3","-std=c++17","-shared","-fPIC",str(HERE/"mask.cpp"),"-o",str(path)],check=True)
        lib=ctypes.CDLL(str(path));self.fn=lib.mask64
        self.fn.argtypes=[ctypes.c_int,ctypes.c_int,ctypes.c_void_p,ctypes.c_void_p]
        self.fn.restype=ctypes.c_int

    def run(self,edges,n,check=False):
        edges=np.asarray(edges,dtype="<i4",order="C")
        mask=np.zeros(n,dtype=np.uint8)
        count=self.fn(n,len(edges),edges.ctypes.data,mask.ctypes.data)
        assert count>=0
        if check:
            A,degree=native.mg4.run.core.adjacency(edges,n)
            metrics,masks=native.mg4.run.core.bridges(A,degree)
            assert count==metrics["count"] and np.array_equal(mask.astype(bool),masks[64])
        return dict(F64=float(mask.mean()),mask_sha256=sha(mask.tobytes()),bridges=count,independent_mask_check=check)


def perturb(graph,h,root,q,e,g,mask,check):
    edges=np.asarray(graph.edges,dtype="<i4")
    n=int(edges.max())+1
    assert n==2+4*(6**g-1)//5
    degree=np.bincount(edges.ravel())
    generator=np.random.default_rng([NS,h,10,q,e,root,g])
    pert=native.mg4.run.core.Perturbation(graph.edges,n,generator)
    base=mask.run(edges,n,check)
    base.update(edges_sha256=sha(edges.tobytes()))
    two=pert.advance(.02);ten=pert.advance(.10)
    assert two["reached"] and ten["reached"]
    disturbed=np.asarray(pert.edges,dtype="<i4")
    assert len(disturbed)==len(edges) and np.array_equal(degree,np.bincount(disturbed.ravel()))
    result=mask.run(disturbed,n,check);result.update(edges_sha256=sha(disturbed.tobytes()),perturbation=ten,intermediate=two)
    active_count=int(np.count_nonzero(graph.tags))
    return dict(base=base,disturbed=result,n=n,M=len(edges),active_D_count=active_count,active_D_share=active_count/len(edges))


def sequence_receipt(seq):
    return dict(length=len(seq),sha256=sha(seq.tobytes()),packed_hex=np.packbits(seq,bitorder="little").tobytes().hex())


def native_growth_control():
    stream=draws(100001,3)
    for q,e in CELLS:
        for root in (0,1):
            scratch,births,_=candidate(root,stream,q/100,e/100)
            graph=native.TrackedGraph(root)
            for ti,slot in enumerate(stream.slots):
                slot=int(slot);edge=graph.edges[slot];parent=graph.tags[edge];child=parent
                if stream.inherit[ti]>=q/100:
                    if stream.innovate[ti]<e/100:child=1-parent
                    else:
                        adjacent=sorted(graph.neighbors(edge))
                        if adjacent:child=graph.tags[adjacent[int(stream.neighbor[ti]*len(adjacent))]]
                assert child==births[ti]
                graph.replace(slot,child)
            assert graph.edges==scratch.edges and [graph.tags[x] for x in graph.edges]==scratch.tags


def controls(mask):
    native_growth_control()
    for n,edges,expected in ((10,[(i,(i+1)%10) for i in range(10)],0.),
                             (200,[(i,i+1) for i in range(199)],128/200),
                             (20,[(0,i) for i in range(1,20)],19/20)):
        assert abs(mask.run(edges,n,True)["F64"]-expected)<1e-14


def history(h,g,mask,previous=None):
    stream=draws(h,g);rows=[];complement={}
    for q,e in CELLS:
        for root in (0,1):
            record=dict(q=q,epsilon=e,root=root)
            try:
                graph,births,prefix=candidate(root,stream,q/100,e/100)
                if q==0 and e==100:complement[root]=births.copy()
                perm,counts=shuffled(h,births,g)
                record["block_counts"]=counts
                record["candidate_sequence"]=sequence_receipt(births)
                record["shuffle_sequence"]=sequence_receipt(perm)
                record["candidate"]=perturb(graph,h,root,q,e,g,mask,h in CHECKS[g])
                if previous is not None:
                    old=next(r for r in previous["rows"] if (r["q"],r["epsilon"],r["root"])==(q,e,root))
                    assert prefix==old["candidate"]["base"]["edges_sha256"]
                    assert sha(births[:(6**6-1)//5].tobytes())==old["candidate_sequence"]["sha256"]
                    assert sha(perm[:(6**6-1)//5].tobytes())==old["shuffle_sequence"]["sha256"]
                del graph
                graph=Growth(root)
                if previous is not None:
                    graph.grow(stream,6,perm)
                    assert sha(np.asarray(graph.edges,dtype="<i4").tobytes())==old["shuffle"]["base"]["edges_sha256"]
                graph.grow(stream,g,perm)
                record["shuffle"]=perturb(graph,h,root,q,e,g,mask,h in CHECKS[g])
                record["status"]="COMPUTED"
            except Exception as exc:
                record.update(status="TECHNICAL",error=str(exc),kind=type(exc).__name__)
            rows.append(record)
    if len(complement)==2:
        assert np.all(complement[0]+complement[1]==1)
    return dict(h=h,g=g,namespace=NS,rows=rows)


def stage(g,output):
    if g==7:
        assert len(list((output/"g6").glob("h*.json")))==32
        assert (output/"g6-index.json").exists()
    with tempfile.TemporaryDirectory() as tmp:
        mask=Mask(tmp);controls(mask)
        for h in HISTORIES[g]:
            path=output/f"g{g}"/f"h{h:02d}.json"
            if path.exists():
                result=json.loads(path.read_text())
                assert result["h"]==h and result["g"]==g and result["namespace"]==NS
            else:
                previous=json.loads((output/"g6"/f"h{h:02d}.json").read_text()) if g==7 else None
                result=history(h,g,mask,previous)
                atomic(path,result)
            print("target",g,h,[r["status"] for r in result["rows"]],flush=True)
    atomic(output/f"g{g}-index.json",dict(namespace=NS,g=g,
              histories=[dict(h=h,sha256=sha((output/f"g{g}"/f"h{h:02d}.json").read_bytes())) for h in HISTORIES[g]]))


def holm(p):
    adjusted=np.empty(len(p));running=0.
    for j,k in enumerate(np.argsort(p)):
        running=max(running,min(1,(len(p)-j)*p[k]));adjusted[k]=running
    return adjusted


def analyze(output):
    assert (output/"g6-index.json").exists(), "no completed g6 stage"
    reports={}
    arrays={}
    for g in (6,7):
        if not (output/f"g{g}-index.json").exists():continue
        X=[];missing=[]
        for h in HISTORIES[g]:
            result=json.loads((output/f"g{g}"/f"h{h:02d}.json").read_text())
            if any(r["status"]!="COMPUTED" for r in result["rows"]):
                missing.append(h);continue
            X.append([[r["shuffle"][tag]["F64"]-r["candidate"][tag]["F64"] for tag in ("base","disturbed")] for r in result["rows"]])
        data=np.asarray(X).reshape(-1,3,2,2)
        n=len(data);arrays[g]=data
        if n<2:
            reports[str(g)]=dict(missing=missing,complete=n,status="WITHHELD");continue
        mean=data.mean(axis=0)
        pairs=data.mean(axis=2)[:,:,1]
        boot=pairs[np.random.default_rng(20261221+g).integers(n,size=(20000,n))].mean(axis=1)
        se=boot.std(axis=0,ddof=1);avg=pairs.mean(axis=0)
        crit=np.quantile(np.max(abs(boot-avg)/np.where(se>0,se,np.inf),axis=1),.95,method="higher")
        tests=[]
        for i,(q,e) in enumerate(CELLS):
            direction=-1 if i==0 else 1
            success=int(np.sum(direction*pairs[:,i]>0))
            p=binomtest(success,n,.5,alternative="greater").pvalue
            half=t.ppf(1-.05/6,n-1)*pairs[:,i].std(ddof=1)/np.sqrt(n)
            tests.append(dict(q=q,epsilon=e,root_base=mean[i,:,0].tolist(),root_disturbed=mean[i,:,1].tolist(),
                              paired_mean=float(avg[i]),sign_success=success,one_sided_sign_p=p,
                              t_bonferroni=[float(avg[i]-half),float(avg[i]+half)],
                              percentile95=np.quantile(boot[:,i],[.025,.975]).tolist(),
                              descriptive_max95=[float(avg[i]-crit*se[i]),float(avg[i]+crit*se[i])]))
        adjusted=holm([r["one_sided_sign_p"] for r in tests])
        for r,p in zip(tests,adjusted):r["holm_sign_p"]=float(p)
        reports[str(g)]=dict(complete=n,missing=missing,status="EXPLORATORY" if not missing else "INCOMPLETE",contrasts=tests)
    if 6 in arrays and 7 in arrays and len(arrays[6])==32 and len(arrays[7])==8:
        reports["chronological_g7_minus_g6"]=dict(first_eight_root_averaged_disturbed=(arrays[7]-arrays[6][:8]).mean(axis=(0,2))[:,1].tolist())
    atomic(output/("report.json" if "7" in reports else "report-g6.json"),reports)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("stage",choices=("g6","g7","report"))
    parser.add_argument("--out",type=Path,default=HERE)
    args=parser.parse_args()
    if args.stage=="report":analyze(args.out)
    else:stage(int(args.stage[-1]),args.out)


if __name__=="__main__":
    main()
