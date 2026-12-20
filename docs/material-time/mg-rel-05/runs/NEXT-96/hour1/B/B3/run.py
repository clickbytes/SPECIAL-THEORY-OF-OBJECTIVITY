"""Fixed release only. Atomic per-repeat checkpoints in an isolated local directory."""
import csv
import hashlib
import io
import json
import resource
import time
import numpy as np
from core import build, SNAP, HERE, streams, replay, load, MAIN
from evidence import B, Q, MG, digest, write, receipt
from independent import check
from score import score

COLUMNS = 'repeat history root g B_short S_short B_long S_long slots_sha256 untreated_births_sha256'.split()
TARGET = B/'B2/targets.json'
RELEASE = Q/'Q2/memory-release.json'
Q_RECEIPT = Q/'Q2/receipt.json'
B_RECEIPT = B/'B2/receipt.json'
OUTPUT = HERE/'continuations.csv'


def verify():
    q = json.loads(Q_RECEIPT.read_text())
    assert q['status']=='ACCEPTED' and q['output_sha256']==digest(RELEASE)
    approval = json.loads(RELEASE.read_text())
    assert approval['targets_sha256']==digest(TARGET) and approval['namespace']==hex(MAIN)
    b = json.loads(B_RECEIPT.read_text())
    assert b['output_sha256']==digest(TARGET)
    for k,v in b['input_hashes'].items():
        assert digest(MG/k)==v, k
    assert digest(SNAP)=='f21a5146bcc7d5abe7885703dc7fcbfdd66ea3fb7c4a11fbf042dc7ad3b725be'
    plan = json.loads(TARGET.read_text())
    assert plan['K']==128 and not plan['underpowered']
    assert plan['inference_streams']['namespace']==hex(MAIN)
    return plan['K']


def collect(lib,k,states,archive):
    records=[]
    for h in range(1,33):
        draws = streams(MAIN,h,k)
        slots_sha = hashlib.sha256(draws[0]).hexdigest()
        for root in (0,1):
            births,output = replay(lib,states[h,root],draws)
            assert slots_sha==hashlib.sha256(draws[0]).hexdigest()
            if k in (0,127) and h in (12,20):
                check(archive,h,root,draws,births,output)
            birth_sha = hashlib.sha256(births).hexdigest()
            for g,row in zip((6,7),output.tolist()):
                records.append([k,h,root,g,*row,slots_sha,birth_sha])
    return records


def main():
    start = time.monotonic()
    count = verify()
    files = [TARGET,RELEASE,Q_RECEIPT,B_RECEIPT,SNAP,B/'B1/check.py',
             *[HERE/f for f in ('core.py','tree.cpp','score.py','independent.py','run.py')]]
    # Refuse to combine checkpoints made under different input versions.
    stamp = hashlib.sha256(''.join(map(digest,files)).encode()).hexdigest()
    if not OUTPUT.exists():
        work = HERE/'.partial'
        work.mkdir(exist_ok=True)
        write(work/'stamp.json',dict(sha256=stamp))
        with build() as lib, np.load(SNAP) as archive:
            states = {(h,r):load(h,r,archive) for h in range(1,33) for r in (0,1)}
            for k in range(count):
                path = work/f'{k}.json'
                if path.exists():
                    kept = json.loads(path.read_text())
                    assert kept['sha256']==hashlib.sha256(json.dumps(kept['rows']).encode()).hexdigest()
                    continue
                rows = collect(lib,k,states,archive)
                write(path,dict(rows=rows,sha256=hashlib.sha256(json.dumps(rows).encode()).hexdigest()))
                if k==0 or (k+1)%8==0:
                    print('technical checkpoint',k+1,'of',count,'elapsed',round(time.monotonic()-start,1),flush=True)
        table=io.StringIO()
        out=csv.writer(table,lineterminator='\n')
        out.writerow(COLUMNS)
        for k in range(count):
            out.writerows(json.loads((work/f'{k}.json').read_text())['rows'])
        temp=OUTPUT.with_suffix('.tmp')
        temp.write_text(table.getvalue())
        temp.replace(OUTPUT)
        for name in ['stamp.json',*(f'{k}.json' for k in range(count))]:
            (work/name).unlink()
        work.rmdir()
    result=score(OUTPUT)
    resources=HERE/'resources-main.json'
    if not resources.exists():
        write(resources,dict(seconds=time.monotonic()-start,python_peak_rss_kib=resource.getrusage(0).ru_maxrss,
              table_bytes=OUTPUT.stat().st_size,scope='Single invocation including compile, checks and scoring',
              observed_memory=[s.strip() for s in open('/proc/self/status') if s.startswith(('VmPeak','VmHWM'))]))
    receipt('B3',OUTPUT,'run.py',[*files,HERE/'statistics.json',resources],
            dict(repeats=count,rows=16384,original_histories=32,common_streams=8192,
                 independently_regrown_streams=8,independent_graph_checks=32,conditional_cells=12),
            'History 12 and 20, both roots, first and last repeat. Independent untreated replay plus forward sparse low-link B,S for short and long at g6 and g7.',
            'Bonferroni Student and 20000 whole-repeat bootstrap. Holm over 12 cells.',
            'Fixed REC05 g3 histories. No predictions for gaps or extrapolation to new histories.',
            'Audit required before handoff' if result['trigger_audit'] else 'Review at Q5.',
            seeds='0x4e394249 as in accepted B2 v1')


if __name__=='__main__':
    main()
