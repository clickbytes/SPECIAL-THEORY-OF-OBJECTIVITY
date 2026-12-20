"""Exploratory equal-flip-rate contrasts on authenticated complete E4."""
import csv
import gzip
import itertools
import json
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent
SOURCE=HERE.parent/'next-decision-E4-joint-null/full-readout/rows.csv.gz'
with gzip.open(SOURCE,'rt') as stream:
    rows=[r for r in csv.DictReader(stream) if r['g']=='6']
cells=sorted({(int(r['q']),int(r['epsilon'])) for r in rows})
histories=sorted({int(r['history']) for r in rows})
assert len(cells)==125 and len(histories)==8 and len(rows)==8000
lookup={(int(r['q']),int(r['epsilon']),int(r['history']),int(r['root']),r['kernel']):r for r in rows}
assert len(lookup)==8000
benefit=np.empty((8,125))
for i,h in enumerate(histories):
    for j,(q,e) in enumerate(cells):
        rec=[]
        for r in (0,1):
            c=lookup[q,e,h,r,'candidate'];s=lookup[q,e,h,r,'shuffle']
            assert c['cumulative_D_count']==s['cumulative_D_count']
            rec.append(float(s['F64_10'])-float(c['F64_10']))
        benefit[i,j]=np.mean(rec)
fword=np.array([(100-q)*e for q,e in cells])
rword=np.array([(100-q)*(100-e) for q,e in cells])
f=fword/10000
r=rword/10000
pairs=[(a,b) for a,b in itertools.combinations(range(125),2) if fword[a]==fword[b] and fword[a]>0]
x=np.array([benefit[:,a]-benefit[:,b] for a,b in pairs]).T
avg=x.mean(axis=0)
boot=x[np.random.default_rng(2026122073).integers(8,size=(10000,8))].mean(axis=1)
se=boot.std(axis=0,ddof=1)
critical=np.quantile(np.max(abs(boot-avg)/np.where(se>0,se,1),axis=1),.95,method='higher')
equal=[dict(cells=[cells[a],cells[b]],f=float(f[a]),estimate=float(m),
           lower=float(m-critical*d),upper=float(m+critical*d),rows=x[:,i].tolist())
       for i,((a,b),m,d) in enumerate(zip(pairs,avg,se))]
design=np.column_stack([f**i for i in range(1,5)])
extended=np.column_stack([design,f*r,f**2*r,f*r**2])
predictions=[]
for basis in (design,extended):
    pred=np.full_like(benefit,np.nan)
    for group in np.unique(fword):
        test=fword==group
        train=~test
        for h in range(8):
            target=np.delete(benefit,h,axis=0).mean(axis=0)
            coeff,*_=np.linalg.lstsq(basis[train],target[train],rcond=None)
            pred[h,test]=basis[test]@coeff
    assert np.isfinite(pred).all()
    predictions.append(pred)
mse=np.array([np.mean((p-benefit)**2,axis=1) for p in predictions])
difference=mse[1]-mse[0]
boot=difference[np.random.default_rng(2026122074).integers(8,size=(10000,8))].mean(axis=1)
result=dict(cells=cells,histories=histories,equal_f_pairs=equal,benefit=benefit.tolist(),
            predict_f_only=predictions[0].tolist(),predict_copy=predictions[1].tolist(),
            rmse=np.sqrt(mse.mean(axis=1)).tolist(),history_mse=mse.tolist(),
            mse_difference=dict(mean=float(difference.mean()),interval=np.quantile(boot,[.025,.975]).tolist()))
(HERE/'result.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
print(json.dumps({k:result[k] for k in ('rmse','mse_difference')},indent=2))
print('same-f pairs',len(equal),'resolved',sum(a['lower']>0 or a['upper']<0 for a in equal))
print('largest',max(equal,key=lambda a:abs(a['estimate'])))
