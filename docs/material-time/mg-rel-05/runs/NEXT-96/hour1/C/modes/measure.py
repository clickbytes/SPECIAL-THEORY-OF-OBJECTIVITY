"""ARC-C3. Hash-locked reuse of ARC-C2 trajectories. No new growth draws."""
from pathlib import Path
import hashlib
import json
import os
import resource
import subprocess
import sys
import time
import traceback
import numpy as np
from solver import RANKS,aligned_basis,spectrum

HERE = Path(__file__).resolve().parent
PREV = HERE.parent/'continuation'
sys.path.insert(0,str(PREV))
from execute import store,encode,hwm,streams,sha_array,sha,BASE,archived,expand


def check():
    if not __debug__ or resource.getrlimit(resource.RLIMIT_AS)[0]!=3145728*1024:
        raise RuntimeError('Assertions and ulimit -v 3145728 required')
    assert all(os.environ[k]=='1' for k in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'))
    for folder,name in [(HERE,'INPUTS'),(PREV,'INPUTS'),(PREV,'EVIDENCE')]:
        subprocess.run(['sha256sum','-c','--quiet',name+'.sha256'],cwd=folder,check=True)


def reconstruct(h,z):
    original = json.loads((PREV/f'records/h{h:02d}.json').read_text())['record']
    noise = streams(h)
    assert sha_array(noise[0])==original['slot_sha256']
    for r,rec in enumerate(original['records']):
        graphs,tags,births = expand(*archived(z,h,r,3),*noise)
        assert sha_array(births)==rec['births_sha256'] and sha_array(tags)==rec['tags_sha256']
        for k,arm in enumerate(('control','local_passive','far_passive')):
            assert sha_array(graphs[k])==rec['graph_sha256'][arm]
        np.testing.assert_array_equal(np.bincount(graphs[1].ravel()),np.bincount(graphs[2].ravel()))
        yield graphs[1:],rec


def measure(h,z):
    started = time.perf_counter()
    roots = []
    for graphs,rec in reconstruct(h,z):
        x,a = spectrum(graphs[0],37326)
        y,b = spectrum(graphs[1],37326)
        for arm,result in zip(('local_passive','far_passive'),(a,b)):
            gap = rec['arms'][arm]['shifts'][0][0]
            assert abs(result['values'][0]/gap-1)<1e-7
        overlaps = {}
        for k in RANKS:
            if a['overlap'][str(k)] is None or b['overlap'][str(k)] is None:
                overlaps[str(k)] = None
            else:
                overlaps[str(k)] = aligned_basis(x[:,:k],y[:,:k])
        roots.append(dict(local=a,far=b,spans=overlaps))
    return dict(h=h,roots=roots,hwm_kib=hwm(),seconds=time.perf_counter()-started,
                code=sha(Path(__file__)),inputs=sha(HERE/'INPUTS.sha256'))


def checkpoint(h,z):
    target = HERE/f'records/h{h:02d}.json'
    if target.with_suffix('.failed').exists():
        raise ValueError('Retain and review failed solve')
    if not target.exists():
        try:
            row = measure(h,z)
            store(target,encode(dict(data=row,sha256=hashlib.sha256(encode(row)).hexdigest())))
        except Exception:
            store(target.with_suffix('.failed'),traceback.format_exc().encode())
            raise
    envelope = json.loads(target.read_text())
    row = envelope['data']
    assert hashlib.sha256(encode(row)).hexdigest()==envelope['sha256']
    assert row['h']==h and len(row['roots'])==2
    assert row['code']==sha(Path(__file__)) and row['inputs']==sha(HERE/'INPUTS.sha256')
    return row


def intervals(x):
    q = .025/27
    return dict(estimate=float(x[0]),marginal95=np.quantile(x[1:],[.025,.975]).tolist(),
                simultaneous=np.quantile(x[1:],[q,1-q]).tolist())


def analyze(rows):
    assert [r['h'] for r in rows]==list(range(1,33))
    rng = np.random.default_rng([0x4e394346,0,8])
    indices = rng.integers(32,size=(20000,32))
    w = np.vstack((np.ones(32),np.stack([np.bincount(z,minlength=32) for z in indices])))/32
    ratios = np.array([[np.array(x['far']['values'][:8])/x['local']['values'][:8]
                        for x in row['roots']] for row in rows])
    assert ratios.shape==(32,2,8)
    rate = np.exp(w@np.log(ratios).mean(axis=1))
    out = {}
    for j in range(8):
        out['heat_'+str(j+1)] = intervals(rate[:,j])
        out['wave_'+str(j+1)] = intervals(np.sqrt(rate[:,j]))
        if j:
            out['relative_'+str(j+1)] = intervals(rate[:,j]/rate[:,0])
    missing = {}
    for k in RANKS:
        values = np.array([[x['spans'][str(k)] for x in row['roots']] for row in rows],dtype=float)
        idx = np.argwhere(~np.isfinite(values))
        missing[str(k)] = [[int(i+1),int(r)] for i,r in idx]
        if len(idx)==0:
            out['overlap_'+str(k)] = intervals(w@values.mean(axis=1))
    solves = [x[arm] for d in rows for x in d['roots'] for arm in ('local','far')]
    return dict(results=out,missing=missing,solves=len(solves),max_relative_shift=max(x['relative_delta'] for x in solves),
                max_relative_residual=max(np.max(np.array(x[e])/x[v]) for x in solves
                    for e,v in [('residuals','values'),('second_residuals','second')]),
                max_same_projector_error=max(abs(1-v) for x in solves for v in x['overlap'].values() if v is not None),
                total_s=sum(row['seconds'] for row in rows),peak_hwm_kib=max(row['hwm_kib'] for row in rows))


def main():
    check()
    (HERE/'records').mkdir(exist_ok=True)
    rows = []
    with np.load(BASE/'snapshots.npz',allow_pickle=False) as z:
        for h in range(1,33):
            rows.append(checkpoint(h,z))
            print(h,'complete',flush=True)
    result = analyze(rows)
    store(HERE/'summary.json',encode(result))
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
