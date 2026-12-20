"""Recompute the two-cohort results without importing the clock or its fit code."""
from pathlib import Path
import csv
import hashlib
import io
import json
import os
import resource
import sys
import numpy as np

HERE = Path(__file__).resolve().parent
A = HERE.parents[1]/'A/A4r2'
Q = HERE.parents[1]/'Q/replication-clock'
NAMES = ('heat','walk','wave')
COHORTS = ('uniform','original')
TICKS = (2,4,6,8)
NS = 0x4e394358


def digest(b):
    return hashlib.sha256(b).hexdigest()


def sha(path):
    return digest(path.read_bytes())


def save(path,raw):
    if path.exists():
        if path.read_bytes()!=raw:
            raise RuntimeError('Different evidence: '+path.name)
        return
    temp = path.with_suffix('.partial')
    with temp.open('xb') as f:
        f.write(raw)
        f.flush()
        os.fsync(f.fileno())
    os.link(temp,path)
    temp.unlink()


def load_history(h):
    path = A/'history'/f'h{h:03d}.json'
    envelope = json.loads(path.read_bytes())
    rec = envelope['record']
    assert digest(json.dumps(rec,sort_keys=True).encode())==envelope['sha256']
    assert rec['h']==h and rec['namespace']==0x4e394135
    assert rec['freeze_sha256']==sha(A/'FREEZE.sha256')
    assert rec['eligible'] and rec['errors']==[]
    return sha(path),rec


def load(ids,hashes):
    arrays,gaps = [],[]
    maximum = 0.
    assert {f'h{h:03d}.npz' for h in ids}==set(hashes)
    for h in ids:
        path = Q/'records'/f'h{h:03d}.npz'
        assert sha(path)==hashes[path.name]
        source,history = load_history(h)
        with np.load(path,allow_pickle=False) as rec:
            assert str(rec['source_digest'])==source
            values = rec['values']
            assert values.shape==(2,2,2,3,61,4)
            assert np.isfinite(values).all() and np.max(np.abs(values))<=1+1e-12
            assert np.min(values[:,:,:,:2])>=-1e-12
            assert 0<=rec['truncation']<=1e-10
            maximum = max(maximum,float(rec['truncation']))
            for c,n in enumerate((37326,174)):
                ids_source = np.random.Generator(np.random.PCG64([NS,h,c])).choice(n,8,replace=False)
                np.testing.assert_array_equal(rec['sources'][c],ids_source)
            g6 = {(r['root'],r['band']):r['gap'] for r in history['measurements'] if r['g']==6}
            ref = [[g6[r,arm] for arm in ('short','far')] for r in (0,1)]
            np.testing.assert_array_equal(rec['gaps'],ref)
            arrays.append(values)
            gaps.append(ref)
    return np.array(arrays),np.array(gaps),maximum


def fit(source,target):
    # Relative L2 norms over all root-history-tick entries.
    y = target.ravel()
    length = np.linalg.norm(y)
    rms = length/np.sqrt(y.size)
    losses = [np.linalg.norm(source[:,:,j].ravel()-y)/length for j in range(61)]
    best = min((i for i,v in enumerate(losses) if v<=min(losses)+1e-12),key=lambda i:(abs(i-20),i))
    sep = min(v for j,v in enumerate(losses) if abs(j-best)>=8)-losses[best]
    return dict(index=best,factor=(best+20)/40,identified=bool(rms>=1e-8 and 0<best<60 and sep>.005),
                far_rms=rms,separation=sep,loss_grid=losses)


def verify_train(train):
    assert train['histories']==list(range(1,33))
    assert train['code_sha256']==sha(Q/'clock.py')
    values,_,trunc = load(range(1,33),train['record_sha256'])
    factors = {}
    discrepancy = 0.
    for c,cohort in enumerate(COHORTS):
        for k,name in enumerate(NAMES):
            ours = fit(values[:,:,0,c,k],values[:,:,1,c,k,20])
            ref = train['fits'][cohort][name]
            for field in ('index','factor','identified'):
                assert ref[field]==ours[field]
            for field in ('far_rms','separation','loss_grid'):
                discrepancy = max(discrepancy,float(np.max(abs(np.subtract(ref[field],ours[field])))))
            factors[cohort+'_'+name] = dict(index=ours['index'],factor=ours['factor'],
                    identified=ours['identified'],separation=ours['separation'])
    assert discrepancy<1e-12
    return dict(n=len(values),factors=factors,max_train_difference=discrepancy,max_truncation=trunc)


