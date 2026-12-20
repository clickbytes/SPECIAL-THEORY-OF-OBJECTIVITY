"""Frozen two-cohort return-clock comparison on A4r2."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import sys
import time
import numpy as np

HERE=Path(__file__).resolve().parent
LAB=HERE.parents[4]
BASE=HERE.parents[1]
A=BASE/'A/A4r2'
C=BASE/'C/archived'
sys.path.insert(0,str(A))
import replicate
sys.path.insert(0,str(C))
import returns
NS=0x4e394358
COHORTS=('uniform','original')
N=37326
RECORDS=HERE/'records'


def digest(data):
    return hashlib.sha256(data).hexdigest()


def sources(h):
    return np.stack([np.random.default_rng([NS,h,c]).choice(n,8,replace=False) for c,n in enumerate((N,174))])


def evaluate(s,src):
    flat=src.ravel()
    ix=np.arange(len(flat))
    basis=np.zeros((s.shape[0],len(flat)))
    basis[flat,ix]=1
    prev,cur=basis,s@basis
    def means(v):return v[flat,ix].reshape(2,8).mean(axis=1)
    moments=[np.ones(2),means(cur)]
    for _ in range(2,len(returns.K)):
        prev,cur=cur,2*(s@cur)-prev
        moments.append(means(cur))
    moments=np.asarray(moments)
    v=basis;ticks=[np.ones(2)]
    for _ in range(16):
        v=(s@v+v)/2;ticks.append(means(v))
    heat=returns.HEAT@moments
    wave=returns.WAVE@moments
    error=max(abs(returns.HEAT[:,:49]@moments[:49]-heat).max(),abs(returns.WAVE[:,:49]@moments[:49]-wave).max())
    assert error<=1e-10
    walkers=np.stack([np.interp(returns.TIMES,np.arange(17),np.asarray(ticks)[:,c]) for c in range(2)],axis=1)
    y=np.stack([heat,walkers,wave],axis=1).transpose(2,1,0).reshape(2,3,len(returns.A),4)
    return y,float(error)


def generate(h):
    path=A/'history'/f'h{h:03d}.json'
    archived=json.loads(path.read_bytes())['record']
    assert archived['eligible'] and not archived['errors']
    targets={(x['root'],x['band']):x for x in archived['measurements'] if x['g']==6}
    src=sources(h)
    values=np.empty((2,2,2,3,len(returns.A),4));gaps=np.empty((2,2));checks=[]
    start=time.perf_counter()
    for root in (0,1):
        streams=[np.random.default_rng([replicate.NS,h,s]) for s in range(4)]
        base=replicate.Network(root)
        replicate.advance(base,streams,None,216)
        selection=next(s for s in archived['selection'] if s['root']==root)
        assert selection['edges_sha256']==digest(np.asarray(base.edges,dtype='<i4').tobytes())
        ends={}
        for band in ('short','far'):
            target=np.asarray([b for a,b in base.edges])
            for token in selection[band+'_switches'].split():
                i,j=map(int,token.split('-'));target[i],target[j]=target[j],target[i]
            ends[band]=target
        owner=list(range(216))
        replicate.advance(base,streams,owner,6**6)
        raw=np.asarray(base.edges,dtype='<i4')
        labels=np.asarray(owner);positions=np.flatnonzero(labels>=0)
        assert np.array_equal(np.sort(labels[positions]),np.arange(216))
        births=digest(bytes(base.bits));tags=digest(bytes(base.tags()))
        for i,band in enumerate(('short','far')):
            edges=raw.copy();edges[positions,1]=ends[band][labels[positions]]
            target=targets[root,band]
            assert digest(edges.tobytes())==target['edges_sha256']
            assert births==target['births_sha256'] and tags==target['tags_sha256']
            operator=returns.matrix(N,edges)
            y,error=evaluate(operator,src)
            if h in (1,33) and root==0 and i==0:
                for c in range(2):
                    ref,_=returns.evaluate(operator,src[c])
                    assert np.max(abs(ref-y[c]))<1e-12
            values[root,i]=y;gaps[root,i]=target['gap'];checks.append(error)
    # This file is written only once per history; future invocations verify the source digest.
    path_out=RECORDS/f'h{h:03d}.npz'
    temp=path_out.with_suffix('.tmp.npz')
    np.savez_compressed(temp,values=values,gaps=gaps,sources=src,source_digest=digest(path.read_bytes()),
                        truncation=max(checks),seconds=time.perf_counter()-start)
    temp.replace(path_out)
    return values,gaps,src


def collect(ids):
    RECORDS.mkdir(exist_ok=True)
    data=[];gaps=[];hashes={}
    for h in ids:
        path=RECORDS/f'h{h:03d}.npz'
        if not path.exists():
            generate(h)
            if h%8==0:print('completed',h,flush=True)
        with np.load(path,allow_pickle=False) as rec:
            assert str(rec['source_digest'])==digest((A/'history'/f'h{h:03d}.json').read_bytes())
            assert np.array_equal(rec['sources'],sources(h)) and rec['truncation']<=1e-10
            data.append(rec['values']);gaps.append(rec['gaps'])
        hashes[path.name]=digest(path.read_bytes())
    return np.array(data),np.array(gaps),hashes


def train():
    data,gaps,hashes=collect(range(1,33))
    fits={}
    for c,cohort in enumerate(COHORTS):
        fits[cohort]={name:returns.optimum(data[:,:,0,c,k],data[:,:,1,c,k,20]) for k,name in enumerate(returns.NAMES)}
    result=dict(histories=list(range(1,33)),fits=fits,record_sha256=hashes,code_sha256=digest(Path(__file__).read_bytes()))
    path=HERE/'training.json'
    if path.exists():assert json.loads(path.read_bytes())==result
    else:path.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')


def score():
    train=json.loads((HERE/'training.json').read_bytes())
    assert train['code_sha256']==digest(Path(__file__).read_bytes())
    for name,value in train['record_sha256'].items():assert digest((RECORDS/name).read_bytes())==value
    data,gaps,hashes=collect(range(33,129))
    rng=np.random.default_rng([NS,0,9])
    n=96
    indices=rng.integers(n,size=(20000,n))
    weights=np.vstack([np.ones(n),np.stack([np.bincount(r,minlength=n) for r in indices])])/n
    scores={};rows=[]
    for c,cohort in enumerate(COHORTS):
        fit=train['fits'][cohort];common=fit['heat']['index']
        for k,name in enumerate(returns.NAMES):
            target=data[:,:,1,c,k,20]
            source=data[:,:,0,c,k]
            separate=fit[name]['index']
            denom=weights@(target**2).mean(axis=(1,2))
            losses=[]
            for j in (common,separate,20):
                square=(source[:,:,j]-target)**2
                losses.append(np.sqrt((weights@square.mean(axis=(1,2)))/denom))
            for key,vec in (('common',losses[0]),('vs_separate',losses[0]-losses[1]),('vs_unity',losses[0]-losses[2])):
                scores[f'{cohort}_{name}_{key}']=dict(estimate=float(vec[0]),marginal95=np.quantile(vec[1:],[.025,.975]).tolist(),simultaneous=np.quantile(vec[1:],[.05/36,1-.05/36]).tolist())
            for i,h in enumerate(range(33,129)):
                for root in (0,1):
                    for j,tick in enumerate(returns.T):
                        far=float(target[i,root,j])
                        rows.append(dict(history=h,root=root,cohort=cohort,process=name,tick=int(tick),far=far,
                                         local_common=float(source[i,root,common,j]),local_separate=float(source[i,root,separate,j]),local_unity=float(source[i,root,20,j])))
    gap_ratio=float(np.exp(np.log(gaps[:,:,1]/gaps[:,:,0]).mean()))
    out=dict(training_sha256=digest((HERE/'training.json').read_bytes()),scores=scores,record_sha256=hashes,
             slow_heat_ratio=gap_ratio,slow_wave_ratio=float(np.sqrt(gap_ratio)),histories=96)
    (HERE/'scores.json').write_text(json.dumps(out,indent=2,allow_nan=False)+'\n')
    with (HERE/'residuals.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n');writer.writeheader();writer.writerows(rows)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('stage',choices=('train','score'))
    args=parser.parse_args()
    {'train':train,'score':score}[args.stage]()
