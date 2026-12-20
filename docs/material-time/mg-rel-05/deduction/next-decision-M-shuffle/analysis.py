"""Frozen whole-history mechanistic inference and variance-only sizing."""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.stats import t,beta
from experiment import KERNELS,SHUFFLES,PILOT,VALIDATION,digest,write,HERE
PAIRS=(('candidate','identity'),('balanced','identity'),('candidate','balanced'))
DIFF_LABELS=tuple(f'{a}-{b}/{sh}/r{r}' for a,b in PAIRS for sh in SHUFFLES for r in (0,1))
IDENTITY_LABELS=tuple(f'identity/{sh}/r{r}' for sh in SHUFFLES for r in (0,1))
LABELS=DIFF_LABELS+IDENTITY_LABELS
MARGIN=.02

def records(folder,family):
    histories=[]
    for path in sorted(folder.glob('h*.json')):
        record=json.loads(path.read_text())
        assert record['family']==family and record['data_sha256']==digest(path.with_suffix('.npz').read_bytes())
        histories.append(record)
    assert [r['history'] for r in histories]==list(range(1,len(histories)+1))
    return histories

def index(record,g,tag,field):
    result={}
    for row in record['rows']:
        if 'error' in row:
            continue
        key=(row['root'],row['rule'],row['arm'])
        assert key not in result
        data=row['levels'].get(str(g),{}).get('diagnostics',{}).get(tag,{})
        if data.get('status')!='COMPUTED':
            continue
        if field=='F64':
            result[key]=data[field]
        elif data.get('rank16',{}).get('status')=='COMPUTED':
            result[key]=data['rank16']['trap_share']['64'] if field=='trap' else data['rank16']['PR']
    return result

def benefits(record,g,tag='10',field='F64'):
    found=index(record,g,tag,field)
    values={}
    for r in (0,1):
        for rule in KERNELS:
            for sh in SHUFFLES:
                if (r,rule,rule) in found and (r,rule,sh) in found:
                    values[r,rule,sh]=found[r,rule,sh]-found[r,rule,rule]
    return values

def vectors(histories,g=6,tag='10',field='F64'):
    ids=[]
    values=[]
    needed={(r,k,sh) for r in (0,1) for k in KERNELS for sh in SHUFFLES}
    for record in histories:
        b=benefits(record,g,tag,field)
        if set(b)!=needed:
            continue
        ids.append(record['history'])
        values.append([b[r,a,sh]-b[r,c,sh] for a,c in PAIRS for sh in SHUFFLES for r in (0,1)]
                      +[b[r,'identity',sh] for sh in SHUFFLES for r in (0,1)])
    return ids,np.asarray(values,dtype=float).reshape(-1,len(LABELS))

def primary(x,family,interpret=True):
    n=len(x)
    rng=np.random.default_rng([20261222,family,900])
    boot=x[rng.integers(n,size=(20000,n))].mean(axis=1)
    mean=x.mean(axis=0)
    width=t.ppf(1-.025/len(LABELS),n-1)*x.std(axis=0,ddof=1)/np.sqrt(n)
    out={}
    for i,k in enumerate(LABELS):
        lo,hi=mean[i]-width[i],mean[i]+width[i]
        if i<len(DIFF_LABELS):
            decision='inside' if lo>-MARGIN and hi<MARGIN else 'outside' if lo>MARGIN or hi<-MARGIN else 'unresolved'
            sensitivity={str(m):'inside' if lo>-m and hi<m else 'outside' if lo>m or hi<-m else 'unresolved' for m in (.01,.005)}
        else:
            decision='positive' if lo>0 else 'negative' if hi<0 else 'unresolved'
            sensitivity={}
        out[k]=dict(mean=float(mean[i]),sd=float(x[:,i].std(ddof=1)),simultaneous_ci=[float(lo),float(hi)],
                    pointwise_bootstrap=np.quantile(boot[:,i],[.025,.975]).tolist())
        if interpret:
            out[k].update(decision=decision,sensitivity=sensitivity)
    return out

