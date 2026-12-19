"""Recreate MG4 h121 using exact historical code in isolated output data."""
from pathlib import Path
import sys, json, time, math, hashlib
import numpy as np

OUT=Path(__file__).resolve().parent
HIST=Path('/home/ppotepa/git/labs/physics/STO-MGREL05-history/docs/material-time/mg-rel-04')
sys.path.insert(0,str(HIST))
import successor as s
import depth, depth_prefix
from collections import Counter

ORIGINAL=HIST/'data'
s.HERE=OUT
s.DATA=OUT/'data'
RUNS=[((50,25),root,121,branch) for root in (0,1) for branch in ('candidate','shuffle')]
REPORT=OUT/'recreation-progress.json'


def load(path):
    return json.loads(path.read_text())

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def compare(a,b,path='',errors=None):
    """Record exact inequality paths and absolute numeric discrepancy."""
    if errors is None: errors=[]
    if isinstance(a,dict) and isinstance(b,dict):
        for k in sorted(a.keys()|b.keys()):
            if k in ('seconds','numeric_continuation'): continue
            if k not in a or k not in b: errors.append(dict(path=f'{path}.{k}',left=a.get(k),right=b.get(k)))
            else: compare(a[k],b[k],f'{path}.{k}',errors)
    elif isinstance(a,list) and isinstance(b,list) and len(a)==len(b):
        for i,(x,y) in enumerate(zip(a,b)):compare(x,y,f'{path}[{i}]',errors)
    elif a!=b:
        err=dict(path=path,left=a,right=b)
        if isinstance(a,(int,float)) and isinstance(b,(int,float)) and not isinstance(a,bool) and not isinstance(b,bool):err['abs']=abs(a-b)
        errors.append(err)
    return errors

def report_json(path):
    relative=path.relative_to(s.DATA)
    old=ORIGINAL/relative
    left,right=load(old),load(path)
    errors=compare(left,right)
    numeric=[e for e in errors if 'abs' in e]
    nonnumeric=[e for e in errors if 'abs' not in e]
    record=dict(file=str(relative),historical_sha256=sha(old),recreated_sha256=sha(path),exact=not errors,
                errors=len(errors),nonnumeric_count=len(nonnumeric),max_abs=max((e['abs'] for e in numeric),default=0),
                discrepancies=errors)
    return record

def report_snapshot(path):
    relative=path.relative_to(s.DATA);old=ORIGINAL/relative
    if path.suffix=='.npy':
        equal=np.array_equal(np.load(old),np.load(path))
    else:
        with np.load(old) as a,np.load(path) as b:
            equal=set(a.files)==set(b.files) and all(np.array_equal(a[key],b[key]) for key in a.files)
    return dict(file=str(relative),historical_sha256=sha(old),recreated_sha256=sha(path),exact=equal)

def checkpoint(progress):
    s.run.atomic_json(REPORT,progress)


def main():
    progress=load(REPORT) if REPORT.exists() else dict(historical_commit='a274bdaf5e70f516a1e4d4f3ef10cc8326d8fc54',
        scope=[list(t) for t in RUNS],cheap=[],depth=[])
    cheap_done={row['name'] for row in progress['cheap']}
    depth_done={row['name'] for row in progress['depth']}
    for task in RUNS:
        directory=s.folder(*task);name=directory.name
        if name in cheap_done:continue
        t=time.monotonic()
        for g in (6,7):
            result=s.history(*task,g)
            print('regrowth',result,flush=True)
        files=[path for path in sorted(directory.iterdir()) if path.suffix in ('.json','.npy','.npz') and '-spectrum' not in path.name and '-modes' not in path.name]
        results=[report_json(p) if p.suffix=='.json' else report_snapshot(p) for p in files]
        progress['cheap'].append(dict(name=name,seconds=time.monotonic()-t,files=results,exact=all(row['exact'] for row in results)))
        checkpoint(progress)
        print('cheap comparison',name,len(results),sum(r['exact'] for r in results),flush=True)
    # Use the exact same historical continuation where historical checkpoint used it.
    # Original first-cell validation from MG4 is recreated with native original solver.
    for pair,root,rep,branch in RUNS:
        for g in (6,7):
            for tag,kind in [('base','spectrum'),('10','spectrum'),('random','spectrum'),('base','modes'),('10','modes')]:
                task=(pair,root,rep,branch,g,tag,kind)
                path=depth.result_path(task);name=str(path.relative_to(s.DATA))
                if name in depth_done:continue
                t=time.monotonic();old=load(ORIGINAL/path.relative_to(s.DATA))
                if kind=='spectrum' and 'numeric_continuation' in old['spectrum']:
                    result=depth_prefix.job(task)
                else:
                    result=depth.job(task)
                record=report_json(path)
                snapshots=[report_snapshot(path.with_suffix('.npz'))] if tag=='random' and path.with_suffix('.npz').exists() else []
                progress['depth'].append(dict(name=name,task=task,seconds=time.monotonic()-t,result=record,snapshots=snapshots))
                checkpoint(progress)
                print('depth comparison',name,record['exact'],record['errors'],record['max_abs'],flush=True)
    print('recreation done',len(progress['cheap']),len(progress['depth']),flush=True)

if __name__=='__main__':main()
