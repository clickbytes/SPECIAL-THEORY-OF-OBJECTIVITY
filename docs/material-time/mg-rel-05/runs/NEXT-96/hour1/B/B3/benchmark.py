"""Archived end-to-end checks followed by a disposable variance-only pilot."""
import csv
import json
import resource
import time
import numpy as np
from core import build, SNAP, HERE, streams, replay, estimates, load, PILOT
from evidence import TRANS, write

K = 8


def archived(lib):
    with (TRANS/'rec05-levels.csv').open() as stream:
        published = {(int(r['history']),int(r['root']),int(r['g']),r['arm']):r for r in csv.DictReader(stream)
                     if r['arm'].endswith('_passive')}
    states = {}
    with np.load(SNAP) as archive:
        for h in range(1,33):
            draws = tuple(np.random.default_rng([0x52564335,h,s]).random(1555)[43:] for s in (1,2,3))
            for root in (0,1):
                state = load(h,root,archive)
                states[h,root] = state
                k = f'h{h}_r{root}_g5_'
                slots = archive[k+'control_slots'][43:]
                births,levels = replay(lib,state,(slots,*draws),gens=(3,4,5))
                for arm in ('control','local_passive','far_passive'):
                    assert np.array_equal(births,archive[k+arm+'_births'][43:])
                    assert np.array_equal(slots,archive[k+arm+'_slots'][43:])
                for g,row in zip((3,4,5),levels):
                    for j,arm in enumerate(('local_passive','far_passive')):
                        old = published.pop((h,root,g,arm))
                        assert row[2*j]==round(float(old['bridge_fraction'])*6**g)
                        assert row[2*j+1]==round(float(old['unavoidable'])*2*6**(2*g))
    assert not published
    return states


def main():
    with build() as lib:
        states = archived(lib)
        print('All 384 archived graph counts and 192 streams agree.',flush=True)
        scores = np.empty((K,32,2,2,4),dtype=np.int64)
        start = time.monotonic()
        for k in range(K):
            for h in range(1,33):
                draws = streams(PILOT,h,k)
                for root in (0,1):
                    _,scores[k,h-1,root] = replay(lib,states[h,root],draws)
        elapsed = time.monotonic()-start
    # Conditional variation estimated per history, without between-history variation.
    x = estimates(scores)
    all_stats = np.concatenate((x,x.mean(axis=2,keepdims=True)),axis=2)
    centered = (all_stats-all_stats.mean(axis=0)).reshape(K*32,12)
    covariance = centered.T@centered/(32**2*(K-1))
    write(HERE/'pilot.json',dict(namespace=hex(PILOT),replicates=K,
         order='root T,D,pooled then g6,g7 then B/M,U',covariance=covariance.tolist(),
         archived_graphs=384,common_trajectories=192))
    resource_use = dict(seconds=elapsed,peak_rss_kib=resource.getrusage(0).ru_maxrss,
                        seconds_per_complete_repeat=elapsed/K,blas_threads=1)
    if not (HERE/'resources.json').exists():
        write(HERE/'resources.json',resource_use)
    print(resource_use)
    print('one-replicate conditional SD',np.sqrt(covariance.diagonal()))


if __name__=='__main__':
    main()
