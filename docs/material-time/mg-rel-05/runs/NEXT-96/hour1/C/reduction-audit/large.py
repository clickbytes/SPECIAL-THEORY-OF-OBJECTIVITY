"""Recount archived assisted endpoints, and sample independent unnormalized inverse solves."""
import csv
import hashlib
import json
from pathlib import Path
import tempfile
import sys
import resource
import os
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu

from small import Q,Reducer,HERE
from execute import streams
from kernel import BASE
sys.path.insert(0,str(HERE.parents[1]/'B/B3'))
import core
from verify import replay


def inverse(edges):
    # Generalized inverse iteration with deflation. Energy from edge differences.
    n = int(edges.max())+1
    i,j = edges.T
    adjacency = sparse.csr_matrix((np.ones(len(i)),(i,j)),shape=(n,n))
    adjacency = adjacency + adjacency.T
    degree = adjacency.getnnz(axis=1).astype(float)
    root = np.sqrt(degree)[:,None]
    lap = sparse.diags(degree)-adjacency
    factor = splu((lap+1e-8*sparse.diags(degree)).tocsc(),permc_spec='MMD_AT_PLUS_A')
    x = np.cos((np.arange(n)[:,None]+.37)*np.sqrt(np.arange(1,7))[None,:])
    for step in range(1,101):
        x -= (degree@x)/degree.sum()
        v = np.linalg.qr(x*root,mode='reduced')[0]/root
        dv = v[i]-v[j]
        vals,rot = np.linalg.eigh(dv.T@dv)
        z = v@rot[:,0]
        energy = np.sum((z[i]-z[j])**2)/np.dot(z*z,degree)
        residual = np.linalg.norm((lap@z-energy*degree*z)/root[:,0])
        if residual/energy<1e-8:
            return dict(gap=float(energy),relative_residual=float(residual/energy),iterations=step,
                        next_ritz=float(vals[1]),constant_overlap=float(abs(z@degree)/np.sqrt(degree.sum())))
        x = factor.solve(degree[:,None]*v)
    raise RuntimeError('No convergence')


def sha(x):
    return hashlib.sha256(x.tobytes()).hexdigest()


def summarize(rows):
    elapsed = {}
    for g in (6,7):
        relevant = [row for row in rows if row['g']==g]
        one = np.array([r['reference_seconds'] for r in relevant])
        two = np.array([r['long_double']['seconds'] for r in relevant])
        three = np.array([r['assisted']['seconds'] for r in relevant])
        # Each pair of arms shares one triplet construction.
        growth = np.array([r['growth_seconds'] for r in relevant])/2
        elapsed[g] = dict(n=len(one),medians=[float(np.median(v)) for v in (one,two,three)],
                          median_paired_speed=float(np.median(one/three)),
                          range_paired_speed=[float(min(one/three)),float(max(one/three))],
                          total_ratio=float(one.sum()/three.sum()),
                          total_ratio_with_growth=float((one+growth).sum()/(three+growth).sum()),
                          assisted_faster=int(np.sum(one>three)))
    return elapsed


def main():
    if not __debug__ or resource.getrlimit(resource.RLIMIT_AS)[0]!=3145728*1024:
        raise RuntimeError('Assertions and ulimit -v 3145728 required')
    assert all(os.environ[k]=='1' for k in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'))
    data = json.loads((Q/'assisted-result.json').read_text())
    rows = data['rows']
    assert not data['failures'] and len(rows)==20
    expected = {(g,h,r,a) for g,hs in ((6,(1,12,20)),(7,(12,20))) for h in hs
                for r in (0,1) for a in ('local_passive','far_passive')}
    assert expected=={(r['g'],r['h'],r['root'],r['arm']) for r in rows}
    with (Q.parents[1]/'B/B3/continuations.csv').open() as f:
        hashes = {(int(r['history']),int(r['root'])):r for r in csv.DictReader(f)
                  if r['repeat']=='0' and r['g']=='7'}
    recounted = []
    with tempfile.TemporaryDirectory() as tmp,core.build() as lib,np.load(BASE/'snapshots.npz',allow_pickle=False) as archive:
        hi = Reducer(Q/'elimination.cpp',tmp)
        for row in rows:
            g,h,r,arm = (row[k] for k in ('g','h','root','arm'))
            key = f'h{h}_r{r}_g3_'
            draws = streams(h) if g==6 else core.streams(core.MAIN,h,0)
            births = np.empty(len(draws[0]),np.uint8)
            lib.control(len(births),archive[key+'control_edges'],archive[key+'control_tags'],*draws,births)
            if g==6:
                original = json.loads((HERE.parent/f'continuation/records/h{h:02d}.json').read_text())['record']
                assert sha(draws[0])==original['slot_sha256']
                assert sha(births)==original['records'][r]['births_sha256']
            else:
                assert sha(draws[0])==hashes[h,r]['slots_sha256']
                assert sha(births)==hashes[h,r]['untreated_births_sha256']
            old = archive[key+arm+'_edges']
            slots = np.r_[np.zeros(43,np.int32),draws[0]]
            bits = np.r_[np.zeros(43,np.uint8),births]
            sample = dict(g=g,h=h,r=r,arm=arm)
            if (g,h,r) in ((6,1,0),(7,12,0)):
                graph = replay(old,draws[0],births)
                if g==6:
                    assert sha(graph)==original['records'][r]['graph_sha256'][arm]
                sample['independent'] = inverse(graph)
                sample['relative_delta'] = abs(sample['independent']['gap']/row['reference']-1)
                assert sample['relative_delta']<1e-7
            for name in ('assisted','long_double'):
                info = row[name]
                lo,up = info['lower'],info['upper']
                assert 0<lo<row['reference']<up and (up-lo)/lo<=1e-7
                assert info['gap']==(lo+up)/2
                if 'independent' in sample:
                    assert lo<sample['independent']['gap']<up
                c,p = hi.count(slots,bits,43,old,lo)
                d,q = hi.count(slots,bits,43,old,up)
                assert c==1 and d is not None and d>=2
                sample[name] = dict(lower_count=c,upper_count=d,pivots=[p,q],
                                    reference_error=abs(info['gap']/row['reference']-1),
                                    relative_width=(up-lo)/lo)
            recounted.append(sample)
    print(json.dumps(dict(timing=summarize(rows),checks=recounted,
                          max_hwm_kib=int(Path('/proc/self/status').read_text().split('VmHWM:')[1].split()[0])),indent=2))


if __name__=='__main__':
    main()
