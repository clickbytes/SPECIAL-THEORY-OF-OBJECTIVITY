"""Static and quadratic two-terminal spectral reduction under passive replay."""
import csv
import json
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import eigh, solve
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import splu

HERE=Path(__file__).resolve().parent
LAB=HERE.parents[1]
sys.path.insert(0,str(HERE.parent/"next-decision-G"))
from replay import cases, digest, switched, Growth, Draws, ARCHIVE
sys.path.insert(0,str(ARCHIVE.parent/"Q/ancestral-transport"))
from reduce import terminal_weights

MOTIFS=(
    ((0,2),(2,1),(2,3),(3,4),(4,5),(5,3)),
    ((0,2),(2,3),(3,5),(2,4),(4,5),(5,1)),
)
UNIT=np.stack([np.array([[1.,-1.],[-1.,1.]]),np.eye(2),np.zeros((2,2))])
INDEPENDENT={"A4r2":{1,64,128},"cut8pilot":{1,8,16}}


def assemble(edges, matrices, n):
    blocks=np.zeros((3,n,n))
    for i in range(2):
        for j in range(2):
            for m in range(3):
                np.add.at(blocks[m],(edges[:,i],edges[:,j]),matrices[:,m,i,j])
    return blocks


def reduce_patch(children,kind):
    local=assemble(np.asarray(MOTIFS[kind]),children,6)
    K,H,J=local
    P=np.vstack((np.eye(2),-solve(K[2:,2:],K[2:,:2],assume_a="pos")))
    W=(H@P)[2:]
    R=np.stack((P.T@K@P,P.T@H@P,P.T@J@P+W.T@solve(K[2:,2:],W,assume_a="pos")))
    return (R+R.transpose(0,2,1))/2


def reduce_modules(slots,births,cutoff=43):
    count=len(slots)
    assert count==len(births)
    matrices=np.tile(UNIT,(1+5*count,1,1,1))
    for t in range(count-1,cutoff-1,-1):
        parent=int(slots[t])
        tail=5*t
        assert parent<=tail
        result=reduce_patch(matrices[tail:tail+6],births[t])
        matrices[tail]=matrices[parent]
        matrices[parent]=result
    keep=matrices[:1+5*cutoff].copy()
    # Independent series/parallel recurrence from the original resistance study.
    reference,_=terminal_weights(slots,births,cutoff)
    np.testing.assert_allclose(keep[:,0,0,0],1/reference,rtol=1e-10,atol=1e-12)
    np.testing.assert_allclose(keep[:,0,0,:].sum(axis=1),0,atol=1e-10)
    np.testing.assert_allclose(keep[:,0,1,:].sum(axis=1),0,atol=1e-10)
    assert abs(keep[:,1].sum()-2*(1+5*count))<1e-7
    return keep


def local_virtual(control):
    tags=np.asarray(control.tags)
    probabilities=[]
    for i,(u,v) in enumerate(control.edges):
        neighbors=sorted((control.incident[u]|control.incident[v])-{i})
        p=float(tags[neighbors].mean()) if neighbors else float(tags[i])
        probabilities.append(.5*tags[i]+.125*(1-tags[i])+.375*p)
    probability=np.asarray(probabilities)
    modules=np.stack([reduce_patch(np.tile(UNIT,(6,1,1,1)),kind) for kind in (0,1)])
    def mixture(p):
        return (1-p[:,None,None,None])*modules[0]+p[:,None,None,None]*modules[1]
    return {"virtual_local":mixture(probability),
            "virtual_uniform":mixture(np.full(len(tags),.5)),
            "virtual_swapped":mixture(1-probability)}


def gap(K,H):
    vals,vecs=eigh(K,H,subset_by_index=[0,2])
    assert abs(vals[0])<1e-10 and vals[1]>1e-12
    v=vecs[:,1]
    residual=np.linalg.norm(K@v-vals[1]*(H@v))
    assert residual<1e-8*max(np.linalg.norm(K@v),1e-10)+1e-12
    assert abs(v@H@v-1)<1e-8
    return float(vals[1]),v,float(vals[2]/vals[1]-1)


