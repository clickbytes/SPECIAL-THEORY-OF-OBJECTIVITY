"""Fresh paired source transfer; per-history atomic records."""
import argparse
import copy
import hashlib
import json
from pathlib import Path
import sys
import traceback
from unittest.mock import patch
import numpy as np
from scipy.stats import beta,t

HERE=Path(__file__).resolve().parent
PILOT=HERE.parent/'next-decision-M-active-pilot'
sys.path.insert(0,str(PILOT))
import experiment as base
KERNELS=('candidate','balanced')
START=0x4d334151
GROWTH=0x4d334152
ANALYSIS=0x4d334153
N=96
MARGINS=np.array([0.00011582821179128326,0.222569850037739])

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write(path,obj):
    tmp=path.with_suffix('.tmp')
    tmp.write_text(json.dumps(obj,separators=(',',':'),allow_nan=False)+'\n')
    tmp.replace(path)

def draws(h,end):
    n=(end-1)//5
    g=base.rng(GROWTH,h,0)
    d=base.rec.Draws(np.array([g.integers(1+5*i) for i in range(n)],dtype='<i4'),
                     *(base.rng(GROWTH,h,k).random(n) for k in (1,2,3)))
    return d,base.rng(GROWTH,h,4).random(n)

def normalize(bz,m):
    b,z=np.asarray(bz)
    return np.array([b/m,(z-(2*m+1)*b)/(2*m*m)])

def integrate(raw,initial,kernel):
    count=len(raw)
    size=216+5*np.arange(count,dtype=np.longdouble)
    delta=raw[:,1,:2]-raw[:,0,:2]
    composition=24*delta[:,0]/(32*size)
    direct=(delta[:,1]-12*delta[:,0])/(32*size) if kernel=='candidate' else np.zeros(count)
    p=np.asarray(initial,dtype=np.longdouble)
    sources=np.zeros((2,2),dtype=np.longdouble)
    for i,m in enumerate(size):
        mult=np.array([1+1/m,1+11/m],dtype=np.longdouble)
        coeff=np.array([1,16*m+32],dtype=np.longdouble)
        p*=mult
        sources=sources*mult+np.array([composition[i],direct[i]])[:,None]*coeff
    weights=np.column_stack([1+1/size,1+11/size])
    tails=np.ones_like(weights)
    tails[:-1]=np.cumprod(weights[:0:-1],axis=0)[::-1]
    direct_sum=np.stack([np.sum(tails*np.column_stack([np.ones(count),16*size+32])*v[:,None],axis=0) for v in (composition,direct)])
    np.testing.assert_allclose(sources,direct_sum,rtol=3e-13,atol=1e-8)
    np.testing.assert_allclose(p,initial*np.prod(weights,axis=0),rtol=3e-13,atol=1e-8)
    M=int(size[-1]+5)
    return {k:np.asarray(normalize(v,M),dtype=float).tolist() for k,v in
            [('passive',p),('composition',sources[0]),('direct',sources[1]),('source',sources.sum(axis=0)),('forced',p+sources.sum(axis=0))]}

