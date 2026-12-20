"""Fresh targeted g6 directional calibration with nested prefixes."""
import argparse
from pathlib import Path
import json
import sys
import traceback
from unittest.mock import patch
import numpy as np
from scipy.stats import beta,t

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'next-decision-M-active-intervention'))
import intervention as prior
base=prior.base
transfer=prior.transfer
N=32
START=0x4d334182
SELECT=0x4d334183
GROWTH=0x4d334184
ANALYSIS=0x4d334185
KERNELS=('candidate','balanced')
SIZES=(1296,7776,46656)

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
        d,a=transfer.draws(h,46656)
    for r in (0,1):
        try:
            with patch.object(base.rec,'NS',START):
                g=base.rec.Growth(r)
                g.grow(base.rec.Draws.make(h),3)
            graphs,info=prior.select(g,[SELECT,h,r],20000,5)
            if graphs is None:
                rows.append(dict(root=r,error='infeasible',selection=info))
                continue
        except Exception:
            rows.append(dict(root=r,error=traceback.format_exc(),stage='selection'))
            continue
        record=dict(root=r,starts={k:dict(edges=graph.edges,tags=graph.tags) for k,graph in [('untreated',g),*graphs.items()]},selection=info,kernels={})
        for kernel in KERNELS:
            try:
                raw,result=transfer.run_pair(graphs,kernel,d,a,46656,h==1)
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

def analyze(rows,folder):
    complete=[r for r in rows if len(r['rows'])==2 and all(len(x.get('kernels',{}))==2 for x in r['rows'])]
    n=len(complete)
    attempts=len(rows)
    feasible=sum(len(r['rows'])==2 and all('starts' in x for x in r['rows']) for r in rows)
    out=dict(attempted=attempts,selection_feasible=feasible,complete=n,
             feasibility_interval95=[float(beta.ppf(.025,feasible,attempts-feasible+1)) if feasible else 0,
                                    float(beta.ppf(.975,feasible+1,attempts-feasible)) if feasible<attempts else 1])
    if n<2 or attempts<N:
        return out
    idx=np.random.default_rng([ANALYSIS,0]).integers(n,size=(20000,n))
    def desc(x):
        return dict(mean=x.mean(axis=0).tolist(),sd=x.std(axis=0,ddof=1).tolist(),
                    pointwise_ci=np.quantile(x[idx].mean(axis=1),[.025,.975],axis=0).T.tolist())
    direct=np.array([[[np.mean([r['kernels']['candidate']['results'][str(M)]['direct'] for r in record['rows']],axis=0)] for M in SIZES] for record in complete]).reshape(n,3,2)
    y=direct[:,-1,:]
    mu=y.mean(axis=0)
    width=t.ppf(.025/2,n-1)*(-1)*y.std(axis=0,ddof=1)/np.sqrt(n)
    out['primary']={k:dict(mean=float(mu[j]),simultaneous_ci=[float(mu[j]-width[j]),float(mu[j]+width[j])],
                          decision='positive' if mu[j]-width[j]>0 else 'negative' if mu[j]+width[j]<0 else 'inconclusive')
                    for j,k in enumerate(('B_over_M','U'))}
    boot=direct[idx].mean(axis=1)
    means=direct.mean(axis=0)
    ratios={}
    for j,k in enumerate(('B_over_M','U')):
        if means[-1,j]*means[-2,j]>0 and np.all(boot[:,-1,j]*boot[:,-2,j]>0):
            ratio=means[-1,j]/means[-2,j]
            b=boot[:,-1,j]/boot[:,-2,j]
            ratios[k]=dict(ratio=float(ratio),pointwise_ci=np.quantile(b,[.025,.975]).tolist(),
                           finite_exponent=float(np.log(ratio)/np.log(6)),
                           finite_exponent_ci=np.quantile(np.log(b)/np.log(6),[.025,.975]).tolist())
        else:
            ratios[k]=dict(status='sign_or_zero_prevents_log_ratio')
    out['g5_g6_ratios']=ratios
    summary={}
    for M in SIZES:
        result={}
        for kernel in KERNELS:
            fields=('passive','composition','direct','source','forced','observed')
            vals=np.array([[[r['kernels'][kernel]['results'][str(M)][k] for k in fields] for r in x['rows']] for x in complete]).mean(axis=1)
            result[kernel]={k:desc(vals[:,j]) for j,k in enumerate(fields)}
            result[kernel]['forced_residual']=desc(vals[:,5]-vals[:,4])
        diff=np.array([np.mean([np.array(r['kernels']['candidate']['results'][str(M)]['source'])-np.array(r['kernels']['balanced']['results'][str(M)]['source']) for r in x['rows']],axis=0) for x in complete])
        result['paired_source_difference']=desc(diff)
        summary[str(M)]=result
    sizes=np.arange(216,46656,5,dtype=np.longdouble)
    weights=np.column_stack([1+1/sizes,1+11/sizes])
    tails=np.ones_like(weights)
    tails[:-1]=np.cumprod(weights[:0:-1],axis=0)[::-1]
    chunks=[]
    rates={k:[] for k in KERNELS}
    counts=[(M-216)//5 for M in SIZES]
    for record in complete:
        root=[]
        root_rates={k:[] for k in KERNELS}
        with np.load(folder/f"h{record['history']:03d}.npz",allow_pickle=False) as data:
            for r in record['rows']:
                R=r['root']
                for kernel in KERNELS:
                    raw=data[f'r{R}_{kernel}']
                    mismatch=raw[:,0,2]!=raw[:,1,2]
                    root_rates[kernel].append([np.sum(mismatch[:n])/n for n in counts])
                raw=data[f'r{R}_candidate']
                delta=raw[:,1,:2]-raw[:,0,:2]
                f=(delta[:,1]-12*delta[:,0])/(32*sizes)
                bz=tails*np.column_stack([np.ones(len(sizes)),16*sizes+32])*f[:,None]
                parts=[transfer.normalize(bz[a:b].sum(axis=0),46656) for a,b in zip([0,*counts[:-1]],counts)]
                np.testing.assert_allclose(sum(parts),r['kernels']['candidate']['results']['46656']['direct'],rtol=3e-12,atol=2e-12)
                root.append(parts)
        chunks.append(np.asarray(root,dtype=float).mean(axis=0))
        for kernel in KERNELS:
            rates[kernel].append(np.asarray(root_rates[kernel]).mean(axis=0))
    chunks=np.array(chunks)
    summary['g6_components']={k:desc(chunks[:,j]) for j,k in enumerate(('g3_g4','g4_g5','g5_g6'))}
    summary['mismatch_rates']={k:desc(np.asarray(v)) for k,v in rates.items()}
    out['secondary']=summary
    return out

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=HERE)
    args=parser.parse_args()
    folder=args.output/'history'
    folder.mkdir(parents=True,exist_ok=True)
    rows=[history(h,folder) for h in range(1,N+1)]
    out=analyze(rows,folder)
    transfer.write(args.output/'summary.json',out)
    print('Completed',out['complete'],'histories',out.get('primary'),flush=True)

if __name__=='__main__':
    main()
