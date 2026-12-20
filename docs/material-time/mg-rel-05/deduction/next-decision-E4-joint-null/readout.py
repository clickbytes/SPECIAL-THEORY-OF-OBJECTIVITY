"""Authenticated full E4 pilot fixed-root and geometry readout; no partial grid."""
from bisect import bisect_right
import argparse
import csv
from itertools import product
import json
from pathlib import Path
import sys

import numpy as np

HERE=Path(__file__).resolve().parent
LAB=HERE.parents[1]
sys.path.insert(0,str(LAB))
from pilot_geometry_adapter import sha256
from e4_refinement import design
from calibrate import rank_p

PAIRS=tuple((int(r["q"]),int(r["epsilon"])) for r in csv.DictReader((HERE/"pairs.csv").open()))
HISTORIES=tuple(range(201,209))
KERNELS=("candidate","balanced","identity","shuffle")
SIZES=(3,4,5,6)
ALPHAS=np.arange(50,151,5)/100


def receipt_gate(root,receipt,expected_sha):
    assert receipt.parent.resolve()==(root/"window-evidence").resolve()
    assert sha256(receipt)==expected_sha
    manifest={line.split()[1]:line.split()[0] for line in (receipt.parent/"SHA256SUMS").read_text().splitlines() if line.strip()}
    assert manifest.get(receipt.name)==expected_sha
    r=json.loads(receipt.read_text())
    assert r["lane"]=="pilot"
    status=r["summaries"]["campaign-status.json"]
    assert status["by_experiment"]["E4"]=={"COMPUTED":8000}
    assert status["confirm"]==status["blind"]=="NOT_RELEASED"
    assert r["summaries"]["campaign-audit.json"]["errors"]==[] and r["summaries"]["campaign-audit.json"]["checked"]>=8000
    release=root/"PILOT-RELEASE.json"
    assert sha256(release)==r["release_sha256"]
    return json.loads(release.read_text()),r


def ledger(root,release):
    expected=set(product(PAIRS,HISTORIES,(0,1),KERNELS))
    rows={}
    assert release["stage"]=="pilot" and release["confirm"]==release["blind"]=="NOT_RELEASED"
    for file in release["ledger_files"]:
        path=root/file["path"]
        assert sha256(path)==file["sha256"]
        for line in path.open():
            row=json.loads(line)
            t=row.get("task",{})
            if t.get("family")!=50 or row["kind"]!="growth" or "E4" not in row["experiments"]:
                continue
            assert t["a"]==t["b"] and t["grammar"] in ("TD","A")
            assert t.get("schedule","uniform_edge")=="uniform_edge" and t.get("initial_graph","single_edge")=="single_edge"
            assert row["gmax"]>=6
            key=((t["q"],t["a"]),t["history"],t["root"],t["kernel"])
            assert key in expected and key not in rows
            rows[key]=row
    assert set(rows)==expected
    return rows


def checked_json(root,manifest,rel):
    path=(root/rel).resolve()
    assert root.resolve() in path.parents
    item=manifest[rel]
    assert path.stat().st_size==item["size"] and sha256(path)==item["sha256"],rel
    return json.loads(path.read_text()),item["sha256"]


