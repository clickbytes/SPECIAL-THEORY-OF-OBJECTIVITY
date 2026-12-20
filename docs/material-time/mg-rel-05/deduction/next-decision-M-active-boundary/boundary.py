"""Fresh targeted boundary challenge, no reuse of prior controlled outcomes."""
import argparse
from pathlib import Path
import sys
from unittest.mock import patch
import numpy as np
from scipy.stats import beta,t

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'next-decision-M-active-intervention'))
import intervention as prior
START=0x4d334172
SELECT=0x4d334173
GROWTH=0x4d334174
ANALYSIS=0x4d334175
N=192
MARGINS=np.array([.00011582821179128326,.222569850037739])

def summarize(rows):
    complete=[r for r in rows if len(r['rows'])==2 and all(len(x.get('kernels',{}))==2 for x in r['rows'])]
    n=len(complete)
    attempts=len(rows)
    feasible=sum(len(r['rows'])==2 and all('starts' in x for x in r['rows']) for r in rows)
    out=dict(attempted=attempts,selection_feasible=feasible,complete=n,underpowered=n<144,
             feasibility_interval95=[float(beta.ppf(.025,feasible,attempts-feasible+1)) if feasible else 0,
                                    float(beta.ppf(.975,feasible+1,attempts-feasible)) if feasible<attempts else 1])
    if n<2:
        return out
    idx=np.random.default_rng([ANALYSIS,0]).integers(n,size=(20000,n))
    def desc(x):
        return dict(mean=x.mean(axis=0).tolist(),sd=x.std(axis=0,ddof=1).tolist(),
                    pointwise_ci=np.quantile(x[idx].mean(axis=1),[.025,.975],axis=0).T.tolist())
    diff=np.array([[np.array(x['kernels']['candidate']['results']['7776']['source'])-np.array(x['kernels']['balanced']['results']['7776']['source']) for x in r['rows']] for r in complete])
    paired=diff.mean(axis=1)
    mu=paired.mean(axis=0)
    se=paired.std(axis=0,ddof=1)/np.sqrt(n)
    lower=mu[0]-t.ppf(.95,n-1)*se[0]
    width=t.ppf(.975,n-1)*se[1]
    out['primary']=dict(mean=float(mu[0]),sd=float(paired[:,0].std(ddof=1)),margin=float(MARGINS[0]),one_sided_lower95=float(lower),
                        decision='boundary_exceeded' if lower>MARGINS[0] and n>=144 else 'inconclusive',
                        bootstrap_pointwise=np.quantile(paired[idx,0].mean(axis=1),[.025,.975]).tolist(),
                        root_means=diff[:,:,0].mean(axis=0).tolist())
    out['secondary_U']=dict(mean=float(mu[1]),sd=float(paired[:,1].std(ddof=1)),margin=float(MARGINS[1]),ci95=[float(mu[1]-width),float(mu[1]+width)],
                            decision='inside' if abs(mu[1])+width<=MARGINS[1] else 'outside' if abs(mu[1])-width>MARGINS[1] else 'unresolved',
                            bootstrap_pointwise=np.quantile(paired[idx,1].mean(axis=1),[.025,.975]).tolist(),
                            root_means=diff[:,:,1].mean(axis=0).tolist())
    summary={}
    for M in (1296,7776):
        result={}
        for kernel in ('candidate','balanced'):
            fields=('passive','composition','direct','source','forced','observed')
            vals=np.array([[[r['kernels'][kernel]['results'][str(M)][k] for k in fields] for r in x['rows']] for x in complete]).mean(axis=1)
            result[kernel]={k:desc(vals[:,j]) for j,k in enumerate(fields)}
            result[kernel]['forced_residual']=desc(vals[:,5]-vals[:,4])
        summary[str(M)]=result
    out['descriptive']=summary
    return out

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=HERE)
    args=parser.parse_args()
    folder=args.output/'history'
    folder.mkdir(parents=True,exist_ok=True)
    records=[]
    with patch.object(prior,'HERE',HERE),patch.object(prior,'START',START),patch.object(prior,'SELECT',SELECT),patch.object(prior,'GROWTH',GROWTH):
        for h in range(1,N+1):
            records.append(prior.history(h,folder))
    summary=summarize(records)
    prior.transfer.write(args.output/'summary.json',summary)
    print('Completed',summary['complete'],'histories',summary.get('primary'),flush=True)

if __name__=='__main__':
    main()
