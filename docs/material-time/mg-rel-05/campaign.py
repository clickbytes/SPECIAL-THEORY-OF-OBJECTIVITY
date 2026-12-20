"""MG5 frozen task ledger, validation, execution, resume, audit and reporting."""
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
import argparse
import hashlib
import json
import os
import resource
import fcntl
import time

import mechanisms as m
import runner

HERE=Path(__file__).resolve().parent
PLAN=HERE/'tasks.jsonl'
STATE=HERE/'state'
RUNTIME_FILES=('campaign.py','mechanisms.py','runner.py','diagnostics.py','scaling.py',
               'PROTOCOL.md','models.json','seeds.json')
REQUIRED_SOURCE_FILES=(
    'docs/material-time/mg-rel-04/SOURCE-MANIFEST.sha256',
    'docs/material-time/mg-rel-04/successor.py',
    'docs/material-time/mg-rel-03/run.py',
    'docs/material-time/mg-rel-03/trap_audit.py',
    'docs/material-time/mg-next/MG2-01/run.py',
    'docs/material-time/mg-next/MG2-01/analyze.py',
    'docs/material-time/relational_growth_grammar.py',
    'docs/material-time/grammar_spectral.py',
    'docs/material-time/grammar_transport.py',
    'docs/material-time/mg-rel-04/depth.py',
    'docs/material-time/mg-rel-04/depth_prefix.py',
    'docs/material-time/mg-rel-04/depth_audit.py',
)


def atomic(path,value):
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_suffix(path.suffix+'.tmp')
    tmp.write_text(json.dumps(value,indent=2,allow_nan=False)+'\n')
    tmp.replace(path)


