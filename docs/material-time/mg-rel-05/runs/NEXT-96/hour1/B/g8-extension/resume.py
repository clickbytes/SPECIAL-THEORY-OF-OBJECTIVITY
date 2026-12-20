"""Approved time-only v2 amendment after the original automatic hold."""
import csv
from datetime import datetime
import inspect
import io
import json
from pathlib import Path
import re
import signal
import sys
import time
from zoneinfo import ZoneInfo
import numpy as np

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'g8'))
import run
from run import WORK,K,M,SNAP,COLUMNS,TABLE,build,verifier,load,one,write,checksum,digest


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
                if prior+time.monotonic()-start>=1890:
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
    q=run.Q/'Q2-g8-extra'
    approval=json.loads((q/'receipt.json').read_text())
    scope=q/'memory-release.json'
    assert approval['status']=='ACCEPTED' and approval['output_sha256']==digest(scope)
    release=json.loads(scope.read_text())
    assert release['wrapper_sha256']==digest(Path(__file__)) and release['cap_seconds']==1890
    assert digest(run.INPUTS)=='02810db25be2362e71c9791d878d96d0a8fb5ac86c61bc6ad1afc220d6f3892c'
    assert digest(Path(run.__file__))=='194c0adcc015a664d51f94d73ee6e72c4963e54f74b2971f0a38655e29e80662'
    before=inspect.getsource(run.generate)
    assert before.count('>=1690:')==1
    assert inspect.getsource(generate)==before.replace('>=1690:','>=1890:')
    stamp=run.verify()
    assert not TABLE.exists() and json.loads((WORK/'stamp.json').read_text())['sha256']==stamp
    ids=sorted(int(p.stem) for p in WORK.glob('[0-9]*.json'))
    n=len(ids)
    assert 0<n<K and ids==list(range(n))
    with (WORK/f'{n-1}.json').open('rb') as stream:
        stream.seek(-120,2)
        elapsed=float(re.search(rb'"elapsed": ([0-9.]+)',stream.read())[1])
    assert elapsed>=1690
    local=ZoneInfo('Europe/Warsaw')
    deadline=datetime(2026,12,20,20,58,tzinfo=local)
    remaining=min(1890-elapsed-(time.monotonic()-start),
                  (deadline-datetime.now(local)).total_seconds())
    estimate=(K-n)*elapsed/n+5
    permitted=estimate<remaining
    write(HERE/'execution.json',dict(completed=n,prior_elapsed=elapsed,estimate=estimate,
          remaining=remaining,admitted=permitted,release_sha256=digest(scope),
          wrapper_sha256=digest(Path(__file__)),invocation='python g8-extension/resume.py'))
    if not permitted:
        print('Time insufficient for the complete fixed plan. No scores computed.')
        return
    signal.setitimer(signal.ITIMER_REAL,remaining)
    run.generate=generate
    run.main()
    signal.setitimer(signal.ITIMER_REAL,0)


if __name__=='__main__':
    main()
