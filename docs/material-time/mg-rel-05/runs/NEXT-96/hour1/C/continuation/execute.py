"""ARC-C2. One immutable checkpoint per pair of roots."""
import hashlib
import json
import os
from pathlib import Path
import resource
import subprocess
import tempfile
import time
import traceback
import numpy as np

from kernel import NS,ARMS,HERE,BASE,archived,expand,matrix,evaluate,gaps
from returns import sha,encode,references,draw

POOL = HERE/'records'
NAMES = ('heat','walk','wave')


def store(path,raw):
    if path.exists():
        if path.read_bytes()!=raw:
            raise RuntimeError('Different evidence: '+str(path))
        return
    with tempfile.NamedTemporaryFile(dir=path.parent,delete=False) as f:
        f.write(raw)
        f.flush()
        os.fsync(f.fileno())
    try:
        os.link(f.name,path)
    finally:
        os.unlink(f.name)


def sha_array(x):
    return hashlib.sha256(x.tobytes()).hexdigest()


def streams(h):
    def rng(s):
        return np.random.Generator(np.random.PCG64([NS,h,s]))
    bounds = np.arange(216,6**6,5,dtype=np.int32)
    assert len(bounds)==9288 and bounds[-1]==46651
    return (rng(0).integers(bounds,dtype=np.int32),*(rng(s).random(len(bounds)) for s in (1,2,3)))


def triplet(h,r,z,rows,draws,sources):
    started = time.perf_counter()
    for arm in ARMS:
        key = f'h{h}_r{r}_g3_{arm}_'
        for field in ('edges','tags'):
            assert sha_array(z[key+field])==rows[h,r,arm][field+'_sha256']
    edges,tags,births = expand(*archived(z,h,r,3),*draws)
    generated = time.perf_counter()
    assert edges.shape==(3,46656,2) and len(tags)==46656 and len(births)==9288
    degree = np.bincount(edges[0].ravel())
    assert len(degree)==37326 and min(degree)>0
    values = {}
    for graph,arm in zip(edges,ARMS,strict=True):
        np.testing.assert_array_equal(degree,np.bincount(graph.ravel()))
        assert np.all(graph[:,0]!=graph[:,1])
        if arm=='control':
            continue
        t0 = time.perf_counter()
        s = matrix(37326,graph)
        y,trunc = evaluate(s,sources)
        t1 = time.perf_counter()
        checks = gaps(s)
        t2 = time.perf_counter()
        values[arm] = dict(returns=y[:,20,:].tolist(),truncation=trunc,
                           shifts=checks,return_seconds=t1-t0,gap_seconds=t2-t1)
    return dict(root=r,graph_sha256={k:sha_array(e) for k,e in zip(ARMS,edges)},
                births_sha256=sha_array(births),tags_sha256=sha_array(tags),
                growth_s=generated-started,arms=values)


def hwm():
    return int(Path('/proc/self/status').read_text().split('VmHWM:')[1].split()[0])


def history(h,z,rows,sources):
    path = POOL/f'h{h:02d}.json'
    if path.with_suffix('.failed').exists():
        raise ValueError('Retain and examine failed record')
    draws = streams(h)
    header = dict(h=h,inputs=sha(HERE/'INPUTS.sha256'),code=sha(Path(__file__)),
                  entropy=[NS,h],slot_sha256=sha_array(draws[0]),sources=sources.tolist())
    if not path.exists():
        try:
            records = [triplet(h,r,z,rows,draws,sources) for r in (0,1)]
            data = dict(**header,records=records,hwm_kib=hwm())
            store(path,encode(dict(record=data,sha256=hashlib.sha256(encode(data)).hexdigest())))
        except Exception:
            store(path.with_suffix('.failed'),traceback.format_exc().encode())
            raise
    envelope = json.loads(path.read_text())
    data = envelope['record']
    assert hashlib.sha256(encode(data)).hexdigest()==envelope['sha256']
    assert all(data[k]==v for k,v in header.items())
    assert [r['root'] for r in data['records']]==[0,1]
    return data


