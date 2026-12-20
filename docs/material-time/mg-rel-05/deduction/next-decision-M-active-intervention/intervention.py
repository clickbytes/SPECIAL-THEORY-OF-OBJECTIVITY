"""Fresh controlled high/low N12 experiment."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
import traceback
from unittest.mock import patch
import numpy as np
from scipy.stats import beta,t

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'next-decision-M-active-transfer'))
import transfer
from selection import select,base
N=64
START=0x4d334162
SELECT=0x4d334163
GROWTH=0x4d334164
ANALYSIS=0x4d334165
KERNELS=('candidate','balanced')

def history(h,folder):
    path=folder/f'h{h:03d}.json'
    datafile=folder/f'h{h:03d}.npz'
    stamp=transfer.digest(HERE/'FREEZE.sha256')
    if path.exists():
        r=json.loads(path.read_text())
        assert r['history']==h and r['freeze']==stamp and r['data_sha256']==transfer.digest(datafile)
        return r
    rows=[]
    arrays={}
    with patch.object(transfer,'GROWTH',GROWTH):
        d,a=transfer.draws(h,7776)
    for r in (0,1):
        try:
            with patch.object(base.rec,'NS',START):
                g=base.rec.Growth(r)
                g.grow(base.rec.Draws.make(h),3)
            graphs,info=select(g,[SELECT,h,r],20000,5)
            if graphs is None:
                rows.append(dict(root=r,error='infeasible',selection=info))
                continue
        except Exception:
            rows.append(dict(root=r,error=traceback.format_exc(),stage='selection'))
            continue
        record=dict(root=r,starts={k:dict(edges=graph.edges,tags=graph.tags) for k,graph in [('untreated',g),*graphs.items()]},selection=info,kernels={})
        for kernel in KERNELS:
            try:
                raw,result=transfer.run_pair(graphs,kernel,d,a,7776,h==1)
                assert raw[0,0,0]==raw[0,1,0] and raw[0,1,1]-raw[0,0,1]==info['span']
                if kernel=='candidate':
                    assert base.probability(raw[0],216,kernel)==info['span']/(32*216)
                else:
                    assert base.probability(raw[0],216,kernel)==0
                arrays[f'r{r}_{kernel}']=raw
                record['kernels'][kernel]=result
            except Exception:
                record.setdefault('errors',{})[kernel]=traceback.format_exc()
        rows.append(record)
    tmp=datafile.with_suffix('.tmp.npz')
    np.savez_compressed(tmp,**arrays)
    tmp.replace(datafile)
    record=dict(history=h,freeze=stamp,data_sha256=transfer.digest(datafile),rows=rows)
    transfer.write(path,record)
    print('history',h,'complete',sum(len(r.get('kernels',{}))==2 for r in rows),flush=True)
    return record

def primary(rows,folder):
    complete=[r for r in rows if len(r['rows'])==2 and all(len(x.get('kernels',{}))==2 for x in r['rows'])]
    n=len(complete)
    attempts=len(rows)
    feasible=sum(len(r['rows'])==2 and all('starts' in x for x in r['rows']) for r in rows)
    out=dict(attempted=attempts,selection_feasible=feasible,complete=n,
             feasibility_interval95=[float(beta.ppf(.025,feasible,attempts-feasible+1)) if feasible else 0,
                                    float(beta.ppf(.975,feasible+1,attempts-feasible)) if feasible<attempts else 1])
    if n<2:
        return out
    idx=np.random.default_rng([ANALYSIS,0]).integers(n,size=(20000,n))
    def summarize(x):
        return dict(mean=x.mean(axis=0).tolist(),sd=x.std(axis=0,ddof=1).tolist(),
                    pointwise_ci=np.quantile(x[idx].mean(axis=1),[.025,.975],axis=0).T.tolist())
    out['initial_span']=summarize(np.array([np.mean([r['selection']['span'] for r in x['rows']]) for x in complete])[:,None])
    allspans=[r['selection']['span'] for x in complete for r in x['rows']]
    out['initial_span'].update(min=min(allspans),max=max(allspans))
    y=np.array([np.mean([r['kernels']['candidate']['results']['1296']['direct'] for r in x['rows']],axis=0) for x in complete])
    mu=y.mean(axis=0)
    width=t.isf(.025/2,n-1)*y.std(axis=0,ddof=1)/np.sqrt(n)
    out['primary']={k:dict(mean=float(mu[j]),simultaneous_ci=[float(mu[j]-width[j]),float(mu[j]+width[j])],
                          decision='positive' if mu[j]-width[j]>0 else 'negative' if mu[j]+width[j]<0 else 'inconclusive')
                    for j,k in enumerate(('B_over_M','U'))}
    secondary={}
    for M in (1296,7776):
        result={}
        for kernel in KERNELS:
            fields=('passive','composition','direct','source','forced','observed')
            vals=np.array([[[r['kernels'][kernel]['results'][str(M)][k] for k in fields] for r in x['rows']] for x in complete]).mean(axis=1)
            result[kernel]={k:summarize(vals[:,j]) for j,k in enumerate(fields)}
            result[kernel]['forced_residual']=summarize(vals[:,5]-vals[:,4])
        diff=np.array([np.mean([np.array(r['kernels']['candidate']['results'][str(M)]['source'])-np.array(r['kernels']['balanced']['results'][str(M)]['source']) for r in x['rows']],axis=0) for x in complete])
        result['paired_source_difference']=summarize(diff)
        secondary[str(M)]=result
    size=np.arange(216,7776,5,dtype=np.longdouble)
    weights=np.column_stack([1+1/size,1+11/size])
    tails=np.ones_like(weights)
    tails[:-1]=np.cumprod(weights[:0:-1],axis=0)[::-1]
    chunks=[]
    for record in complete:
        root=[]
        with np.load(folder/f"h{record['history']:03d}.npz",allow_pickle=False) as data:
            for r in record['rows']:
                raw=data[f"r{r['root']}_candidate"]
                diff=raw[:,1,:2]-raw[:,0,:2]
                f=(diff[:,1]-12*diff[:,0])/(32*size)
                bz=tails*np.column_stack([np.ones(len(size)),16*size+32])*f[:,None]
                early=transfer.normalize(bz[:(1296-216)//5].sum(axis=0),7776)
                late=transfer.normalize(bz[(1296-216)//5:].sum(axis=0),7776)
                np.testing.assert_allclose(early+late,r['kernels']['candidate']['results']['7776']['direct'],rtol=3e-12,atol=2e-12)
                root.append([early,late])
        chunks.append(np.asarray(root,dtype=float).mean(axis=0))
    chunks=np.array(chunks)
    secondary['g5_components']=dict(early=summarize(chunks[:,0]),late=summarize(chunks[:,1]))
    out['secondary']=secondary
    return out

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=HERE)
    args=parser.parse_args()
    folder=args.output/'history'
    folder.mkdir(parents=True,exist_ok=True)
    rows=[history(h,folder) for h in range(1,N+1)]
    out=primary(rows,folder)
    transfer.write(args.output/'summary.json',out)
    print('Completed',out['complete'],'histories',out.get('primary'),flush=True)

if __name__=='__main__':
    main()