def load(root,release,rows):
    data=[]
    for key in sorted(rows):
        (q,e),h,r,k=key
        row=rows[key];task=row["task"];taskkey=row["id"].split(":",1)[1]
        import hashlib
        state_path=root/"state"/(hashlib.sha256(row["id"].encode()).hexdigest()+".json")
        state=json.loads(state_path.read_text())
        assert state["id"]==row["id"] and state["status"]=="COMPUTED"
        assert state["code_sha256"]==release["code_sha256"]
        assert state["task"]["task"]==task and state["task"]["gmax"]>=6
        items=state["output_manifest"]
        manifest={x["path"]:x for x in items}
        assert len(manifest)==len(items)
        state_sha=sha256(state_path)
        for g in SIZES:
            raw=[];hashes=[]
            for tag in ("growth","base","10"):
                result,digest=checked_json(root,manifest,f"data/{taskkey}/g{g}-{tag}.json")
                assert result["generation"]==g and result["task"]==task
                raw.append(result);hashes.append(digest)
            growth,base,ten=raw;M=6**g;steps=(M-1)//5
            assert growth["n"]==2+4*steps and growth["total_substitutions"]==steps
            assert base["edge_count"]==ten["edge_count"]==M
            assert growth["graph_sha256"]==base["graph_sha256"]
            count=growth["local"]["active_D_count"];birth=growth["D_count"]
            assert type(count) is int and 0<=count<=M and type(birth) is int and 0<=birth<=steps
            assert abs(growth["local"]["active_D_share"]-count/M)<1e-14
            assert base["local"]["active_D_count"]==count
            f64base=base["bridges"]["F64"];f64ten=ten["bridges"]["F64"]
            assert 0<=f64base<=1 and 0<=f64ten<=1
            local=growth["local"];drift=local["cumulative_drift"]
            data.append(dict(q=q,epsilon=e,history=h,root=r,kernel=k,g=g,taskkey=taskkey,
                             active_D_count=count,active_D_share=count/M,cumulative_D_count=birth,
                             cumulative_D_share=birth/steps,F64_base=f64base,F64_10=f64ten,
                             copy=drift.get("copy"),innovation=drift.get("innovation"),
                             realized=drift.get("realized"),drift_residual=local.get("drift_residual"),
                             state_sha256=state_sha,growth_sha256=hashes[0],base_sha256=hashes[1],ten_sha256=hashes[2]))
    assert len(data)==32000
    return data


def add(bits,planes,shift=0):
    for i in range(shift,len(planes)):
        if not bits:break
        carry=bits&planes[i];planes[i]^=bits;bits=carry
    assert not bits


def subtract(bits,planes):
    for i in range(len(planes)):
        if not bits:break
        borrow=bits&~planes[i];planes[i]^=bits;bits=borrow
    assert not bits


def count(planes,c):
    return sum(((value>>c)&1)<<i for i,value in enumerate(planes))