def quadratic_gap(K,H,J,upper):
    lo,hi=0.,upper*(1+1e-8)
    def second(x):
        return float(eigh(K-x*H-x*x*J,eigvals_only=True,subset_by_index=[1,1])[0])
    assert second(lo)>0 and second(hi)<1e-10
    for _ in range(29):
        mid=(lo+hi)/2
        if second(mid)>0:
            lo=mid
        else:
            hi=mid
    value=(lo+hi)/2
    assert 0<value<=upper*(1+1e-8)
    return value


def old_mode(edges):
    K,H,_=assemble(edges,np.tile(UNIT,(len(edges),1,1,1)),int(edges.max())+1)
    vals,vec=eigh(K,H,subset_by_index=[0,8])
    assert vals[1]>0 and vals[8]>vals[1]*(1+1e-8)
    cluster=vec[:,1:][:,vals[1:]-vals[1]<=1e-8*vals[1]]
    return K,H,cluster


def overlap(v,H0,cluster):
    d=np.diag(H0)
    v=v-(d@v)/d.sum()
    norm=np.sqrt(v@H0@v)
    if norm<1e-12:
        return None
    projection=(cluster.T@H0@v)/norm
    return float(np.sum(projection**2))


def block_scores(edges,modules,K0,H0,cluster,g,full=True):
    K,H,J=assemble(edges,modules,len(K0))
    assert np.max(abs(K.sum(axis=1)))<1e-9
    assert abs(H.sum()-2*6**g)<1e-7
    # Positive H is checked by the generalized eigensolver.
    assert eigh(J,eigvals_only=True,subset_by_index=[0,0])[0]>=-1e-9*max(1,np.linalg.norm(J))
    lam,v,sep=gap(K,H)
    values={"harmonic":lam,"overlap":overlap(v,H0,cluster),"separation":sep}
    if full:
        values["quadratic"]=quadratic_gap(K,H,J,lam)
    if g==5:
        values["stiffness"]=gap(K,H0*6**(g-3))[0]
        values["lumped"]=gap(K,np.diag(H.sum(axis=1)))[0]
        values["mass_only"]=gap(K0*float(modules[:,0,0,0].mean()),H)[0]
    return values,(K,H,J,v)


def draws_for(ns,h):
    rng=[np.random.default_rng([ns,h,s]) for s in range(4)]
    size=(6**5-1)//5
    return Draws(np.array([rng[0].integers(1+5*i) for i in range(size)]),
                 *(s.random(size) for s in rng[1:]))


def sparse_forms(edges,nold,terminal):
    """Independent grounded interior solve and test harmonic and quadratic forms."""
    n=int(edges.max())+1
    u,v=edges.T
    adjacency=coo_matrix((np.ones(2*len(edges)),(np.r_[u,v],np.r_[v,u])),shape=(n,n)).tocsc()
    d=np.bincount(edges.ravel()).astype(float)
    L=diags(d,format="csc")-adjacency
    Lu=L[nold:,nold:].tocsc()
    solver=splu(Lu)
    interior=solver.solve(-(L[nold:,:nold]@terminal))
    f=np.r_[terminal,interior]
    rhs=d[nold:]*interior
    return np.array([np.sum((f[u]-f[v])**2),np.dot(d,f*f),rhs@solver.solve(rhs)])


def independent_check(net,draws,control,edges,modules,forms,index,root,arm):
    net.edges=[tuple(e) for e in edges.tolist()]
    net.reindex(len(net.incident))
    net.grow(draws,5,control.births)
    raw=np.asarray(net.edges,dtype="<i4")
    assert digest(raw.tobytes())==index[root,5,arm]["edges_sha256"]
    K,H,J,mode=forms
    errors=[]
    for vector in (np.sin(np.arange(len(K))+.1),(-1.)**np.arange(len(K)),mode):
        target=np.array([vector@B@vector for B in (K,H,J)])
        observed=sparse_forms(raw,len(K),vector)
        np.testing.assert_allclose(target,observed,rtol=1e-8,atol=1e-10)
        errors.append(float(np.max(abs(target-observed)/np.maximum(abs(observed),1e-10))))
    return max(errors)