def sha(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()


def grammar(task):
    if task.grammar=='TD':return m.TD
    value=json.loads((HERE/'models.json').read_text())['grammars'][task.grammar]
    return m.Grammar(task.grammar,tuple(map(tuple,value['T'])),tuple(map(tuple,value['D'])))


def make_plan():
    rows={}; seeds=json.loads((HERE/'seeds.json').read_text())
    histories=seeds['pilot']['histories']; models=json.loads((HERE/'models.json').read_text())
    def growth(experiment,history,root,q,a,b,kernel,gmax=6,match=None,grammar='TD',metrics='cheap'):
        t=m.Task(family=50,history=history,root=root,q=q,a=a,b=b,kernel=kernel,match_kernel=match,grammar=grammar)
        id='grow:'+t.key
        if id in rows:
            row=rows[id];row['gmax']=max(row['gmax'],gmax)
            if metrics=='cheap':row['metrics']='cheap'
            if experiment not in row['experiments']:row['experiments'].append(experiment)
        else:
            rows[id]=dict(id=id,kind='growth',experiments=[experiment],task=t.as_dict(),gmax=gmax,metrics=metrics,dependencies=['grow:'+t.source.key] if match else [])
        return id
    def depth(id,task,g,tag,kind):
        key=f'depth:{task.key}:g{g}:{tag}:{kind}'
        rows[key]=dict(id=key,kind='depth',experiments=['E1'],task=task.as_dict(),generation=g,tag=tag,diagnostic=kind,dependencies=[id])
    def probe(id,task,g,tag):
        key=f'probe:{task.key}:g{g}:{tag}'
        rows[key]=dict(id=key,kind='probe',experiments=['E5','E6','E7'],task=task.as_dict(),generation=g,tag=tag,dependencies=[id])
    # E1 complete eight pilot blocks. Pure T/D references share the history IDs.
    for h in histories:
        for r,k in [(0,'pure_t'),(1,'pure_d')]:
            id=growth('E1',h,r,50,25,25,k,7)
            task=m.Task(**rows[id]['task'])
            for g in (6,7):
                for tag in (('base',) if k=='pure_t' else ('base','10','random')):depth(id,task,g,tag,'spectrum')
                for tag in (('base',) if k=='pure_t' else ('base','10')):depth(id,task,g,tag,'modes')
        for r in (0,1):
            for k,match in [('candidate',None),('balanced',None),('identity',None),('shuffle','candidate')]:
                id=growth('E1',h,r,50,25,25,k,7,match)
                task=m.Task(**rows[id]['task'])
                for g in (6,7):
                    for tag in ('base','10','random'):depth(id,task,g,tag,'spectrum')
                    for tag in ('base','10'):depth(id,task,g,tag,'modes')
    # E2 pilot evaluates all asymmetric gate ratios and absorbing controls.
    for h in histories:
        for r in (0,1):
            for a,b in models['E2']['ab_pairs_pct']:
                for k,match in [('candidate',None),('balanced',None),('identity',None),('shuffle','candidate')]:
                    growth('E2',h,r,50,a,b,k,6,match)
            for k in ('plus','minus','zero'):
                growth('E3',h,r,50,25,25,k,7)
                for control in ('shuffle','age_shuffle'):growth('E3',h,r,50,25,25,control,7,k)
    # E4 all 125 cells and both roots, four branches per history, no selection.
    pairs=sorted(set((q,e) for q in range(0,101,10) for e in range(0,101,10))|{tuple(p) for p in models['E4']['extra_pairs_pct']})
    for h in histories:
        for q,e in pairs:
            for r in (0,1):
                for k,match in [('candidate',None),('balanced',None),('identity',None),('shuffle','candidate')]:
                    growth('E4',h,r,q,e,e,k,6,match)
    # E5 pilot on both training grammar pairs. C explicitly held out.
    for h in histories:
        for gr in ('TD','B'):
            for r in (0,1):
                for k,match in [('candidate',None),('balanced',None),('identity',None),('shuffle','candidate')]:
                    id=growth('E5',h,r,50,25,25,k,7,match,gr)
                    task=m.Task(**rows[id]['task'])
                    for g in (3,4,5,6,7):
                        for tag in ('base','10'):probe(id,task,g,tag)
    # Non-standard schedule and initial-condition tasks are a second explicit
    # release, blocked until the independently tested generator is available.
    # Final samples are released only after the pilot power calculation.
    return list(rows.values())


def load_plan():
    return [json.loads(line) for line in PLAN.read_text().splitlines() if line.strip()]


def load_jsonl(path):
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def validate_release(path, rows):
    """Verify a coordinator-owned pilot release and its complete task union."""
    manifest=json.loads(path.read_text())
    if manifest.get('version')!=1 or manifest.get('stage')!='pilot':
        raise ValueError('only version 1 pilot release manifests are admitted')
    def checked_file(item, base=HERE):
        rel=Path(item['path'])
        target=(base/rel).resolve()
        if HERE.resolve() not in target.parents:
            raise ValueError(f'release path escapes MG5: {rel}')
        if not target.is_file() or sha(target)!=item['sha256']:
            raise ValueError(f'release hash mismatch: {rel}')
        return target
    ledgers=manifest.get('ledger_files',[])
    if len(ledgers)<2 or ledgers[0].get('path')!='tasks.jsonl' or ledgers[0].get('sha256')!='aca6f9acd4a9feafdcea9ebe8d82260dc10b698a6f5d649ebc384b038f3022ed':
        raise ValueError('original frozen task ledger hash is not pinned')
    union=[]
    for item in ledgers:
        union.extend(load_jsonl(checked_file(item)))
    inputs=manifest.get('inputs',[]); sources=manifest.get('source_files',[])
    if not inputs or not sources: raise ValueError('release must pin scientific inputs and source files')
    if not {'models.json','seeds.json'} <= {Path(x['path']).name for x in inputs}:
        raise ValueError('release must pin models.json and seeds.json')
    for item in inputs: checked_file(item)
    repo_root=HERE.parents[2].resolve()
    declared_sources={str(Path(item['path'])) for item in sources}
    missing_sources=set(REQUIRED_SOURCE_FILES)-declared_sources
    if missing_sources: raise ValueError(f'release omits required source dependencies: {sorted(missing_sources)}')
    for item in sources:
        rel=Path(item['path']); target=(repo_root/rel).resolve()
        if repo_root not in target.parents: raise ValueError(f'source path escapes repository: {rel}')
        if not target.is_file() or sha(target)!=item['sha256']:
            raise ValueError(f'source hash mismatch: {rel}')
    if manifest.get('code_sha256')!=code_hash(): raise ValueError('release code hash mismatch')
    from graphlib import TopologicalSorter
    original=load_jsonl(checked_file(ledgers[0]))
    if original!=load_plan(): raise ValueError('original ledger row serialization changed')
    ids=[r['id'] for r in union]
    if len(ids)!=len(set(ids)): raise ValueError('duplicate task IDs across frozen ledgers')
    known=set(ids)
    if any(not set(r.get('dependencies',[]))<=known for r in union): raise ValueError('unknown task dependency')
    list(TopologicalSorter({r['id']:r.get('dependencies',[]) for r in union}).static_order())
    for row in union:
        task=m.Task(**row['task'])
        if task.family!=50 or not 201<=task.history<=208 or task.grammar=='C':
            raise ValueError(f'non-pilot or blind task rejected: {row["id"]}')
        if row['kind'] not in ('growth','depth','probe'): raise ValueError(f'unknown task kind {row["kind"]}')
        if row['kind']=='growth': canonical='grow:'+task.key
        elif row['kind']=='depth': canonical=f'depth:{task.key}:g{row["generation"]}:{row["tag"]}:{row["diagnostic"]}'
        else: canonical=f'probe:{task.key}:g{row["generation"]}:{row["tag"]}'
        if row['id']!=canonical: raise ValueError(f'noncanonical task ID: {row["id"]}')
    return union,manifest


def state_path(row):return STATE/(hashlib.sha256(row['id'].encode()).hexdigest()+'.json')


def state(row, revision=None):
    path=state_path(row)
    if not path.exists():return dict(status='PENDING')
    try:
        value=json.loads(path.read_text())
    except (OSError,ValueError):return dict(status='CORRUPT')
    if not isinstance(value,dict) or value.get('id')!=row['id'] or value.get('task')!=row:
        return dict(status='CORRUPT')
    if value.get('status') not in ('COMPUTED','FAILED','BLOCKED','UNVERIFIED_MODES','CORRUPT','STALE'):
        return dict(status='CORRUPT')
    if value.get('status')=='COMPUTED' and value.get('code_sha256')!=(revision or code_hash()):
        return dict(status='STALE',reason='code hash mismatch')
    if value.get('status')=='COMPUTED':
        try: current=artifact_manifest(row)
        except Exception as exc:return dict(status='CORRUPT',reason='output validation failed: '+repr(exc))
        if value.get('output_manifest')!=current:
            return dict(status='STALE',reason='output hash mismatch')
    return value


def code_hash():
    files=[HERE/name for name in RUNTIME_FILES]
    missing=[p.name for p in files if not p.is_file()]
    if missing: raise FileNotFoundError(f'missing frozen runtime inputs: {missing}')
    return hashlib.sha256(''.join(f'{p.name}:{sha(p)}\n' for p in files).encode()).hexdigest()


def check_output(row):
    task=m.Task(**row['task'])
    if row['kind']=='growth':return runner.complete(task,row['gmax'],row['metrics'])
    if row['kind']=='depth':
        import diagnostics
        return diagnostics.depth_path(task,row['generation'],row['tag'],row['diagnostic']).exists()
    if row['kind']=='probe':
        import scaling
        return scaling.result_path(task,row['generation'],row['tag']).exists()
    raise ValueError(row['kind'])


def output_paths(row):
    task=m.Task(**row['task'])
    if row['kind']=='growth':
        paths=list(runner.expected_paths(task,row['gmax'],row['metrics']))
        folder=runner.task_folder(task)
        for generation in range(3,row['gmax']+1):
            paths.extend([folder/f"sequence-g{generation}.npy",folder/f"sequence-g{generation}.json"])
            if row['metrics']=='cheap':
                for tag in ('base','10'):
                    paths.append(folder/f"g{generation}-{tag}.meta-v1.json")
                    sidecar=folder/f"g{generation}-{tag}.meta-v1.npz"
                    if sidecar.exists():paths.append(sidecar)
        if row['metrics']=='cheap':
            paths.extend(p.with_name(p.stem+'-trap.json') for p in paths if p.stem.endswith(('-base','-10')) and int(p.stem.split('-')[0][1:])>=6)
            paths.extend(p.with_suffix('.npz') for p in list(paths) if p.suffix=='.json' and p.with_suffix('.npz').is_file())
        return paths
    if row['kind']=='depth':
        import diagnostics
        path=diagnostics.depth_path(task,row['generation'],row['tag'],row['diagnostic'])
        return [path]+([path.with_suffix('.npz')] if path.with_suffix('.npz').exists() else [])
    if row['kind']=='probe':
        import scaling
        return [scaling.result_path(task,row['generation'],row['tag'])]
    raise ValueError(row['kind'])


def artifact_manifest(row):
    paths=output_paths(row)
    if not paths or any(not p.is_file() for p in paths):
        raise FileNotFoundError(f"Incomplete output set for {row['id']}")
    return [dict(path=str(p.relative_to(HERE)),size=p.stat().st_size,sha256=sha(p)) for p in sorted(set(paths))]


def run_one(row,revision):
    task=m.Task(**row['task']);start=time.monotonic()
    from contextlib import redirect_stdout,redirect_stderr
    log=HERE/'logs'/(hashlib.sha256(row['id'].encode()).hexdigest()+'.log');log.parent.mkdir(exist_ok=True)
    try:
        with log.open('a') as f,redirect_stdout(f),redirect_stderr(f):
            if row['kind']=='growth':out=runner.run_task(task,row['gmax'],row['metrics'],grammar(task))
            elif row['kind']=='depth':
                import diagnostics
                out=diagnostics.run_depth_cell(task,row['generation'],row['tag'],row['diagnostic'])
            elif row['kind']=='probe':
                import scaling
                out=scaling.job(task,row['generation'],row['tag'])
            else:raise ValueError(row['kind'])
        assert check_output(row)
        status=out.get('status','COMPUTED')
        result=dict(status=status,output=out)
        if status=='COMPUTED':result['output_manifest']=artifact_manifest(row)
    except Exception as exc:
        import traceback
        with log.open('a') as f:f.write(traceback.format_exc())
        result=dict(status='FAILED',error=repr(exc))
    result.update(id=row['id'],task=row,code_sha256=revision,seconds=time.monotonic()-start,maxrss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,log=str(log.relative_to(HERE)))
    atomic(state_path(row),result)
    return result


def eligible(rows,experiment,kind,revision=None):
    known={r['id']:state(r,revision)['status'] for r in rows}
    return [r for r in rows if (not experiment or experiment in r['experiments']) and (not kind or kind==r['kind']) and known[r['id']] not in ('COMPUTED','BLOCKED','UNVERIFIED_MODES') and all(known[d]=='COMPUTED' for d in r['dependencies'])]


def persist_dependency_blocks(rows,revision=None):
    """Record terminal prerequisite failures on children, with exact causes."""
    by_id={r['id']:r for r in rows};changed=0
    for row in rows:
        if state(row,revision)['status'] in ('COMPUTED','BLOCKED','UNVERIFIED_MODES'):continue
        failures=[dict(id=d,status=state(by_id[d],revision)['status']) for d in row['dependencies']
                  if state(by_id[d],revision)['status'] in ('FAILED','BLOCKED','UNVERIFIED_MODES')]
        # A probe depends on one exact cheap tag/generation. A BLOCKED cheap
        # result blocks only that probe, never the history's other outputs.
        if row['kind']=='probe':
            task=m.Task(**row['task']); cheap=runner.cheap_path(task,row['generation'],row['tag'])
            value=runner.load_row(cheap)
            if value is not None and value.get('status')=='BLOCKED':
                failures.append(dict(id=str(cheap.relative_to(HERE)),status='BLOCKED'))
        if failures:
            record=dict(id=row['id'],task=row,status='BLOCKED',reason='terminal non-COMPUTED prerequisite',dependencies=failures,code_sha256=code_hash())
            atomic(state_path(row),record);changed+=1
    return changed


def schedule(rows,workers,budget,experiment,kind):
    deadline=time.monotonic()+budget;revision=code_hash();attempted=set()
    with ProcessPoolExecutor(max_workers=workers) as pool:
        active={}
        while True:
            persist_dependency_blocks(rows,revision)
            if time.monotonic()<deadline:
                pending=[r for r in eligible(rows,experiment,kind,revision) if r['id'] not in attempted]
                for row in pending[:workers-len(active)]:
                    attempted.add(row['id']);active[pool.submit(run_one,row,revision)]=row
            if not active:break
            f=next(as_completed(active));active.pop(f)
            try:r=f.result();print(json.dumps({k:r.get(k) for k in ('id','status','seconds','maxrss_kib','error')},allow_nan=False),flush=True)
            except Exception as exc:print(repr(exc),flush=True)
    print('admission closed; active jobs drained',flush=True)


def report(rows):
    counts=Counter(state(r)['status'] for r in rows)
    by={e:dict(Counter(state(r)['status'] for r in rows if e in r['experiments'])) for e in ('E1','E2','E3','E4','E5','E6','E7')}
    return dict(pilot_tasks=len(rows),counts=dict(counts),by_experiment=by,confirm='NOT_RELEASED',blind='NOT_RELEASED',plan_sha256=sha(PLAN))


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('stage',choices=['plan','validate','run','status','resume','audit','report']);p.add_argument('--workers',type=int,default=3);p.add_argument('--budget',type=float,default=540);p.add_argument('--experiment');p.add_argument('--kind',choices=['growth','depth','probe']);p.add_argument('--release-manifest',type=Path);a=p.parse_args()
    if a.stage=='plan':
        rows=make_plan();content=''.join(json.dumps(r,sort_keys=True)+'\n' for r in rows)
        if PLAN.exists():assert PLAN.read_text()==content,'Frozen task plan differs'
        else:PLAN.write_text(content)
        print(json.dumps(report(rows),indent=2));return
    rows=load_plan();ids={r['id'] for r in rows};assert len(ids)==len(rows) and all(set(r['dependencies'])<=ids for r in rows)
    if a.release_manifest is not None and a.stage in ('status','audit','report','validate'):
        rows,release=validate_release(a.release_manifest,rows)
    if a.stage in ('run','resume'):
        if not 1<=a.workers<=3:raise ValueError('New campaign starts with at most three workers')
        if a.release_manifest is None:raise RuntimeError('run requires coordinator pilot release manifest')
        rows,release=validate_release(a.release_manifest,rows)
        lock=HERE/'campaign.scheduler.lock'
        with lock.open('w') as f:
            try: fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB)
            except BlockingIOError as exc: raise RuntimeError('another campaign scheduler owns the writer lock') from exc
            schedule(rows,a.workers,a.budget,a.experiment,a.kind)
    elif a.stage=='audit':
        errors=[];n=0
        for row in rows:
            current=state(row)
            if current['status']=='COMPUTED':
                try:assert check_output(row);n+=1
                except Exception as exc:errors.append(dict(id=row['id'],error=repr(exc)))
            elif current['status'] in ('STALE','CORRUPT'):
                errors.append(dict(id=row['id'],status=current['status'],reason=current.get('reason')))
        atomic(HERE/'campaign-audit.json',dict(checked=n,errors=errors));assert not errors,errors
    elif a.stage=='validate':
        from graphlib import TopologicalSorter
        list(TopologicalSorter({r['id']:r['dependencies'] for r in rows}).static_order())
        for r in rows:m.Task(**r['task'])
    summary=report(rows);print(json.dumps(summary,indent=2));
    if a.stage=='report':atomic(HERE/'campaign-status.json',summary)

if __name__=='__main__':main()
