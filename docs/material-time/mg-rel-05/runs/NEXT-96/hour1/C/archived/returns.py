"""ARC-C1. Streaming snapshot returns. No generated training or campaign graphs."""
import csv
import hashlib
import io
import json
import os
from pathlib import Path
import resource
import subprocess
import sys
import time

import numpy as np
from scipy import sparse
from scipy.special import ive,jv

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[4]/'recovery05'
T = np.arange(2,9,2)
A = np.arange(20,81)/40
TIMES = np.outer(A,T).ravel()
K = np.arange(65)
HEAT = ive(K,TIMES[:,None])*(1+(K>0))
WAVE = jv(2*K,np.sqrt(2)*TIMES[:,None])*(1+(K>0))
NAMES = ('heat','walk','wave')
MODELS = ('common','separate','unity')


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def encode(x):
    return (json.dumps(x,indent=2,allow_nan=False)+'\n').encode()


def matrix(n,edges):
    i,j = edges.T
    adjacency = sparse.csr_matrix((np.ones(len(i)),(i,j)),shape=(n,n))
    adjacency = adjacency + adjacency.T
    assert adjacency.nnz==2*len(edges)
    degree = np.asarray(adjacency.sum(axis=1)).ravel()
    assert min(degree)>0
    d = sparse.diags(1/np.sqrt(degree))
    return (d@adjacency@d).tocsr()


def evaluate(s,sources):
    idx = np.arange(len(sources))
    basis = np.zeros((s.shape[0],len(sources)))
    basis[sources,idx] = 1
    prev,cur = basis,s@basis
    moments = [1.,cur[sources,idx].mean()]
    for _ in range(2,len(K)):
        prev,cur = cur,2*(s@cur)-prev
        moments.append(cur[sources,idx].mean())
    v = basis
    ticks = [1.]
    for _ in range(16):
        v = (s@v+v)/2
        ticks.append(v[sources,idx].mean())
    heat,wave = HEAT@moments,WAVE@moments
    error = max(abs(HEAT[:,:49]@moments[:49]-heat).max(),abs(WAVE[:,:49]@moments[:49]-wave).max())
    assert error<=1e-10
    return np.array([heat,np.interp(TIMES,np.arange(17),ticks),wave]).reshape(3,len(A),4),float(error)


def references():
    data = json.loads((HERE.parent/'C1/fixtures.json').read_text())
    out = {}
    for graph in data['fixtures']:
        n = graph['n']
        s = matrix(n,np.array(graph['edges']))
        y,trunc = evaluate(s,np.arange(n))
        ev = np.clip(np.linalg.eigvalsh(np.eye(n)-s.toarray()),0,2)
        tick = np.floor(TIMES).astype(int)[:,None]
        f = TIMES[:,None]-tick
        heat = np.exp(-np.outer(TIMES,ev))
        walk = (1-ev/2)**tick*(1-f*ev/2)
        wave = np.cos(np.outer(TIMES,np.sqrt(ev)))
        exact = np.array([heat,walk,wave]).mean(axis=2)
        errors = abs(exact-y.reshape(3,-1)).max(axis=1)
        assert np.max(errors)<=1e-10
        out[graph['name']] = dict(exact=errors.tolist(),truncation=trunc)
    return out


def draw(h):
    return np.random.Generator(np.random.PCG64([0x41524343,1,h])).choice(174,8,replace=False)


