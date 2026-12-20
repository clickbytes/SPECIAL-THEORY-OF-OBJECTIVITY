"""Exploratory event genealogy metrics from frozen physical-slot sequence arrays."""
import argparse
import json
from pathlib import Path
import numpy as np
from scipy.stats import spearmanr
HERE=Path(__file__).resolve().parent
LAB=HERE.parent/'next-decision-M-shuffle'
KERNELS=('candidate','balanced','identity')
SHUFFLES=('shuffle','age_shuffle')

def parent_indices(ages):
    parent=np.arange(1,len(ages)+1,dtype=np.int64)-ages
    assert np.all((parent>=0)&(parent<np.arange(1,len(ages)+1)))
    assert np.bincount(parent,minlength=len(ages)+1).max()<=6
    return parent

def metrics(events,parents,root):
    labels=np.r_[root,events]
    p=labels[parents]
    y=events
    equal=p==y
    matrix=np.bincount(2*p+y,minlength=4).reshape(2,2)
    total=len(events)
    expected=(matrix.sum(axis=1)@matrix.sum(axis=0))/total**2
    run=np.ones(total+1,dtype=np.int64)
    depth=np.zeros(total+1,dtype=np.int64)
    for i,par in enumerate(parents,1):
        depth[i]=depth[par]+1
        run[i]=run[par]+1 if labels[i]==labels[par] else 1
    ancestor=np.arange(total+1,dtype=np.int64)
    parent_with_root=np.r_[0,parents]
    distant={}
    for distance in range(1,9):
        ancestor=parent_with_root[ancestor]
        if distance in (2,4,8):
            use=depth>=distance
            distant[f'agreement_{distance}']=float(np.mean(labels[use]==labels[ancestor[use]])) if use.any() else None
            distant[f'eligible_{distance}']=int(use.sum())
    return dict(parent_agreement=float(equal.mean()),
                agreement_excess=float(equal.mean()-expected),
                T_to_D=float(matrix[0,1]/matrix[0].sum()) if matrix[0].sum() else None,
                D_to_T=float(matrix[1,0]/matrix[1].sum()) if matrix[1].sum() else None,
                long_run=float(np.mean(run[1:]>=4)),mean_run=float(run[1:].mean()),
                parent_D=float(p.mean()),birth_D=float(y.mean()),transition_counts=matrix.tolist(),**distant)

def study(folder):
    records=[]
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
                        for g in range(5,gmax+1):
                            cutoff=(6**g-1)//5
                            d=row['levels'][str(g)]['diagnostics']['10']
                            records.append(dict(history=h,root=r,rule=rule,arm=arm,g=g,F64=d.get('F64'),
                                                **metrics(seq[:cutoff],parent[:cutoff],r)))
    return records

def summarize(rows,cohort):
    out={}
    index={(r['history'],r['root'],r['rule'],r['arm'],r['g']):r for r in rows}
    keys=('parent_agreement','agreement_excess','T_to_D','D_to_T','agreement_2','agreement_4','agreement_8','long_run','mean_run')
    for g in sorted(set(r['g'] for r in rows)):
        histories=sorted(set(r['history'] for r in rows if r['g']==g))
        by={}
        for rule in KERNELS:
            for sh in SHUFFLES:
                complete=[h for h in histories if all((h,r,rule,arm,g) in index for r in (0,1) for arm in (rule,sh))]
                if len(complete)<2:
                    continue
                count=len(complete)
                rng=np.random.default_rng([0x4d334190,cohort,g,KERNELS.index(rule),SHUFFLES.index(sh)])
                boot=rng.integers(count,size=(20000,count))
                entry=dict(histories=count,metrics={})
                for k in keys:
                    vals=[[[index[h,r,rule,arm,g][k] for arm in (rule,sh)] for r in (0,1)] for h in complete]
                    if any(x is None for z in vals for p in z for x in p):
                        entry['metrics'][k]=dict(status='UNDEFINED_FOR_SOME_ROOT')
                        continue
                    a=np.asarray(vals,dtype=float)
                    d=a[:,:,0]-a[:,:,1]
                    x=d.mean(axis=1)
                    entry['metrics'][k]=dict(source_means=a[:,:,0].mean(axis=0).tolist(),shuffle_means=a[:,:,1].mean(axis=0).tolist(),
                       difference_means=d.mean(axis=0).tolist(),pooled_difference=float(x.mean()),pointwise_ci=np.quantile(x[boot].mean(axis=1),[.025,.975]).tolist())
                p=np.array([[index[h,r,rule,rule,g]['parent_agreement']-index[h,r,rule,sh,g]['parent_agreement'] for r in (0,1)] for h in complete]).mean(axis=1)
                f=np.array([[index[h,r,rule,sh,g]['F64']-index[h,r,rule,rule,g]['F64'] for r in (0,1)] for h in complete]).mean(axis=1)
                if p.std()>0 and f.std()>0:
                    entry['parent_agreement_vs_F64_benefit']=dict(pearson=float(np.corrcoef(p,f)[0,1]),spearman=float(spearmanr(p,f).statistic))
                by[f'{rule}/{sh}']=entry
        out[str(g)]=by
    return out

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--cohort',choices=['pilot','validation','validation-g7'],required=True)
    args=parser.parse_args()
    rows=study(LAB/args.cohort)
    cohort=['pilot','validation','validation-g7'].index(args.cohort)
    print(json.dumps(dict(cohort=args.cohort,rows=rows,summary=summarize(rows,cohort)),indent=2,allow_nan=False))