def identity_replay(h):
    parent=np.random.default_rng(np.random.SeedSequence([20261222,50,h,0]))
    branch=np.random.default_rng(np.random.SeedSequence([20261222,50,h,1]))
    q=sorted(set(x/100 for x,y in PAIRS));e=sorted(set(y/100 for x,y in PAIRS))
    masks={(i,j):sum(1<<c for c,(x,y) in enumerate(PAIRS)
                     if q.index(x/100)<i and e.index(y/100)>=j)
           for i in range(len(q)+1) for j in range(len(e)+1)}
    allbits=(1<<len(PAIRS))-1
    edges=[allbits];active=[allbits]+[0]*15;births=[0]*16
    checkpoints={}
    for t in range((6**6-1)//5):
        slot=int(parent.integers(len(edges)))
        u,v=branch.random(2)
        old=edges[slot];child=old^masks[bisect_right(q,u),bisect_right(e,v)]
        subtract(old,active);add(child,active,1);add(child,active,2);add(child,births)
        edges[slot]=edges[-1];edges.pop();edges.extend([child]*6)
        M=len(edges)
        if M in (6**3,6**4,6**5,6**6):
            g={6**x:x for x in SIZES}[M]
            for c,pair in enumerate(PAIRS):
                checkpoints[pair,g]=(count(active,c),count(births,c))
    return checkpoints


def arrays(rows):
    index={(r["q"],r["epsilon"],r["history"],r["root"],r["kernel"],r["g"]):r for r in rows}
    assert len(index)==32000
    shape=(len(PAIRS),8,2,4,4)
    active=np.empty(shape);birth=np.empty(shape);f64=np.empty(shape);copy=np.full(shape,np.nan)
    verified_identity=0
    for hi,h in enumerate(HISTORIES):
        replay=identity_replay(h)
        for ci,(q,e) in enumerate(PAIRS):
            for gi,g in enumerate(SIZES):
                M=6**g;steps=(M-1)//5
                d,c=replay[(q,e),g]
                for r in (0,1):
                    for ki,k in enumerate(KERNELS):
                        row=index[q,e,h,r,k,g]
                        active[ci,hi,r,ki,gi]=row["active_D_share"]
                        birth[ci,hi,r,ki,gi]=row["cumulative_D_share"]
                        f64[ci,hi,r,ki,gi]=row["F64_10"]
                        if row["copy"] is not None:copy[ci,hi,r,ki,gi]=row["copy"]
                        if k=="identity":
                            assert row["active_D_count"]==(d if r else M-d)
                            assert row["cumulative_D_count"]==(c if r else steps-c)
                            verified_identity+=1
                    assert index[q,e,h,r,"candidate",g]["cumulative_D_count"]==index[q,e,h,r,"shuffle",g]["cumulative_D_count"]
    assert verified_identity==8000
    return active,birth,f64,copy


def null_models():
    m=np.empty((len(PAIRS),4,8))
    by={(int(r["q"]),int(r["epsilon"]),int(r["g"])):r for r in csv.DictReader((HERE/"moments.csv").open())}
    for ci,(q,e) in enumerate(PAIRS):
        for gi,g in enumerate(SIZES):
            m[ci,gi]=[float(by[q,e,g][f"m{k}"]) for k in range(1,9)]
    f=np.array([(1-q/100)*(e/100) for q,e in PAIRS])
    factors=np.minimum(1,ALPHAS[:,None]*f[None,:])
    gap=np.ones_like(factors);cumulative=np.zeros(len(f))
    predictions=np.empty((len(ALPHAS),len(f),4));cum=np.empty((len(f),4))
    gi=0
    for t in range((6**6-1)//5):
        cumulative+=(1-2*f)*gap[10]
        gap*=1-12*factors/(6+5*t)
        if 1+5*(t+1)==6**SIZES[gi]:
            predictions[:,:,gi]=gap
            cum[:,gi]=cumulative/(t+1)
            gi+=1
    assert np.allclose(predictions[10],m[:,:,0],rtol=1e-11,atol=1e-13)
    return m,predictions,cum


def binder(x):
    second=float(np.mean(x*x))
    return None if second==0 else float(1-np.mean(x**4)/(3*second**2))


def moment_table(active,birth,f64,copy,m,cum):
    out=[]
    for ci,(q,e) in enumerate(PAIRS):
        for ki,k in enumerate(KERNELS):
            for gi,g in enumerate(SIZES):
                x=active[ci,:,:,ki,gi];mobs=2*x-1
                gap=x[:,1]-x[:,0]
                b=birth[ci,:,:,ki,gi]
                cg=b[:,1]-b[:,0]
                z=copy[ci,:,:,ki,gi]
                out.append(dict(q=q,epsilon=e,kernel=k,g=g,
                                mean_root_T=float(mobs[:,0].mean()),mean_root_D=float(mobs[:,1].mean()),
                                variance_root_T=float(mobs[:,0].var(ddof=1)),variance_root_D=float(mobs[:,1].var(ddof=1)),
                                mean_fixed_root_variance=float(mobs.var(axis=0,ddof=1).mean()),
                                pooled_raw_second=float(np.mean(mobs*mobs)),paired_average_variance=float(mobs.mean(axis=1).var(ddof=1)),
                                binder_T=binder(mobs[:,0]),binder_D=binder(mobs[:,1]),
                                root_gap=float(gap.mean()),null_root_gap=float(m[ci,gi,0]),
                                root_gap_residual=float(gap.mean()-m[ci,gi,0]),
                                cumulative_gap=float(cg.mean()),null_cumulative_gap=float(cum[ci,gi]),
                                null_fixed_variance=float(m[ci,gi,1]-m[ci,gi,0]**2),
                                null_binder=float(1-m[ci,gi,3]/(3*m[ci,gi,1]**2)),
                                mean_F64_10=float(f64[ci,:,:,ki,gi].mean()),
                                cumulative_copy_root_difference=float(np.mean(z[:,1]-z[:,0])) if np.isfinite(z).all() else None))
    return out


def identity_global(active,m):
    ref=np.array([float(r["statistic"]) for r in csv.DictReader((HERE/"groups.csv").open()) if r["role"]=="reference"])
    scores=[];global_max=-1
    for ci,(q,e) in enumerate(PAIRS):
        x=2*active[ci,:,1,KERNELS.index("identity"),:]-1
        if q==100 or e==0:
            assert np.all(x==1)
            scores.append(dict(q=q,epsilon=e,statistic=0.,max_adjusted_p=1.,status="EXACT_DETERMINISTIC"))
            continue
        maximum=(-1,None,None)
        for gi,g in enumerate(SIZES):
            for k in (1,2,4):
                mean=m[ci,gi,k-1];var=m[ci,gi,2*k-1]-mean**2
                assert var>0
                score=abs(np.mean(x[:,gi]**k)-mean)/np.sqrt(var/8)
                if score>maximum[0]:maximum=score,g,k
        global_max=max(global_max,maximum[0])
        scores.append(dict(q=q,epsilon=e,statistic=float(maximum[0]),g=maximum[1],power=maximum[2],
                           max_adjusted_p=float(rank_p(ref,[maximum[0]])[0]),status="COMPUTED"))
    return dict(observed_statistic=float(global_max),global_rank_p=float(rank_p(ref,[global_max])[0]),cells=scores)


def intervals(active,birth,f64,m,cum):
    gap=active[:,:,1,:,:]-active[:,:,0,:,:]
    cumulative=birth[:,:,1,:,:]-birth[:,:,0,:,:]
    matrices=[];labels=[]
    for ci,(q,e) in enumerate(PAIRS):
        for gi,g in enumerate(SIZES):
            for ki,k in enumerate(KERNELS):
                for metric,v in (("gap_minus_null",gap[ci,:,ki,gi]-m[ci,gi,0]),
                                 ("cumulative_minus_null",cumulative[ci,:,ki,gi]-cum[ci,gi])):
                    labels.append((q,e,g,k,metric));matrices.append(v)
                if k!="identity":
                    labels.append((q,e,g,k,"gap_minus_identity"))
                    matrices.append(gap[ci,:,ki,gi]-gap[ci,:,KERNELS.index("identity"),gi])
            labels.append((q,e,g,"candidate","F64_shuffle_minus_candidate"))
            matrices.append((f64[ci,:,:,3,gi]-f64[ci,:,:,0,gi]).mean(axis=1))
    X=np.stack(matrices,axis=1)
    rng=np.random.default_rng(20261222)
    draws=rng.integers(8,size=(10000,8))
    weights=np.array([np.bincount(r,minlength=8) for r in draws])/8
    mean=X.mean(axis=0)
    se=np.empty(X.shape[1]);lo=np.empty_like(se);hi=np.empty_like(se)
    max_stat=np.zeros(len(weights))
    for start in range(0,X.shape[1],256):
        sl=slice(start,start+256)
        boot=weights@X[:,sl]
        se[sl]=boot.std(axis=0,ddof=1)
        lo[sl],hi[sl]=np.quantile(boot,[.025,.975],axis=0)
        max_stat=np.maximum(max_stat,np.max(abs(boot-mean[sl])/np.where(se[sl]>1e-14,se[sl],np.inf),axis=1))
    crit=float(np.quantile(max_stat,.95,method="higher"))
    return [dict(q=q,epsilon=e,g=g,kernel=k,metric=metric,estimate=float(mean[i]),point_low=float(lo[i]),point_high=float(hi[i]),
                 max_low=float(mean[i]-crit*se[i]),max_high=float(mean[i]+crit*se[i]),simultaneous_critical=crit)
            for i,(q,e,g,k,metric) in enumerate(labels)]


def prediction_models(active,predictions):
    gaps=active[:,:,1,:,:]-active[:,:,0,:,:]
    rng=np.random.default_rng(20261223)
    weights=np.array([np.bincount(r,minlength=8) for r in rng.integers(8,size=(10000,8))])/8
    result={}
    train=predictions[:,:,:3].reshape(len(ALPHAS),-1)
    pred_train_sq=np.mean(train*train,axis=1)
    for ki,k in enumerate(KERNELS):
        observed=gaps[:,:,ki,:].transpose(1,0,2)
        mean=observed.mean(axis=0)
        choice=int(np.argmin(np.mean((predictions[:,:,:3]-mean[None,:,:3])**2,axis=(1,2))))
        def losses(y,p): return float(np.mean((y-p)**2))
        score=dict(alpha=float(ALPHAS[choice]),exact_null_rmse=np.sqrt(losses(mean[:,3],predictions[10,:,3])),
                   fitted_alpha_rmse=np.sqrt(losses(mean[:,3],predictions[choice,:,3])),
                   carry_g5_rmse=np.sqrt(losses(mean[:,3],mean[:,2])))
        bmean=(weights@observed.reshape(8,-1)).reshape(-1,len(PAIRS),4)
        btrain=bmean[:,:,:3].reshape(len(weights),-1)
        options=np.argmin(pred_train_sq[None,:]-2*(btrain@train.T)/train.shape[1],axis=1)
        targets=bmean[:,:,3]
        null_loss=np.mean((targets-predictions[10,:,3])**2,axis=1)
        fit_loss=np.mean((targets-predictions[options,:,3])**2,axis=1)
        carry_loss=np.mean((targets-bmean[:,:,2])**2,axis=1)
        score.update(alpha_frequencies=np.bincount(options,minlength=len(ALPHAS)).tolist(),
                     fit_minus_null_mse_ci95=np.quantile(fit_loss-null_loss,[.025,.975]).tolist(),
                     carry_minus_null_mse_ci95=np.quantile(carry_loss-null_loss,[.025,.975]).tolist())
        result[k]=score
    return result


def write_csv(path,rows):
    with path.open("w") as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        writer.writeheader();writer.writerows(rows)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--root",type=Path,required=True)
    parser.add_argument("--receipt",type=Path,required=True)
    parser.add_argument("--receipt-sha",required=True)
    parser.add_argument("--archive-commit",required=True)
    parser.add_argument("--out",type=Path,required=True)
    args=parser.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    assert not (args.out/"rows.csv").exists()
    release,receipt=receipt_gate(args.root,args.receipt,args.receipt_sha)
    data=load(args.root,release,ledger(args.root,release))
    active,birth,f64,copy=arrays(data)
    m,pred,cum=null_models()
    ranked=[]
    for r in data:
        if r["g"]==6 and r["q"]%10==0 and r["epsilon"]%10==0:
            ranked.append(dict(condition=dict(q=r["q"],epsilon=r["epsilon"],a=r["epsilon"],b=r["epsilon"],
                  kernel=r["kernel"],grammar="A",schedule="uniform_edge",initial_graph="single_edge"),
                  history=r["history"],root=r["root"],generation=6,experiment="E4",status="COMPUTED",
                  f64_status="COMPUTED_RAW_BASE_AND_10",active_D_share=r["active_D_share"],f64_10=r["F64_10"]))
    refinement=design(ranked)
    write_csv(args.out/"rows.csv",data)
    write_csv(args.out/"moments-readout.csv",moment_table(active,birth,f64,copy,m,cum))
    write_csv(args.out/"intervals.csv",intervals(active,birth,f64,m,cum))
    results=dict(archive_commit=args.archive_commit,receipt=args.receipt.name,receipt_sha256=args.receipt_sha,
                 tasks=8000,level_rows=len(data),identity_trajectory_rows=8000,
                 identity=identity_global(active,m),heldout_g6=prediction_models(active,pred),refinement=refinement)
    (args.out/"readout.json").write_text(json.dumps(results,indent=2,sort_keys=True,allow_nan=False)+"\n")
    print("verified",len(data),"rows; identity global p",results["identity"]["global_rank_p"],flush=True)


if __name__=="__main__":
    main()