def run_pair(graphs,kernel,d,a,end,audit):
    tracks=[base.Tracker(graphs[k]) for k in ('local','far')]
    initial=tracks[1].metric()-tracks[0].metric()
    inmetrics=[tr.metric().tolist() for tr in tracks]
    results={}
    telemetry=np.empty(((end-216)//5,2,3),dtype=np.int32)
    incremental=np.zeros(2)
    native=[copy.deepcopy(graphs[k]) for k in ('local','far')] if audit and kernel=='candidate' else None
    for j in range(len(telemetry)):
        m=216+5*j
        audit_step=audit and m<1296
        if audit_step:
            for tr in tracks:
                tr.verify(True)
            old=tracks[1].metric()-tracks[0].metric()
        for arm,tr in enumerate(tracks):
            telemetry[j,arm,:2]=tr.count,tr.neighbor
            telemetry[j,arm,2]=tr.advance(kernel,d,a)
            if audit_step and native is not None:
                native[arm].step(d)
                assert native[arm].edges==tr.graph.edges and native[arm].tags==tr.graph.tags
        if audit_step:
            new=tracks[1].metric()-tracks[0].metric()
            mult=np.array([1+1/m,1+11/m])
            expected=old*mult+base.probability(telemetry[j],m,kernel)*np.array([1,16*m+32])
            incremental=mult*incremental+(new-expected)
        if m+5 in (1296,7776,46656):
            for tr in tracks:
                tr.verify(audit)
            metrics=[tr.metric().tolist() for tr in tracks]
            actual=np.array(metrics[1])-np.array(metrics[0])
            stat=integrate(telemetry[:j+1],initial,kernel)
            stat['observed']=normalize(actual,m+5).tolist()
            stat['endpoints']=metrics
            if audit and m+5==1296:
                np.testing.assert_allclose(np.array(stat['observed'])-stat['forced'],normalize(incremental,m+5),rtol=3e-12,atol=1e-10)
            results[str(m+5)]=stat
    return telemetry,dict(initial=inmetrics,results=results)

def history(h,folder):
    path=folder/f'h{h:03d}.json'
    datafile=folder/f'h{h:03d}.npz'
    stamp=digest(HERE/'FREEZE.sha256')
    if path.exists():
        r=json.loads(path.read_text())
        assert r['history']==h and r['freeze']==stamp and r['data_sha256']==digest(datafile)
        return r
    rows=[]
    arrays={}
    end=46656 if h<=16 else 7776
    d,a=draws(h,end)
    for r in (0,1):
        try:
            with patch.object(base,'START',START):
                graphs,info=base.start(h,r)
        except RuntimeError as err:
            rows.append(dict(root=r,error=str(err),stage='selection'))
            continue
        except Exception:
            rows.append(dict(root=r,error=traceback.format_exc(),stage='selection'))
            continue
        record=dict(root=r,starts={k:dict(edges=graphs[k].edges,tags=graphs[k].tags) for k in ('local','far')},switches=info,kernels={})
        for kernel in KERNELS:
            try:
                raw,result=run_pair(graphs,kernel,d,a,end,h==1)
                arrays[f'r{r}_{kernel}']=raw
                record['kernels'][kernel]=result
            except Exception:
                record.setdefault('errors',{})[kernel]=traceback.format_exc()
        rows.append(record)
    tmp=datafile.with_suffix('.tmp.npz')
    np.savez_compressed(tmp,**arrays)
    tmp.replace(datafile)
    record=dict(history=h,freeze=stamp,data_sha256=digest(datafile),rows=rows)
    write(path,record)
    print('history',h,'complete',sum(len(r.get('kernels',{}))==2 for r in rows),flush=True)
    return record

def primary(rows,folder):
    complete=[r for r in rows if len(r['rows'])==2 and all(len(x.get('kernels',{}))==2 for x in r['rows'])]
    n=len(complete)
    attempts=len(rows)
    feasible=sum(len(r['rows'])==2 and all('starts' in x for x in r['rows']) for r in rows)
    out=dict(attempted=attempts,selection_feasible=feasible,complete=n,underpowered=n<80,
             feasibility_interval95=[float(beta.ppf(.025,feasible,attempts-feasible+1)) if feasible else 0,
                                    float(beta.ppf(.975,feasible+1,attempts-feasible)) if feasible<attempts else 1])
    if n<2:
        return out
    rng=np.random.default_rng([ANALYSIS,0])
    idx=rng.integers(n,size=(20000,n))
    diffs=[]
    for r in complete:
        diffs.append(np.mean([np.array(x['kernels']['candidate']['results']['7776']['source'])-np.array(x['kernels']['balanced']['results']['7776']['source']) for x in r['rows']],axis=0))
    diffs=np.array(diffs)
    mu=diffs.mean(axis=0)
    sd=diffs.std(axis=0,ddof=1)
    width=t.isf(.025/2,n-1)*sd/np.sqrt(n)
    out['cells']={}
    for j,k in enumerate(('B_over_M','U')):
        dec='inside' if abs(mu[j])+width[j]<=MARGINS[j] else 'outside' if abs(mu[j])-width[j]>MARGINS[j] else 'unresolved'
        out['cells'][k]=dict(mean=float(mu[j]),sd=float(sd[j]),margin=float(MARGINS[j]),ci=[float(mu[j]-width[j]),float(mu[j]+width[j])],decision=dec,
                             bootstrap_pointwise=np.quantile(diffs[idx,j].mean(axis=1),[.025,.975]).tolist())
    out['equivalence']='SUPPORTED_AT_G5' if n>=80 and all(x['decision']=='inside' for x in out['cells'].values()) else 'CONTRADICTED_AT_G5' if any(x['decision']=='outside' for x in out['cells'].values()) else 'INCONCLUSIVE'
    secondary={}
    for size in ('1296','7776','46656'):
        cohort=[r for r in complete if all(size in x['kernels']['candidate']['results'] and size in x['kernels']['balanced']['results'] for x in r['rows'])]
        if not cohort:
            continue
        n0=len(cohort)
        idx0=rng.integers(n0,size=(20000,n0))
        data={}
        for kernel in KERNELS:
            fields=('passive','composition','direct','source','forced','observed')
            vals=np.array([[[x['kernels'][kernel]['results'][size][k] for k in fields] for x in r['rows']] for r in cohort]).mean(axis=1)
            data[kernel]={k:dict(mean=vals[:,j].mean(axis=0).tolist(),sd=vals[:,j].std(axis=0,ddof=1).tolist(),
                                ci=np.quantile(vals[idx0,j].mean(axis=1),[.025,.975],axis=0).T.tolist())
                          for j,k in enumerate(fields)}
        d=np.array([np.mean([np.array(x['kernels']['candidate']['results'][size]['source'])-np.array(x['kernels']['balanced']['results'][size]['source']) for x in r['rows']],axis=0) for r in cohort])
        data['paired_source_difference']=dict(mean=d.mean(axis=0).tolist(),sd=d.std(axis=0,ddof=1).tolist(),pointwise_ci=np.quantile(d[idx0].mean(axis=1),[.025,.975],axis=0).T.tolist())
        strata={}
        for label in ('high','low'):
            selected=[]
            for record in cohort:
                with np.load(folder/f"h{record['history']:03d}.npz",allow_pickle=False) as archive:
                    row=[]
                    for x in record['rows']:
                        r=x['root']
                        raw=archive[f'r{r}_candidate']
                        d0=int(raw[0,1,1])-int(raw[0,0,1])
                        if (abs(d0)>=4)!=(label=='high'):
                            continue
                        x0=np.asarray(x['kernels']['candidate']['results'][size]['direct'])
                        row.append((np.sign(d0)*x0,np.abs(x0),d0))
                    selected.append(row)
            numer=np.array([sum((x[0] for x in r),np.zeros(2)) for r in selected])
            magnitude=np.array([sum((x[1] for x in r),np.zeros(2)) for r in selected])
            count=np.array([len(r) for r in selected])
            boot_count=count[idx0].sum(axis=1)
            ok=boot_count>0
            strata[label]=dict(roots=int(count.sum()),histories=int(np.sum(count>0)),zeros=sum(x[2]==0 for r in selected for x in r),
                              signed_mean=(numer.sum(axis=0)/count.sum()).tolist(),magnitude_mean=(magnitude.sum(axis=0)/count.sum()).tolist(),
                              signed_pointwise_ci=np.quantile(numer[idx0].sum(axis=1)[ok]/boot_count[ok,None],[.025,.975],axis=0).T.tolist())
        data['strata']=strata
        secondary[size]=dict(histories=n0,**data)
    out['secondary']=secondary
    return out

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=HERE)
    args=parser.parse_args()
    folder=args.output/'history'
    folder.mkdir(parents=True,exist_ok=True)
    records=[history(h,folder) for h in range(1,N+1)]
    out=primary(records,folder)
    write(args.output/'summary.json',out)
    print('Completed',out['complete'],'histories',out.get('equivalence'),flush=True)

if __name__=='__main__':
    main()
