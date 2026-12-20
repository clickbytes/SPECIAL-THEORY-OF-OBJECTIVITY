"""Frozen six-cell audit of signed conditional genealogy differences."""
import csv
import hashlib
import io
import json
import math
import os
import resource
import time
import numpy as np
from scipy.stats import t
from genealogy import HERE,B,M,INFERENCE,inputs,sample,normalized,exact_sd
from evidence import digest,receipt,write,Q
from validate9 import explicit

K=96
TABLE=HERE/'continuations.csv'
MANIFEST=HERE/'INPUTS.sha256'
RELEASE=Q/'Q2-g9-canonical/memory-release.json'
APPROVAL=RELEASE.parent/'receipt.json'
WORK=HERE/'.partial'


def verify():
    resource.setrlimit(resource.RLIMIT_CPU,(120,120))
    assert 0<resource.getrlimit(resource.RLIMIT_AS)[0]<=3*2**30
    assert all(os.environ[k]=='1' for k in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'))
    assert __debug__
    for source in (HERE/'PILOT.sha256',MANIFEST):
        for line in source.read_text().splitlines():
            sha,name=line.split('  ',1)
            assert digest(HERE/name)==sha,name
    approved=json.loads(APPROVAL.read_text())
    assert approved['status']=='ACCEPTED' and approved['output_sha256']==digest(RELEASE)
    scope=json.loads(RELEASE.read_text())
    assert scope['manifest_sha256']==digest(MANIFEST)
    assert scope['namespace']==hex(INFERENCE) and scope['K']==K
    return hashlib.sha256((digest(MANIFEST)+digest(RELEASE)+digest(APPROVAL)).encode()).hexdigest()


def generate(stamp,states):
    WORK.mkdir(exist_ok=True)
    write(WORK/'stamp.json',dict(sha256=stamp))
    table=io.StringIO()
    out=csv.writer(table,lineterminator='\n')
    out.writerow(['repeat','history','root','delta_B','delta_S'])
    for k in range(K):
        path=WORK/f'{k}.json'
        if path.exists():
            keep=json.loads(path.read_text())
            rows=keep['rows']
            assert keep['checksum']==hashlib.sha256(json.dumps([stamp,k,rows]).encode()).hexdigest()
        else:
            rows=[]
            for h in range(1,33):
                for r in (0,1):
                    state=states[h,r]
                    d=sample(state,INFERENCE,h,k,r)
                    if h in (12,20) and k in (0,K-1):
                        assert d==explicit(state,h,k,r)
                    rows.append([k,h,r,*d])
            write(path,dict(rows=rows,checksum=hashlib.sha256(json.dumps([stamp,k,rows]).encode()).hexdigest()))
        assert [(a,b,c) for a,b,c,*_ in rows]==[(k,h,r) for h in range(1,33) for r in (0,1)]
        out.writerows(rows)
        if (k+1)%16==0:
            print('Checkpoint',k+1,flush=True)
    temp=TABLE.with_suffix('.tmp')
    temp.write_text(table.getvalue())
    temp.replace(TABLE)


def percentile(x,stream):
    rng=np.random.default_rng([INFERENCE,0,stream])
    boot=np.vstack([x[rng.integers(len(x),size=(1000,len(x)))].mean(axis=1) for _ in range(20)])
    return np.quantile(boot,[.025/6,1-.025/6],axis=0).T


def forecasts():
    pairs=json.loads((B/'B1/law-check.json').read_text())['pairs']
    before=np.array([[p['delta']['B'],p['delta']['S']] for p in pairs],float)
    # Evolve B,S directly by small 2x2 triangular operators shared across starts.
    a,b,c=1.,0.,1.
    for m in range(216,M,5):
        a,b,c=(1+1/m)*a,(1+11/m)*b+10*a,(1+11/m)*c
    return normalized((before@np.array([[a,b],[0,c]])).reshape(1,32,2,2))[0]


def score(states,plan):
    raw=np.full((K,32,2,2),None,dtype=object)
    with TABLE.open() as stream:
        for record in csv.DictReader(stream):
            k,h,r,b,s=[int(v) for v in record.values()]
            assert 0<=k<K and 1<=h<=32 and r in (0,1)
            assert raw[k,h-1,r,0] is None
            raw[k,h-1,r]=[b,s]
    assert all(isinstance(z,int) for z in raw.flat)
    x=normalized(raw).mean(axis=1)
    original=forecasts()
    targets=np.array(plan['targets'])
    np.testing.assert_allclose(original.mean(axis=0),targets,rtol=1e-10,atol=0.)
    mu=x.mean(axis=0)
    err=mu-targets
    sd=x.std(axis=0,ddof=1)
    se=sd/math.sqrt(K)
    assert (se>0).all()
    width=t.isf(.025/6,K-1)*se
    p=2*t.sf(abs(err/se),K-1)
    holm=np.empty(6)
    idx=np.argsort(p)
    holm[idx]=np.minimum(1,np.maximum.accumulate(p[idx]*np.arange(6,0,-1)))
    ci=percentile(x,0)
    old=percentile(original,1)
    margins=.05*abs(targets)
    inside=abs(err)+width<margins
    outside=abs(err)-width>margins
    result=dict(g=9,archived_histories=32,repeats=K,root_coupling='independent canonical genealogies',
        trigger_audit=bool(np.any(holm<=.05)),minimum_holm=float(min(holm)),
        maximum_fractional_error=float(max(abs(err/targets))),
        maximum_fractional_endpoint=float(max((abs(err)+width)/abs(targets))),
        precision='supported' if inside.all() else 'contradicted' if outside.any() else 'unresolved',
        empirical_repeat_bridge_sd=sd[::2].tolist(),exact_repeat_bridge_sd=exact_sd(states).tolist(),cells={})
    for i,name in enumerate(plan['order']):
        result['cells'][name]=dict(prediction=targets[i],margin=margins[i],estimate=mu[i],
            error=err[i],se=se[i],raw_p=p[i],holm_p=holm[i],
            student_mean_ci=[mu[i]-width[i],mu[i]+width[i]],
            bootstrap_mean_ci=ci[i].tolist(),original_history_ci=old[i].tolist(),
            position='inside' if inside[i] else 'outside' if outside[i] else 'unresolved')
    write(HERE/'statistics.json',result)
    return result


def main():
    start=time.monotonic()
    stamp=verify()
    plan=json.loads((HERE/'sizing.json').read_text())
    assert plan['K']==K and not plan['underpowered']
    states=inputs()
    before=time.monotonic()
    if not TABLE.exists():
        generate(stamp,states)
    after=time.monotonic()
    result=score(states,plan)
    resources=HERE/'resources-main.json'
    if not resources.exists():
        write(resources,dict(seconds=time.monotonic()-start,generation_seconds=after-before,threads=1,
            linux_kib={line.split(':')[0]:int(line.split()[1]) for line in open('/proc/self/status')
                       if line.startswith(('VmPeak','VmHWM'))}))
    receipt('canonical',TABLE,'run9.py',[MANIFEST,RELEASE,APPROVAL,HERE/'statistics.json',resources],
            dict(repeats=K,original_histories=32,conditional_cells=6,rows=6144,explicit_offset_checks=8),
            'First and last repeats at h12 and h20 both roots checked by explicit offset summation. Independent B,S recurrence.',
            'Six simultaneous Student intervals with Holm tests and 20000 whole-repeat resamples.',
            'Conditional marginal contrasts only. No absolute levels or shared root covariance.',
            'Audit required.' if result['trigger_audit'] else 'Review at Q.',
            seeds=hex(INFERENCE))
    if WORK.is_dir():
        for name in ['stamp.json',*(f'{k}.json' for k in range(K))]:
            (WORK/name).unlink(missing_ok=True)
        WORK.rmdir()
    print(result)


if __name__=='__main__':
    main()
