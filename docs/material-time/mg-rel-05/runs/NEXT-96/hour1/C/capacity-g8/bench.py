"""One fixed synthetic C2 trace. Never build the g8 graph or access campaign inputs."""
import csv
import hashlib
import io
import json
import os
from pathlib import Path
import resource
import subprocess
import sys
import tempfile
import time
import traceback
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'reduction-audit'))
from small import Q,Reducer
from guard import GuardedReducer,checked
from pivot import BlockReducer
from large import inverse
from assisted import assisted

SEED = [0x4e393643,0x48314332]
LABELS = ('original','v2','v3','assisted-v2','assisted-v3')
FACTORIES = dict(original=Reducer,v2=GuardedReducer,v3=BlockReducer)


def digest(x):
    return hashlib.sha256(x).hexdigest()


def clock():
    return time.perf_counter(),time.process_time()


def elapsed(start):
    now = clock()
    return dict(wall=now[0]-start[0],cpu=now[1]-start[1])


def trace(g):
    count = (6**g-1)//5
    slots = (np.random.default_rng(SEED+[0]).random(count)*(5*np.arange(count)+1)).astype('<i4')
    births = np.random.default_rng(SEED+[1]).integers(0,2,size=count,dtype=np.uint8)
    return slots,births


def graph(slots,births):
    assert len(slots)==len(births)<=55987
    edges = np.empty((1+5*len(slots),2),dtype='<i4')
    edges[0] = [0,1]
    motifs = np.array([[[0,2],[2,1],[2,3],[3,4],[4,5],[5,3]],
                       [[0,2],[2,3],[3,5],[2,4],[4,5],[5,1]]])
    for t,(slot,y) in enumerate(zip(slots,births,strict=True)):
        start = 2+4*t
        vertices = np.array([*edges[slot],*range(start,start+4)])
        edges[slot] = edges[5*t]
        edges[5*t:5*t+6] = vertices[motifs[y]]
    return edges


def reference(slots,births):
    with (HERE.parent/'C2/costs.csv').open() as f:
        previous = next(row for row in csv.DictReader(f) if row['g']=='7')
    started = clock()
    edges = graph(slots,births)
    buffer = io.BytesIO()
    np.save(buffer,edges)
    assert digest(buffer.getvalue())==previous['edge_npy_sha256']
    built = elapsed(started)
    started = clock()
    result = inverse(edges)
    solve = elapsed(started)
    prior = [float(previous[f'gap{i}']) for i in (1,2)]
    error = max(abs(result['gap']/v-1) for v in prior)
    assert error<1e-7
    return dict(edge_sha256=previous['edge_npy_sha256'],build=built,solve=solve,prior=prior,
                prior_error=error,**result)


def build(factory,path,base):
    path.mkdir()
    return factory(base,path)


def monitor(engine,counts,key):
    original = engine.count
    info = dict(calls=0,ambiguous=0,held=[],min_accepted_pivot=None)
    counts[key] = info
    if hasattr(engine,'guard_reasons'):
        info['guard_reasons'] = engine.guard_reasons
    def counted(s,b,c,e,t):
        count,pivot = original(s,b,c,e,t)
        info['calls'] += 1
        if count is None:
            info['ambiguous'] += 1
            info['held'].append(dict(threshold=t,pivot=pivot))
        else:
            info['min_accepted_pivot'] = min(pivot,info['min_accepted_pivot'] or 1.)
        return count,pivot
    engine.count = counted