def extract(histories):
    data = json.loads((BASE/'observations.json').read_text())
    rows = {(r['history'],r['root'],r['g'],r['arm']):r for r in data}
    assert len(rows)==len(data)==960
    curves = np.empty((len(histories),2,3,2,3,len(A),4))
    gaps = np.empty(curves.shape[:4])
    worst = 0.
    with np.load(BASE/'snapshots.npz',allow_pickle=False) as archive:
        for i,h in enumerate(histories):
            sources = draw(h)
            for root in (0,1):
                for size,g in enumerate((3,4,5)):
                    for arm,name in enumerate(('local_passive','far_passive')):
                        key = f'h{h}_r{root}_g{g}_{name}'
                        row = rows[h,root,g,name]
                        n = row['n']
                        assert n==2+4*((6**g-1)//5)
                        edges = archive[key+'_edges']
                        assert edges.shape==(6**g,2) and row['m']==len(edges)
                        assert hashlib.sha256(edges.tobytes()).hexdigest()==row['edges_sha256']
                        slots = archive[key+'_slots']
                        assert len(slots)==(6**g-1)//5
                        if arm:
                            np.testing.assert_array_equal(prev,slots)
                        else:
                            prev = slots
                        y,err = evaluate(matrix(n,edges),sources)
                        worst = max(worst,err)
                        curves[i,root,size,arm] = y
                        gaps[i,root,size,arm] = row['gap']
    assert np.isfinite(curves).all() and np.all((gaps>0)&(gaps<2))
    return curves,gaps,worst


def optimum(x,y):
    # history x root x dilation x tick, target has no dilation axis
    rms = np.sqrt(np.mean(y*y))
    values = np.sqrt(np.mean((x-y[:,:,None,:])**2,axis=(0,1,3)))/rms
    best = min(np.where(values<=values.min()+1e-12)[0],key=lambda i:(abs(i-20),i))
    sep = values[np.abs(np.arange(len(A))-best)>=8].min()-values[best]
    return dict(index=int(best),factor=float(A[best]),separation=float(sep),far_rms=float(rms),
                identified=bool(rms>=1e-8 and best not in (0,60) and sep>.005),loss_grid=values.tolist())


def training(controls):
    x,_,trunc = extract(range(1,17))
    fits = {}
    for j,g in enumerate((3,4,5)):
        fits[str(g)] = {name:optimum(x[:,:,j,0,k],x[:,:,j,1,k,20]) for k,name in enumerate(NAMES)}
    return dict(sha_code=sha(Path(__file__)),sha_inputs=sha(HERE/'INPUTS.sha256'),
                histories=list(range(1,17)),sources={h:draw(h).tolist() for h in range(1,33)},
                max_truncation=trunc,calibration=controls,fits=fits)


def intervals(b):
    labels = ['estimate','marginal95','simultaneous']
    q = .025/39
    return dict(zip(labels,[float(b[0]),np.quantile(b[1:],[.025,.975]).tolist(),
                            np.quantile(b[1:],[q,1-q]).tolist()]))


def score(train):
    assert train['sha_code']==sha(Path(__file__)) and train['sha_inputs']==sha(HERE/'INPUTS.sha256')
    curves,gaps,worst = extract(range(17,33))
    rng = np.random.Generator(np.random.PCG64([0x41524343,2]))
    samples = rng.integers(16,size=(20000,16))
    weights = np.vstack((np.ones(16),np.stack([np.bincount(r,minlength=16) for r in samples])))/16
    stream = io.StringIO()
    writer = csv.writer(stream,lineterminator='\n')
    writer.writerow(['history','root','g','process','tick','far','local_unity','local_separate','local_common',
                     'residual_unity','residual_separate','residual_common','gap_local','gap_far'])
    rows = {}
    for j,g in enumerate((3,4,5)):
        fit = train['fits'][str(g)]
        common = fit['heat']['index']
        d = {}
        for k,name in enumerate(NAMES):
            target = curves[:,:,j,1,k,20]
            local = curves[:,:,j,0,k]
            separate = fit[name]['index']
            denominator = weights@(target**2).mean(axis=(1,2))
            losses = []
            for index in (common,separate,20):
                square = (local[:,:,index]-target)**2
                losses.append(np.sqrt((weights@square.mean(axis=(1,2)))/denominator))
            d[name+'_common'] = intervals(losses[0])
            d[name+'_vs_separate'] = intervals(losses[0]-losses[1])
            d[name+'_vs_unity'] = intervals(losses[0]-losses[2])
            for i,h in enumerate(range(17,33)):
                for r in (0,1):
                    for t,tick in enumerate(T):
                        y = target[i,r,t]
                        yhat = local[i,r,[20,separate,common],t]
                        writer.writerow([h,r,g,name,tick,y,*yhat,*(yhat-y),*gaps[i,r,j]])
        lam = gaps[:,:,j]
        slow = []
        for name,rate in zip(NAMES,(lam,-np.log1p(-lam/2),np.sqrt(lam))):
            ratios = np.log(rate[:,:,1]/rate[:,:,0]).mean(axis=1)
            slow.append(np.exp(weights@ratios))
            d[name+'_slow'] = intervals(slow[-1])
        np.testing.assert_allclose(slow[2]**2,slow[0],rtol=1e-13)
        d['heat_minus_wave_slow'] = intervals(slow[0]-slow[2])
        assert len(d)==13
        rows[str(g)] = d
    return dict(training_sha=sha(HERE/'training.json'),max_truncation=worst,
                histories=list(range(17,33)),results=rows),stream.getvalue().encode()


def write(path,data):
    if path.exists():
        if path.read_bytes()!=data:
            raise RuntimeError(f'Different reproduction for {path.name}. Retain original.')
        return
    with path.with_suffix('.partial').open('xb') as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    os.link(f.name,path)
    os.unlink(f.name)


def main():
    if not __debug__ or resource.getrlimit(resource.RLIMIT_AS)[0]!=3145728*1024:
        raise RuntimeError('Assertions and ulimit -v 3145728 required')
    assert all(os.environ[k]=='1' for k in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'))
    subprocess.run(['sha256sum','-c','--quiet','INPUTS.sha256'],cwd=HERE,check=True)
    t = time.perf_counter()
    controls = references()
    action, = sys.argv[1:]
    if action=='train':
        write(HERE/'training.json',encode(training(controls)))
        print(sha(HERE/'training.json'))
    elif action=='score':
        subprocess.run(['sha256sum','-c','--quiet','FORECAST.sha256'],cwd=HERE,check=True)
        train = json.loads((HERE/'training.json').read_text())
        data,raw = score(train)
        write(HERE/'scores.json',encode(data))
        write(HERE/'predictions.csv',raw)
    else:
        raise ValueError('train or score required')
    print(action,time.perf_counter()-t)


if __name__=='__main__':
    main()
