"""Fixed g8 receipt only. No queue or other campaigns are started."""
from pathlib import Path
from contextlib import contextmanager
import csv
import ctypes
import io
import hashlib
import json
import os
import resource
import subprocess
import sys
import tempfile
import time
import numpy as np
from score8 import HERE,B,K,NS,M,assess
sys.path.insert(0,str(B/'B3'))
from evidence import Q,MG,SNAP,write,receipt,digest
from core import build,load,replay

INPUTS=HERE/'INPUTS.sha256'
RELEASE=Q/'Q2-g8/memory-release.json'
APPROVAL=RELEASE.parent/'receipt.json'
TABLE=HERE/'continuations.csv'
WORK=HERE/'.partial'
COLUMNS='repeat history root B_short S_short B_long S_long slots_sha256 births_sha256'.split()


def verify():
    assert 0<resource.getrlimit(resource.RLIMIT_AS)[0]<=3*2**30
    assert all(os.environ[k]=='1' for k in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'))
    assert __debug__ and K==80
    for line in INPUTS.read_text().splitlines():
        sha,name=line.split('  ',1)
        assert digest(HERE/name)==sha,name
    q=json.loads(APPROVAL.read_text())
    assert q['status']=='ACCEPTED' and q['output_sha256']==digest(RELEASE)
    scope=json.loads(RELEASE.read_text())
    assert scope['manifest_sha256']==digest(INPUTS)
    assert scope['namespace']==hex(NS) and scope['K']==K
    assert int(next(x.split()[1] for x in open('/proc/meminfo') if x.startswith('MemAvailable:')))>5*1024**2
    return hashlib.sha256((digest(INPUTS)+digest(RELEASE)+digest(APPROVAL)).encode()).hexdigest()


@contextmanager
def verifier():
    with tempfile.TemporaryDirectory() as temp:
        path=Path(temp)/'direct.so'
        subprocess.run(['g++','-std=c++17','-O3','-fPIC','-shared',str(HERE/'direct.cpp'),'-o',str(path)],check=True)
        lib=ctypes.CDLL(str(path))
        i,u,l=[np.ctypeslib.ndpointer(dtype=t,flags='C_CONTIGUOUS') for t in (np.int32,np.uint8,np.int64)]
        lib.direct.argtypes=[ctypes.c_int,i,i,u,l]
        lib.direct.restype=None
        yield lib.direct


def one(k,lib,verify_graph,archive,states,sizes):
    rows=[]
    for h in range(1,33):
        rng=[np.random.default_rng([NS,h,k,s]) for s in range(4)]
        draws=(rng[0].integers(sizes,dtype=np.int32),*(gen.random(len(sizes)) for gen in rng[1:]))
        slots=draws[0]
        slotsha=hashlib.sha256(slots).hexdigest()
        for r in (0,1):
            births,scores=replay(lib,states[h,r],draws,(8,))
            assert slotsha==hashlib.sha256(slots).hexdigest()
            assert all(0<=scores[0,i]<=M and 0<=scores[0,i+1]<=M**3 for i in (0,2))
            if k in (0,K-1) and h in (12,20):
                for i,arm in enumerate(('local','far')):
                    graph=archive[f'h{h}_r{r}_g3_{arm}_passive_edges']
                    absolute=np.empty(2,dtype=np.int64)
                    verify_graph(len(slots),graph,slots,births,absolute)
                    assert np.array_equal(absolute,scores[0,2*i:2*i+2])
            rows.append([k,h,r,*scores[0].tolist(),slotsha,hashlib.sha256(births).hexdigest()])
    return rows


def checksum(stamp,k,rows):
    return hashlib.sha256(json.dumps([stamp,k,rows]).encode()).hexdigest()


def generate(stamp,start):
    WORK.mkdir(exist_ok=True)
    write(WORK/'stamp.json',dict(sha256=stamp))
    prior=0.
    sizes=np.arange(216,M,5,dtype=np.int32)
    merged=io.StringIO()
    out=csv.writer(merged,lineterminator='\n')
    out.writerow(COLUMNS)
    with build() as lib,verifier() as graph,np.load(SNAP) as archive:
        states={(h,r):load(h,r,archive) for h in range(1,33) for r in (0,1)}
        for k in range(K):
            path=WORK/f'{k}.json'
            if path.exists():
                item=json.loads(path.read_text())
                rows=item['rows']
                assert item['sha256']==checksum(stamp,k,rows)
                prior=max(prior,item['elapsed'])
            else:
                if prior+time.monotonic()-start>=1690:
                    print('Budget hold before repeat',k,flush=True)
                    return False
                rows=one(k,lib,graph,archive,states,sizes)
                elapsed=prior+time.monotonic()-start
                write(path,dict(rows=rows,sha256=checksum(stamp,k,rows),elapsed=elapsed))
                print('Repeat',k+1,'of',K,'elapsed',round(elapsed,1),flush=True)
            assert [(r[0],r[1],r[2]) for r in rows]==[(k,h,j) for h in range(1,33) for j in (0,1)]
            out.writerows(rows)
    temp=TABLE.with_suffix('.tmp')
    temp.write_text(merged.getvalue())
    temp.replace(TABLE)
    return True


def main():
    start=time.monotonic()
    stamp=verify()
    if not TABLE.exists() and not generate(stamp,start):
        return
    result=assess(TABLE)
    resources=HERE/'resources.json'
    if not resources.exists():
        write(resources,dict(seconds_in_final_invocation=time.monotonic()-start,threads=1,
            final_repeat_elapsed=json.loads((WORK/'79.json').read_text())['elapsed'],
            linux_kib={line.split(':')[0]:int(line.split()[1]) for line in open('/proc/self/status')
                       if line.startswith(('VmPeak','VmHWM'))}))
    receipt('g8',TABLE,'run.py',[INPUTS,RELEASE,APPROVAL,HERE/'statistics.json',resources],
            dict(repeats=K,original_histories=32,conditional_cells=6,rows=5120,direct_graph_checks=16),
            'First and last repeats at h12 and h20 both roots and arms checked by independent direct low-link DFS.',
            'Six simultaneous Student intervals with Holm two-sided tests and 20000 whole-repeat resamples.',
            'No additional g3 starts or spectral forecasts. No pooling with B3.',
            'Audit required.' if result['trigger_audit'] else 'Review at Q.',
            seeds=hex(NS))
    if WORK.is_dir():
        for name in ['stamp.json',*(f'{k}.json' for k in range(K))]:
            (WORK/name).unlink(missing_ok=True)
        WORK.rmdir()
    print(result)


if __name__=='__main__':
    main()
