"""Exact active-count identity and observed differences under ordinary controls."""
import argparse
import json
from pathlib import Path
import numpy as np
from ancestry import LAB,parent_indices,KERNELS,SHUFFLES

def study(folder):
    allrows=[]
    checks=0
    for path in sorted(folder.glob('h*.json')):
        record=json.loads(path.read_text())
        h=record['history']
        gmax=record['gmax']
        with np.load(path.with_suffix('.npz'),allow_pickle=False) as data:
            for r in (0,1):
                parent=parent_indices(data[f'r{r}_ages'])
                rows={(row['rule'],row['arm']):row for row in record['rows'] if row['root']==r}
                for rule in KERNELS:
                    for arm in (rule,*SHUFFLES):
                        row=rows[rule,arm]
                        if 'error' in row:
                            continue
                        seq=data[f'r{r}_{rule}_{arm}_events']
                        y=np.r_[r,seq].astype(np.int64)
                        C=r+np.cumsum(6*seq.astype(np.int64)-y[parent])
                        assert np.all((C>=0)&(C<=1+5*np.arange(1,len(seq)+1)))
                        for g in range(3,gmax+1):
                            cutoff=(6**g-1)//5
                            d=row['levels'][str(g)]
                            assert C[cutoff-1]==d['active_D']
                            assert seq[:cutoff].sum()==d['birth_D']
                            checks+=1
                            allrows.append(dict(history=h,root=r,rule=rule,arm=arm,g=g,active=int(C[cutoff-1]),birth=int(seq[:cutoff].sum())))
    return allrows,checks

def summary(rows,cohort):
    ix={(r['history'],r['root'],r['rule'],r['arm'],r['g']):r for r in rows}
    out={}
    for g in sorted(set(r['g'] for r in rows)):
        summaries={}
        for rule in KERNELS:
            for sh in SHUFFLES:
                histories=sorted(set(r['history'] for r in rows if r['g']==g))
                complete=[h for h in histories if all((h,r,rule,arm,g) in ix for r in (0,1) for arm in (rule,sh))]
                if len(complete)<2:continue
                d=[]
                exact=[]
                for h in complete:
                    z=[]
                    for r in (0,1):
                        a,b=ix[h,r,rule,rule,g],ix[h,r,rule,sh,g]
                        assert a['birth']==b['birth']
                        z.append((b['active']-a['active'])/6**g)
                        exact.append(a['active']==b['active'])
                    d.append(z)
                x=np.array(d)
                rng=np.random.default_rng([0x4d334190,cohort,g,KERNELS.index(rule),SHUFFLES.index(sh),1])
                boot=rng.integers(len(x),size=(20000,len(x)))
                summaries[f'{rule}/{sh}']=dict(histories=len(x),root_signed_mean=x.mean(axis=0).tolist(),
                    pooled_signed_mean=float(x.mean()),pooled_abs_mean=float(np.abs(x).mean()),
                    pooled_signed_ci=np.quantile(x.mean(axis=1)[boot].mean(axis=1),[.025,.975]).tolist(),
                    pooled_abs_ci=np.quantile(np.abs(x).mean(axis=1)[boot].mean(axis=1),[.025,.975]).tolist(),
                    exact_active_root_pairs=sum(exact),total_root_pairs=len(exact),range=[float(x.min()),float(x.max())])
        out[str(g)]=summaries
    return out

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--cohort',choices=['pilot','validation','validation-g7'],required=True)
    args=parser.parse_args()
    rows,n=study(LAB/args.cohort)
    cohort=['pilot','validation','validation-g7'].index(args.cohort)
    print(json.dumps(dict(cohort=args.cohort,exact_endpoint_checks=n,summary=summary(rows,cohort)),indent=2))