def score(train,audit,saved):
    assert saved['histories']==96 and saved['training_sha256']==sha(Q/'training.json')
    assert set(train['record_sha256']).isdisjoint(saved['record_sha256'])
    assert set(train['record_sha256'].values()).isdisjoint(saved['record_sha256'].values())
    x,gaps,trunc = load(range(33,129),saved['record_sha256'])
    rng = np.random.Generator(np.random.PCG64([NS,0,9]))
    rows = np.vstack((np.arange(96),rng.choice(96,(20000,96),replace=True)))
    worst = 0.
    expected = {}
    checks = {}
    for c,cohort in enumerate(COHORTS):
        common = audit['factors'][cohort+'_heat']['index']
        for k,name in enumerate(NAMES):
            prefix = cohort+'_'+name
            own = audit['factors'][prefix]['index']
            y = x[:,:,1,c,k,20]
            denom = np.sum(y*y,axis=(1,2))[rows].sum(axis=1)
            assert denom.min()>0
            fit_indices = [common,own,20]
            predictions = [x[:,:,0,c,k,j] for j in fit_indices]
            losses = []
            for v in predictions:
                sse = np.sum((v-y)**2,axis=(1,2))
                losses.append(np.sqrt(sse[rows].sum(axis=1)/denom))
            for suffix,data in zip(('common','vs_separate','vs_unity'),
                                   (losses[0],losses[0]-losses[1],losses[0]-losses[2])):
                key = prefix+'_'+suffix
                ref = saved['scores'][key]
                actual = [data[0],*np.percentile(data[1:],[2.5,97.5,2.5/18,100-2.5/18])]
                observed = [ref['estimate'],*ref['marginal95'],*ref['simultaneous']]
                worst = max(worst,float(np.max(abs(np.subtract(observed,actual)))))
                checks[key] = dict(estimate=actual[0],marginal95=actual[1:3],simultaneous=actual[3:])
            for i,h in enumerate(range(33,129)):
                for r in (0,1):
                    for j,t in enumerate(TICKS):
                        expected[(h,r,cohort,name,t)] = [y[i,r,j]]+[v[i,r,j] for v in predictions]
    assert set(checks)==set(saved['scores']) and worst<1e-12
    buf = io.StringIO()
    out = csv.writer(buf,lineterminator='\n')
    out.writerow(['history','root','cohort','process','tick','common_minus_far','separate_minus_far','unity_minus_far'])
    total = len(expected)
    with (Q/'residuals.csv').open() as f:
        for record in csv.DictReader(f):
            key = (int(record['history']),int(record['root']),record['cohort'],record['process'],int(record['tick']))
            row = expected.pop(key)
            np.testing.assert_array_equal(row,[float(record[a]) for a in ('far','local_common','local_separate','local_unity')])
            out.writerow([*key,*(v-row[0] for v in row[1:])])
    assert not expected and total==4608
    slow = np.exp(np.mean(np.log(gaps[:,:,1])-np.log(gaps[:,:,0])))
    np.testing.assert_allclose([slow,np.sqrt(slow)],[saved['slow_heat_ratio'],saved['slow_wave_ratio']],rtol=0,atol=1e-12)
    save(HERE/'signed.csv',buf.getvalue().encode())
    return dict(n=96,max_truncation=trunc,verified_rows=total,max_score_difference=worst,
                slow_heat_ratio=slow,slow_wave_ratio=np.sqrt(slow),scores=checks)


def main():
    if not __debug__ or resource.getrlimit(resource.RLIMIT_AS)[0]!=3145728*1024:
        raise RuntimeError('Assertions and ulimit -v 3145728 required')
    assert all(os.environ[k]=='1' for k in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'))
    if sys.argv[1:] not in (['train'],['sealed-score']):
        raise ValueError('Use train, then sealed-score only after Q seal')
    train = json.loads((Q/'training.json').read_bytes())
    audit = verify_train(train)
    print(json.dumps(audit,indent=2))
    save(HERE/'train-check.json',(json.dumps(audit,indent=2,allow_nan=False)+'\n').encode())
    if sys.argv[1:] == ['sealed-score']:
        result = score(train,audit,json.loads((Q/'scores.json').read_bytes()))
        save(HERE/'score-check.json',(json.dumps(result,indent=2,allow_nan=False)+'\n').encode())
        print(result['max_score_difference'])


if __name__=='__main__':
    main()