def small_controls():
    matrices=np.tile(UNIT,(6,1,1,1))
    for kind,conductance in ((0,.5),(1,1/3)):
        K,H,J=reduce_patch(matrices,kind)
        assert abs(K[0,0]-conductance)<1e-12
        assert abs(H.sum()-12)<1e-12
        raw=np.array(MOTIFS[kind])
        for vector in (np.array([.3,-1.2]),np.array([1.,1.])):
            expected=np.array([vector@B@vector for B in (K,H,J)])
            np.testing.assert_allclose(expected,sparse_forms(raw,2,vector),atol=1e-12)
        # Compare actual finite-lambda Schur remainder at progressively smaller lambda.
        base=assemble(raw,matrices,6)
        k,h,j=base
        errors=[]
        for lam in (.01,.005,.0025):
            dynamic=k-lam*h
            schur=dynamic[:2,:2]-dynamic[:2,2:]@solve(dynamic[2:,2:],dynamic[2:,:2])
            errors.append(np.linalg.norm(schur-(K-lam*H-lam*lam*J)))
        assert errors[0]/errors[1]>7 and errors[1]/errors[2]>7
    return True


def run_cases():
    small_controls()
    arms_out=[]
    for cohort,h,root,ns,edits,index,_ in cases():
        draws=draws_for(ns,h)
        control=Growth(root)
        control.grow(draws,3)
        initial=np.asarray(control.edges,dtype="<i4")
        assert digest(initial.tobytes())==index[root,3,"control"]["edges_sha256"]
        virtual=local_virtual(control)
        arms={name:switched(initial,edit) for name,edit in edits.items()}
        old={}
        pre={}
        for arm,raw in arms.items():
            assert digest(raw.tobytes())==index[root,3,arm]["edges_sha256"]
            K0,H0,cluster=old_mode(raw)
            old[arm]=(K0,H0,cluster)
            row={name:gap(*assemble(raw,modules,len(K0))[:2])[0] for name,modules in virtual.items()}
            row["gap3_check"]=gap(K0,H0)[0]
            assert abs(row["gap3_check"]/index[root,3,arm]["gap"]-1)<1e-7
            pre[arm]=row
        for g in (4,5):
            control.grow(draws,g)
            modules=reduce_modules(draws.slots[:len(control.births)],control.births)
            for arm,raw in arms.items():
                values,forms=block_scores(raw,modules,*old[arm],g)
                pre[arm].update({f"{name}{g}":value for name,value in values.items()})
                if g==5 and h in INDEPENDENT[cohort]:
                    net=Growth(root)
                    net.grow(draws,3)
                    pre[arm]["independent_error"]=independent_check(net,draws,control,raw,modules,forms,index,root,arm)
        control_raw=np.asarray(control.edges,dtype="<i4")
        assert digest(control_raw.tobytes())==index[root,5,"control"]["edges_sha256"]
        for arm,row in pre.items():
            # Archived outcomes are attached only after all predictors have been computed.
            row.update(cohort=cohort,history=h,root=root,arm=arm,
                       gap3=index[root,3,arm]["gap"],gap5=index[root,5,arm]["gap"],gap6=index[root,6,arm]["gap"])
            assert row["harmonic5"]/row["gap5"]>=1-1e-7
            arms_out.append(row)
    assert len(arms_out)==832
    return arms_out