def interval(x):
    q = .025/7
    return dict(estimate=float(x[0]),marginal95=np.quantile(x[1:],[.025,.975]).tolist(),
                simultaneous=np.quantile(x[1:],[q,1-q]).tolist())


def analyze(rows):
    assert [d['h'] for d in rows]==list(range(1,33))
    arrays = [[[r['arms'][a] for a in ARMS[1:]] for r in d['records']] for d in rows]
    response = np.array([[[a['returns'] for a in pair] for pair in both] for both in arrays])
    gap = np.array([[[a['shifts'][0][0] for a in pair] for pair in both] for both in arrays])
    assert response.shape==(32,2,2,3,4) and gap.shape==(32,2,2)
    assert np.isfinite(response).all() and np.all((gap>0)&(gap<2))
    rng = np.random.Generator(np.random.PCG64([NS,0,4]))
    idx = rng.integers(32,size=(20000,32))
    w = np.vstack((np.ones(32),np.stack([np.bincount(r,minlength=32) for r in idx])))/32
    out = {}
    rates = []
    for k,name in enumerate(NAMES):
        x,y = response[:,:,0,k],response[:,:,1,k]
        loss = np.sqrt((w@((x-y)**2).mean(axis=(1,2)))/(w@(y*y).mean(axis=(1,2))))
        out[name+'_loss'] = interval(loss)
        r = (gap,-np.log1p(-gap/2),np.sqrt(gap))[k]
        rate = np.exp(w@np.log(r[:,:,1]/r[:,:,0]).mean(axis=1))
        rates.append(rate)
        out[name+'_rate'] = interval(rate)
    out['heat_minus_wave_rate'] = interval(rates[0]-rates[2])
    np.testing.assert_allclose(rates[0],rates[2]**2,atol=1e-13,rtol=0)
    flat = [a for both in arrays for pair in both for a in pair]
    return dict(estimates=out,peak_hwm_kib=max(d['hwm_kib'] for d in rows),
                growth_s=sum(r['growth_s'] for d in rows for r in d['records']),
                returns_s=sum(a['return_seconds'] for a in flat),
                gaps_s=sum(a['gap_seconds'] for a in flat),
                max_truncation=max(a['truncation'] for a in flat),
                max_gap_disagreement=max(abs(a['shifts'][0][0]/a['shifts'][1][0]-1) for a in flat),
                max_relative_residual=max(x[1]/x[0] for a in flat for x in a['shifts']),
                max_overlap=max(x[2] for a in flat for x in a['shifts']))


def main():
    if not __debug__ or resource.getrlimit(resource.RLIMIT_AS)[0]!=3145728*1024:
        raise RuntimeError('Use Python assertions and ulimit -v 3145728')
    assert all(os.environ[k]=='1' for k in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'))
    subprocess.run(['sha256sum','-c','--quiet','INPUTS.sha256'],cwd=HERE,check=True)
    training = json.loads((HERE.parent/'archived/training.json').read_text())
    data = json.loads((BASE/'observations.json').read_text())
    rows = {(d['history'],d['root'],d['arm']):d for d in data if d['g']==3}
    assert len(rows)==320
    controls = references()
    assert training['fits']['5']['heat']['factor']==1
    POOL.mkdir(exist_ok=True)
    results = []
    with np.load(BASE/'snapshots.npz',allow_pickle=False) as z:
        for h in range(1,33):
            sources = np.array(training['sources'][str(h)])
            np.testing.assert_array_equal(sources,draw(h))
            results.append(history(h,z,rows,sources))
            print(h,'complete',flush=True)
    output = dict(protocol=sha(HERE/'PROTOCOL.md'),controls=controls,
                  histories=32,roots=2,graphs=128,**analyze(results))
    store(HERE/'summary.json',encode(output))
    print(json.dumps(output,indent=2))


if __name__=='__main__':
    main()