def run(g,label,row):
    start = clock()
    slots,births = trace(g)
    if g==8:
        for x,y in zip((slots,births),trace(7)):
            np.testing.assert_array_equal(x[:len(y)],y)
    edges = graph(slots[:43],births[:43])
    row.update(trace=elapsed(start),events=len(slots),slots_sha256=digest(slots.tobytes()),
               births_sha256=digest(births.tobytes()),prefix_sha256=digest(edges.tobytes()),
               input_bytes=slots.nbytes+births.nbytes+edges.nbytes)
    if label=='reference':
        assert g==7
        row.update(reference(slots,births))
        return
    primary = label.removeprefix('assisted-')
    alternate = 'v2' if primary=='v3' else 'v3'
    with tempfile.TemporaryDirectory() as tmp:
        started = clock()
        base = Q/'elimination.cpp'
        work = Path(tmp)
        solver = build(FACTORIES[primary],work/'main',base)
        other = build(FACTORIES[alternate],work/'other',base)
        if label.startswith('assisted'):
            source = work/'double.cpp'
            source.write_text(base.read_text().replace('long double','double').replace('1.0L','1.0'))
            fast = build(Reducer,work/'fast',source)
        row['monitors'] = {}
        monitor(solver,row['monitors'],primary)
        monitor(other,row['monitors'],alternate)
        if label.startswith('assisted'):
            monitor(fast,row['monitors'],'double')
        row.update(compile=elapsed(started),libraries_bytes=sum(p.stat().st_size for p in work.glob('*/*.so')))
        started = clock()
        s,b,e = checked(slots,births,43,edges,.5)
        if label.startswith('assisted'):
            result = assisted(solver,fast,s,b,e)
        else:
            result = solver.gap(s,b,43,e)
        row.update(solve=elapsed(started),result=result)
        lo,up = result['lower'],result['upper']
        assert 0<lo<up and (up-lo)/lo<=1e-7 and result['gap']==(lo+up)/2
        started = clock()
        row['checks'] = {}
        for role,engine in ((primary,solver),(alternate,other)):
            p,a = engine.count(s,b,43,e,lo)
            q,c = engine.count(s,b,43,e,up)
            row['checks'][role] = dict(lower=p,upper=q,pivots=[a,c])
            assert p==1 and q is not None and q>=2
        row['verify'] = elapsed(started)


def worker(g,label):
    start = clock()
    row = dict(g=g,label=label,status='PASS')
    try:
        run(g,label,row)
    except Exception:
        row.update(status='BLOCKED',error=traceback.format_exc())
    proc = Path('/proc/self/status').read_text()
    row.update(hwm_kib=int(proc.split('VmHWM:')[1].split()[0]),
               peak_vm_kib=int(proc.split('VmPeak:')[1].split()[0]),total=elapsed(start))
    print(json.dumps(row,allow_nan=False))


def summarize(rows):
    report = {}
    prefix = {r['prefix_sha256'] for r in rows if 'prefix_sha256' in r}
    assert len(prefix)==1
    for g in (7,8):
        items = [r for r in rows if r['g']==g and r['label']!='reference']
        assert [r['label'] for r in items]==list(LABELS)
        for key in ('slots_sha256','births_sha256'):
            assert len({r[key] for r in items if key in r})<=1
        if any(r['status']!='PASS' for r in items):
            report[g] = dict(status='BLOCKED')
            continue
        lo = max(r['result']['lower'] for r in items)
        hi = min(r['result']['upper'] for r in items)
        gaps = [r['result']['gap'] for r in items]
        out = dict(lower=lo,upper=hi,overlap=lo<hi,spread=max(gaps)/min(gaps)-1)
        if g==7 and rows[0]['status']=='PASS':
            ref = rows[0]['gap']
            out.update(reference=ref,inside=lo<ref<hi,max_error=max(abs(v/ref-1) for v in gaps))
        status = 'NUMERICAL_AGREEMENT_ONLY' if g==8 else 'REFERENCE_CHECKED'
        if not lo<hi or (g==7 and not out.get('inside')):
            status = 'BLOCKED'
        report[g] = dict(status=status,**out)
    return report


def main():
    if not __debug__ or resource.getrlimit(resource.RLIMIT_AS)[0]!=3145728*1024:
        raise RuntimeError('Assertions and ulimit -v 3145728 required')
    assert all(os.environ[k]=='1' for k in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'))
    if len(sys.argv)>1:
        _,g,label = sys.argv
        assert int(g) in (7,8) and label in LABELS+('reference',)
        worker(int(g),label)
        return
    rows = []
    for g,label in [(7,'reference')]+[(g,k) for g in (7,8) for k in LABELS]:
        start = time.perf_counter()
        job = subprocess.run([sys.executable,str(Path(__file__).resolve()),str(g),label],
                             text=True,capture_output=True)
        if job.returncode:
            row = dict(g=g,label=label,status='BLOCKED',error=job.stderr,code=job.returncode)
        else:
            row = json.loads(job.stdout)
        row.update(process_wall_s=time.perf_counter()-start)
        print(g,label,row['status'],row.get('solve'),file=sys.stderr,flush=True)
        rows.append(row)
    result = dict(protocol=digest((HERE/'PROTOCOL.md').read_bytes()),
                  code=digest(Path(__file__).read_bytes()),summary=summarize(rows),runs=rows)
    print(json.dumps(result,indent=2,allow_nan=False))


if __name__=='__main__':
    main()