def secondary(histories,family):
    out={}
    for g,tag,field in [(g,tag,'F64') for g in (5,6,7) for tag in ('base','10')]+[(5,'10','trap'),(5,'10','PR')]:
        ids,x=vectors(histories,g,tag,field)
        data={}
        for r in (0,1):
            for rule in KERNELS:
                for sh in SHUFFLES:
                    observations=[(record['history'],benefits(record,g,tag,field).get((r,rule,sh))) for record in histories]
                    v=np.asarray([y for h,y in observations if y is not None])
                    if len(v):
                        rng=np.random.default_rng([20261222,family,901,g,int(tag=='10'),r,KERNELS.index(rule),SHUFFLES.index(sh)])
                        ci=np.quantile(v[rng.integers(len(v),size=(20000,len(v)))].mean(axis=1),[.025,.975]).tolist()
                        data[f'{rule}/{sh}/r{r}']=dict(n=len(v),mean=float(v.mean()),pointwise_ci=ci,history_ids=[h for h,y in observations if y is not None])
        if data:
            out[f'g{g}/{tag}/{field}']=dict(benefits=data,complete_family_ids=ids,difference_vectors=x.tolist(),
                differences=primary(x,family,interpret=False) if len(x)>=2 else None)
    return out

def readout(folder,family):
    histories=records(folder,family)
    ids,x=vectors(histories)
    n=len(ids)
    N=len(histories)
    result=dict(family=family,attempted=N,complete=n,complete_ids=ids,missing_ids=sorted(set(range(1,N+1))-set(ids)),
                feasibility95=[float(beta.ppf(.025,n,N-n+1)) if n else 0,float(beta.ppf(.975,n+1,N-n)) if n<N else 1],
                vector_labels=LABELS,vectors=x.tolist(),
                primary=primary(x,family) if n>=2 else None,secondary=secondary(histories,family))
    if n>=2:
        decisions=[r['decision'] for r in result['primary'].values()]
        result['shared_benefit']='PILOT_ONLY' if family==PILOT else 'SUPPORTED_IN_TESTED_RANGE' if n>=32 and decisions[:12]==['inside']*12 and decisions[12:]==['positive']*4 else 'INCONCLUSIVE' if 'outside' not in decisions[:12] else 'CONTRADICTED_IN_TESTED_RANGE'
    return result

def sizing(pilot):
    x=np.asarray(pilot['vectors'],dtype=float)
    if len(x)!=8:
        return dict(status='INCOMPLETE_PILOT')
    residual=1.25*(x-x.mean(axis=0))
    coherent=np.array([.01]*4+[.005]*8)
    scenarios={'registered':np.r_[np.zeros(12),np.full(4,.05)],
               'small_identity':np.r_[np.zeros(12),np.full(4,.02)],
               'large_identity':np.r_[np.zeros(12),np.full(4,.10)],
               'half_margin':np.r_[coherent,np.full(4,.05)]}
    rng=np.random.default_rng([20261222,PILOT,902])
    grid=[]
    for n in (32,40,48,64,80,96):
        totals={k:0 for k in scenarios}
        for _ in range(20):
            sample=residual[rng.integers(len(residual),size=(1000,n))]
            mu=sample.mean(axis=1)
            width=t.ppf(1-.025/16,n-1)*sample.std(axis=1,ddof=1)/np.sqrt(n)
            for k,truth in scenarios.items():
                lo=mu+truth-width
                hi=mu+truth+width
                totals[k]+=int(np.sum(np.all((lo[:,:12]>-MARGIN)&(hi[:,:12]<MARGIN),axis=1)&np.all(lo[:,12:]>0,axis=1)))
        grid.append(dict(n=n,**{k:v/20000 for k,v in totals.items()}))
    possible=[r['n'] for r in grid if r['registered']>=.9]
    return dict(status='SIZED',inflated_sd=residual.std(axis=0,ddof=1).tolist(),replicates=20000,grid=grid,
                chosen=min(possible) if possible else 96,underpowered=not possible)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--folder',type=Path,required=True)
    parser.add_argument('--family',type=lambda x:int(x,0),required=True)
    parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--power',type=Path)
    args=parser.parse_args()
    out=readout(args.folder,args.family)
    write(args.output,out)
    if args.power is not None:
        assert args.family==PILOT
        write(args.power,sizing(out))
