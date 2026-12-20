"""Prespecified exploratory tables. The two roots never become separate bootstrap units."""
import itertools
import numpy as np


PAIRS=(('far','short'),('middle','short'),('far','middle'))
METRICS=('gap','U','Z')


def infer(matrix,namespace):
    assert matrix.shape==(8,9)
    rng=np.random.default_rng([namespace,0,8])
    estimates=matrix.mean(axis=0)
    draws=matrix[rng.integers(8,size=(20000,8))].mean(axis=1)
    marginal=np.percentile(draws,[2.5,97.5],axis=0).T
    sd=draws.std(axis=0,ddof=1)
    sd[np.ptp(matrix,axis=0)==0]=0
    delta=np.divide(draws-estimates,sd,out=np.zeros_like(draws),where=sd>0)
    radius=np.percentile(np.max(np.abs(delta),axis=1),95)*sd
    joint=np.column_stack([estimates-radius,estimates+radius])
    signs=np.array(list(itertools.product((-1,1),repeat=8)))
    p=(np.abs(signs@matrix/8)>=abs(estimates)-1e-14).mean(axis=0)
    order=np.argsort(p)
    holm=np.empty_like(p)
    holm[order]=np.minimum(1,np.maximum.accumulate(p[order]*np.arange(len(p),0,-1)))
    return marginal,joint,p,holm


def summarize(rows,eligible,namespace):
    index={(r['history'],r['root'],r['g'],r['arm']):r for r in rows}
    assert len(index)==len(rows)
    complete=[]
    for h in range(1,9):
        ok=all(eligible[h,r]['passed'] for r in (0,1))
        cells=[row for row in rows if row['history']==h]
        if ok and len(cells)==60 and all(row['status']=='ok' for row in cells):
            complete.append(h)
    exact=[h for h in complete if all(eligible[h,r]['span']==0 for r in (0,1))]
    table=[]
    primary=[]

    def add(pool,g,arm1,arm0,metric,scope):
        data=[]
        for h in pool:
            differences=[]
            for r in range(2):
                x=index[h,r,g,arm1][metric]
                y=index[h,r,g,arm0][metric]
                differences.append(np.log(x/y) if metric=='gap' else x-y)
            data.append(differences)
        item=dict(scope=scope,g=g,n=len(pool),first=arm1,second=arm0,metric=metric)
        if data:
            arr=np.array(data)
            paired=arr.mean(axis=1)
            mean=np.exp if metric=='gap' else np.asarray
            item.update(estimate=float(mean(paired.mean())),roots=mean(arr.mean(axis=0)).tolist(),
                        positive=int(sum(paired>0)),negative=int(sum(paired<0)),ties=int(sum(paired==0)))
            if scope=='main':
                primary.append(paired)
        table.append(item)

    for mode in ('passive','active','quantile'):
        for g in (5,4,3):
            scope='main' if mode=='passive' and g==5 else 'secondary'
            for a,b in PAIRS:
                for metric in METRICS:
                    add(complete,g,a+'_'+mode,b+'_'+mode,metric,scope)
    for k in ('short','middle','far'):
        add(complete,5,k+'_quantile',k+'_active','mismatch','coupling')
    for a,b in PAIRS:
        for metric in METRICS:
            add(exact,5,a+'_passive',b+'_passive',metric,'exact')
    if len(complete)==8:
        marginal,joint,p,holm=infer(np.array(primary).T,namespace)
        for i,item in enumerate(table[:9]):
            assert item['scope']=='main'
            transform=np.exp if item['metric']=='gap' else np.asarray
            item.update(marginal95=transform(marginal[i]).tolist(),joint95=transform(joint[i]).tolist(),
                        raw_p=float(p[i]),holm_p=float(holm[i]))
    return dict(complete=complete,exact=exact,table=table)