def analyze(arms):
    old_rows={}
    with (HERE.parent/"next-decision-G-prefix/forecasts.csv").open() as f:
        for r in csv.DictReader(f):
            old_rows[r["cohort"],int(r["history"]),int(r["root"]),r["contrast"]]=r
    outputs={}
    predicted=("virtual_local","virtual_uniform","virtual_swapped","harmonic4","quadratic4",
               "harmonic5","quadratic5","stiffness5","lumped5","mass_only5","gap3","gap5")
    for cohort,comparisons in (("A4r2",(("middle","short"),("far","middle"),("far","short"))),
                               ("cut8pilot",(("high","low"),))):
        index={(r["history"],r["root"],r["arm"]):r for r in arms if r["cohort"]==cohort}
        n=len(set(h for h,r,k in index))
        for high,low in comparisons:
            contrast=high+"/"+low
            keys=["target",*predicted,"multiple3","multiple5","ritz"]
            if cohort=="A4r2":
                keys.append("distance")
            records=[]
            for h in range(1,n+1):
                for root in (0,1):
                    a,b=index[h,root,high],index[h,root,low]
                    row=[float(np.log(a["gap6"]/b["gap6"]))]
                    row.extend(float(np.log(a[k]/b[k])) for k in predicted)
                    prior=old_rows[cohort,h,root,contrast]
                    row.extend(float(prior[k]) for k in keys[1+len(predicted):])
                    records.append(row)
            data=np.array(records).reshape(n,2,len(keys))
            x=data.mean(axis=1)
            y=x[:,0]
            loss=(x[:,1:]-y[:,None])**2
            root_loss=(data[:,:,1:]-data[:,:,:1])**2
            resample=np.random.default_rng(20261220).integers(n,size=(20000,n))
            scores={}
            for j,k in enumerate(keys[1:]):
                negative=x[:,j+1]<-1e-12
                comparisons={}
                for b in ("gap3","gap5","multiple3","multiple5"):
                    delta=loss[:,j]-loss[:,keys.index(b)-1]
                    comparisons[b]=dict(delta_mse=float(delta.mean()),ci95=np.quantile(delta[resample].mean(axis=1),[.025,.975]).tolist())
                scores[k]=dict(rmse=float(np.sqrt(loss[:,j].mean())),
                               root_balanced_rmse=float(np.sqrt(root_loss[:,:,j].mean())),
                               detected=int(np.sum(negative&(y<-1e-12))),false_alarm=int(np.sum(negative&(y>=-1e-12))),
                               ties=int(np.sum(abs(x[:,j+1])<=1e-12)),deltas=comparisons)
            adverse=[dict(history=int(h+1),**dict(zip(keys,x[h].tolist()))) for h in np.flatnonzero(y<-1e-12)]
            outputs[cohort+" "+contrast]=dict(histories=n,negative=int(np.sum(y<-1e-12)),scores=scores,adverse=adverse)
    diagnostics={}
    for cohort in ("A4r2","cut8pilot"):
        sample=[r for r in arms if r["cohort"]==cohort]
        diagnostics[cohort]={}
        for name in ("harmonic5","quadratic5","stiffness5","lumped5","mass_only5"):
            relative=np.array([r[name]/r["gap5"]-1 for r in sample])
            diagnostics[cohort][name]=dict(min=float(relative.min()),median=float(np.median(relative)),max=float(relative.max()),
                                           rms=float(np.sqrt(np.mean(relative**2))),below=int(np.sum(relative<-1e-7)))
        values=np.array([r["overlap5"] for r in sample])
        diagnostics[cohort]["overlap5"]=dict(min=float(values.min()),median=float(np.median(values)),below_half=int(np.sum(values<.5)))
    independent=[r["independent_error"] for r in arms if "independent_error" in r]
    return dict(graph_rows=len(arms),independent_graph_checks=len(independent),max_independent_relative_error=max(independent),
                diagnostics=diagnostics,contrasts=outputs)


def main():
    rows=run_cases()
    fields=sorted({key for row in rows for key in row})
    with (HERE/"arms.csv").open("w") as f:
        writer=csv.DictWriter(f,fieldnames=fields,lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    (HERE/"summary.json").write_text(json.dumps(analyze(rows),indent=2,sort_keys=True,allow_nan=False)+"\n")


if __name__=="__main__":
    main()
