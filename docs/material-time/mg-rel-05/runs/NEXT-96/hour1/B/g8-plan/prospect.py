"""Disposable g8 cost benchmark and conditional precision assessment. No scoring."""
from pathlib import Path
import math
import os
import resource
import sys
import time
import json
import numpy as np
from scipy.stats import norm,t
HERE=Path(__file__).resolve().parent
B=HERE.parent
sys.path[:0]=[str(B),str(B/'B3'),str(B/'variance')]
from evidence import digest,write,SNAP,receipt
from moments import growth,overlaps,law,load
from core import build,replay,load as control
from independent import check

NS=0x4e384250
M8=6**8


def pilot():
    if (HERE/'resources.json').exists():
        return json.loads((HERE/'resources.json').read_text())
    resource.setrlimit(resource.RLIMIT_CPU,(120,120))
    assert 0<resource.getrlimit(resource.RLIMIT_AS)[0]<=3*2**30
    assert all(os.environ[k]=='1' for k in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'))
    available=int(next(x.split()[1] for x in open('/proc/meminfo') if x.startswith('MemAvailable:')))
    assert available>=5*1024**2
    # A through-path gains one lead per expansion. Sum-of-square offsets
    # are bounded by that path length times squared total volume.
    steps=(M8-216)//5
    assert max((steps+1)*(2*M8)**2*2,M8**3)<2**63
    sizes=np.arange(216,M8,5,dtype=np.int32)
    times=[]
    checks=0
    with build() as lib,np.load(SNAP) as archive:
        disk=Path(lib._name).stat().st_size
        for h in (12,20):
            start=time.monotonic()
            cpu=time.process_time()
            rng=[np.random.default_rng([NS,h,0,s]) for s in range(4)]
            draws=(rng[0].integers(sizes,dtype=np.int32),*(gen.random(steps) for gen in rng[1:]))
            outputs=[]
            for r in (0,1):
                state=control(h,r,archive)
                births,levels=replay(lib,state,draws,(6,7,8))
                for g,row in enumerate(levels,6):
                    assert all(0<=row[i]<=6**g and 0<=row[i+1]<=(6**g)**3 for i in (0,2))
                outputs.append((births,levels))
            times.append(dict(history=h,seconds=time.monotonic()-start,cpu=time.process_time()-cpu))
            prefix=(6**7-216)//5
            for r,(births,levels) in enumerate(outputs):
                check(archive,h,r,tuple(d[:prefix] for d in draws),births[:prefix],levels[:2])
                checks+=4
    mem={l.split(':')[0]:int(l.split()[1]) for l in open('/proc/self/status')
         if l.startswith(('VmPeak','VmHWM'))}
    data=dict(available_ram_kib=available,linux_kib=mem,temporary_shared_object_bytes=disk,
              measured_components='Forward control and reverse g6,g7,g8 passes including g3 intake. Direct validation separate.',
              paired_times=times,prefix_checks=checks,threads=1,namespace=hex(NS),rows_retained=0)
    write(HERE/'resources.json',data)
    return data


def plan():
    assert digest(HERE/'PROTOCOL.md')=='b172c78a894c13f7e4e193374da2d085b322c7cb71ec31f26f73196f05b95932'
    assert digest(B/'variance/moments.json')=='4b7497c0a2fc5f721386f3215cbc9ea3fb112cc7452de240ecca6e113ab4687d'
    signs,_=load()
    timing=pilot()
    summaries=json.loads((B/'variance/moments.json').read_text())['summary']
    prior=json.loads((B/'B2/targets.json').read_text())['targets']
    pairs=json.loads((B/'B1/law-check.json').read_text())['pairs']
    p1,p2,p11=[growth(k,M8) for k in (1,2,11)]
    masks=signs.sum(axis=-1)
    h=np.abs(signs).sum(axis=-1)
    var=(masks**2*(p2-p1**2)+h*(p2-p1)).mean(axis=0)/32
    # Terminal indicator overlaps shared across roots give an upper covariance.
    joint=signs[:,0]*signs[:,1]
    upper=((p2-p1*p1)*masks[:,0]*masks[:,1]+(p2-p1)*(joint==1).sum(axis=1)
           -(p2-1)/2*(joint==-1).sum(axis=1)).mean()/32
    variances=[*var,(sum(var)+2*upper)/4]
    target={}
    for i,root in enumerate(('T','D','pooled')):
        initial=[v['delta'] for v in pairs if i==2 or v['root']==i]
        b=p1*np.mean([row['B'] for row in initial])
        z=p11*np.mean([row['Z'] for row in initial])
        u=(z-(2*M8+1)*b)/(2*M8*M8)
        target[root+'_B_over_M']=dict(expected=b/M8,sd_per_repeat=math.sqrt(variances[i])/M8,
            basis='upper bound' if i==2 else 'analytic')
        cv=max(math.sqrt(summaries[root]['empirical_U_full_repeat']['var'+str(g)])/
               abs(prior[f'{root}_g{g}_U']['expected']) for g in (6,7))
        target[root+'_U']=dict(expected=u,sd_per_repeat=cv*abs(u),basis='empirical proxy')
    grid=[]
    for k in (64,80,96,112,128,160,192,224,256,320,384,512):
        critical=t.ppf(1-.025/6,k-1)
        error=0.
        for cell in target.values():
            width=.05*abs(cell['expected'])*math.sqrt(k)/(1.25*cell['sd_per_repeat'])
            error+=min(1.,2*norm.sf(width-critical))
        grid.append(dict(K=k,approximate_lower_power=max(0.,1-error)))
        if error<=.10:
            break
    seconds=32*1.25*max(x['seconds'] for x in timing['paired_times'])
    cpu=32*1.25*max(x['cpu'] for x in timing['paired_times'])
    result=dict(targets=target,plan_grid=grid,underpowered=bool(grid[-1]['approximate_lower_power']<.90),
                wall_seconds_per_repeat=seconds,cpu_seconds_per_repeat=cpu,
                projected_wall_minutes=grid[-1]['K']*seconds/60,projected_cpu_minutes=grid[-1]['K']*cpu/60,
                decision='NOT_RELEASED',observed_g8_scores=None)
    out=HERE/'prospect.json'
    write(out,result)
    receipt('g8-plan',out,'prospect.py',[SNAP,HERE/'resources.json',HERE/'PROTOCOL.md',
             B/'B1/law-check.json',B/'B2/targets.json',B/'variance/moments.json',B/'variance/moments.py',
             B/'B3/core.py',B/'B3/tree.cpp',B/'B3/independent.py',B/'B3/continuations.csv',B/'B1/check.py'],
            dict(disposable_paired_starts=2,independent_prefix_checks=16,inference_repeats=0),
            'Independent g7 prefixes and signed integer bounds.',
            'Projected conditional resolution only. U variance proxy from g6 and g7.',
            'Projected timing excludes independent audit and I/O. No g8 inference.',
            'Only proceed under separate Q release and fresh namespace.',seeds=hex(NS))
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    plan()
