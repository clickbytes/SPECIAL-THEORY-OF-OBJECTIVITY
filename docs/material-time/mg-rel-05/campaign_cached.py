"""Operational cached-state scheduler proposal (outside frozen runtime hash).

This module preserves campaign task IDs, state paths, release validation, and
the unchanged campaign.run_one worker. It is not the native scheduler until a
numbered operational amendment is accepted.
"""
from __future__ import annotations

from concurrent.futures import ProcessPoolExecutor, as_completed
from collections import Counter
from pathlib import Path
import argparse
import fcntl
import json
import math
import os
import time

import campaign
import mechanisms as m
import runner


TERMINAL=('COMPUTED','BLOCKED','UNVERIFIED_MODES')
FATAL_DEPENDENCY=('FAILED','BLOCKED','UNVERIFIED_MODES')
DEPTH_WORKER_LIMIT=6
OTHER_WORKER_LIMIT=3
SYSTEM_MEMORY_RESERVE=5*1024**3
PER_WORKER_MEMORY_BUDGET=768*1024**2
SYSTEM_CPU_RESERVE=4


def resource_snapshot():
    """Return host headroom, including unrelated and historical workers."""
    available=None
    for line in Path('/proc/meminfo').read_text().splitlines():
        if line.startswith('MemAvailable:'):
            available=int(line.split()[1])*1024
            break
    if available is None:
        raise RuntimeError('MemAvailable is unavailable; refusing resource-scaled dispatch')
    try:load1=float(Path('/proc/loadavg').read_text().split()[0])
    except (OSError,ValueError,IndexError) as exc:
        raise RuntimeError('one-minute load average is unavailable; refusing resource-scaled dispatch') from exc
    cpus=os.cpu_count()
    if not cpus:raise RuntimeError('logical CPU count is unavailable; refusing resource-scaled dispatch')
    return dict(mem_available_bytes=available,load1=load1,logical_cpus=cpus)


def resource_worker_limit(requested,kind,snapshot):
    """Apply 5 GiB RAM and 4 CPU reserves before each dispatch wave.

    The 768 MiB per-task budget is three times the measured ~250 MiB RSS.
    MemAvailable and load average include current unrelated/historical load.
    Depth can use six workers; all other kinds remain capped at three.
    """
    ceiling=DEPTH_WORKER_LIMIT if kind=='depth' else OTHER_WORKER_LIMIT
    if requested<1 or requested>ceiling:
        raise ValueError(f'{kind} worker request must be between 1 and {ceiling}')
    ram=max(0,(int(snapshot['mem_available_bytes'])-SYSTEM_MEMORY_RESERVE)//PER_WORKER_MEMORY_BUDGET)
    cpu=max(0,math.floor(int(snapshot['logical_cpus'])-float(snapshot['load1'])-SYSTEM_CPU_RESERVE))
    return min(requested,ceiling,ram,cpu)


class StateCache:
    """One verified status map, refreshed only on completion and final audit."""
    def __init__(self, rows, revision, *, initial=None):
        self.rows=list(rows);self.by_id={r['id']:r for r in self.rows};self.revision=revision
        if len(self.by_id)!=len(self.rows):raise ValueError('duplicate task IDs')
        self.children={r['id']:[] for r in self.rows}
        for r in self.rows:
            for dep in r.get('dependencies',[]):self.children[dep].append(r)
        self.states={}
        if initial is None:
            self.full_audit('restart')
        else:
            if set(initial)!=set(self.by_id):raise ValueError('initial state map must cover exact task union')
            self.states={k:dict(v) for k,v in initial.items()}

    def full_audit(self, reason):
        self.states={row['id']:campaign.state(row,self.revision) for row in self.rows}
        self.last_full_audit=dict(reason=reason,checked=len(self.rows),counts=dict(Counter(x['status'] for x in self.states.values())))
        return self.last_full_audit

    def refresh(self,row):
        value=campaign.state(row,self.revision)
        self.states[row['id']]=value
        return value

    def state(self,row):return self.states[row['id']]

    def revalidate_for_dispatch(self,row):
        """Recheck only this row and direct prerequisites immediately pre-submit."""
        targets=[row]+[self.by_id[d] for d in row.get('dependencies',[])]
        changed=False
        for target in targets:
            previous=self.states[target['id']]
            current=campaign.state(target,self.revision)
            self.states[target['id']]=current
            changed=changed or current!=previous
        if changed:return False
        return (self.state(row)['status'] not in TERMINAL
                and all(self.states[d]['status']=='COMPUTED' for d in row.get('dependencies',[]))
                and self._cheap_probe_failure(row) is None)

    def recover_children(self,parent):
        """Reopen only dependency-blocked children after successful retry.

        The previous BLOCKED state is archived next to the canonical state
        path before the canonical state is removed back to PENDING.
        """
        recovered=[]
        for child in self.children[parent['id']]:
            old=self.state(child)
            if old['status']!='BLOCKED' or old.get('reason')!='terminal non-COMPUTED prerequisite':continue
            if not all(self.states[d]['status']=='COMPUTED' for d in child.get('dependencies',[])):continue
            if self._cheap_probe_failure(child) is not None:continue
            archive=campaign.state_path(child).with_suffix('.json.recovery.json')
            # Preserve every prior dependency-failure detail and original state.
            if archive.exists():
                archive=archive.with_name(archive.stem+f'-{int(time.time_ns())}.json')
            campaign.atomic(archive,old)
            path=campaign.state_path(child)
            if path.exists():path.unlink()
            self.states[child['id']]={'status':'PENDING','reason':'prerequisites recomputed; prior BLOCKED state archived'}
            recovered.append(child['id'])
        return recovered

    def _cheap_probe_failure(self,row):
        if row.get('kind')!='probe':return None
        task=m.Task(**row['task']);path=runner.cheap_path(task,row['generation'],row['tag'])
        value=runner.load_row(path)
        if value is not None and value.get('status')=='BLOCKED':
            return dict(id=str(path.relative_to(campaign.HERE)),status='BLOCKED')
        return None

    def persist_dependency_blocks(self):
        changed=0
        for row in self.rows:
            if self.state(row)['status'] in TERMINAL:continue
            failures=[dict(id=dep,status=self.states[dep]['status']) for dep in row.get('dependencies',[])
                      if self.states[dep]['status'] in FATAL_DEPENDENCY]
            probe_failure=(self._cheap_probe_failure(row) if row.get('kind')=='probe'
                           and all(self.states[d]['status']=='COMPUTED' for d in row.get('dependencies',[])) else None)
            if probe_failure:failures.append(probe_failure)
            if failures:
                value=dict(id=row['id'],task=row,status='BLOCKED',reason='terminal non-COMPUTED prerequisite',
                           dependencies=failures,code_sha256=self.revision)
                campaign.atomic(campaign.state_path(row),value)
                self.states[row['id']]=value;changed+=1
        return changed

    def eligible(self,experiment=None,kind=None):
        return [r for r in self.rows
                if (not experiment or experiment in r.get('experiments',[]))
                and (not kind or kind==r.get('kind'))
                and self.state(r)['status'] not in TERMINAL
                and all(self.states[d]['status']=='COMPUTED' for d in r.get('dependencies',[]))
                and self._cheap_probe_failure(r) is None]


def load_released_rows(release_manifest):
    rows=campaign.load_plan()
    return campaign.validate_release(release_manifest,rows)


def schedule(rows,workers,budget,experiment,kind,revision,*,pool_factory=ProcessPoolExecutor,emit=print,
             resource_provider=resource_snapshot):
    """Cached dispatch; complete state audit at restart and drained return."""
    ceiling=DEPTH_WORKER_LIMIT if kind=='depth' else OTHER_WORKER_LIMIT
    if not 1<=workers<=ceiling:raise ValueError(f'{kind} worker request must be in [1, {ceiling}]')
    cache=StateCache(rows,revision)
    deadline=time.monotonic()+budget;attempted=set()
    with pool_factory(max_workers=workers) as pool:
        active={}
        while True:
            cache.persist_dependency_blocks()
            accepting=time.monotonic()<deadline
            allowed=resource_worker_limit(workers,kind,resource_provider()) if accepting else 0
            pending=[r for r in cache.eligible(experiment,kind) if r['id'] not in attempted] if accepting else []
            deferred=False
            for row in pending[:max(0,allowed-len(active))]:
                if not cache.revalidate_for_dispatch(row):deferred=True;continue
                attempted.add(row['id']);active[pool.submit(campaign.run_one,row,revision)]=row
            if not active:
                if deferred:continue
                if accepting and pending and allowed==0:
                    time.sleep(min(5.,max(0.,deadline-time.monotonic())))
                    continue
                break
            finished=next(as_completed(active));row=active.pop(finished)
            try:
                result=finished.result();state=cache.refresh(row)
                emit(json.dumps({k:result.get(k) for k in ('id','status','seconds','maxrss_kib','error')},allow_nan=False))
                if state['status'] not in (result.get('status'), 'STALE', 'CORRUPT'):
                    raise RuntimeError(f"worker/state status mismatch for {row['id']}: {result.get('status')} vs {state['status']}")
                if state['status']=='COMPUTED':cache.recover_children(row)
            except Exception as exc:
                # Match campaign.schedule: a failed future is logged; its state
                # remains pending/corrupt and can be retried on the next resume.
                emit(repr(exc));cache.refresh(row)
    audit=cache.full_audit('drained')
    emit(json.dumps(dict(event='drained_full_audit',**audit),allow_nan=False))
    return cache


def run(release_manifest,workers=1,budget=540,experiment='E1',kind='growth'):
    rows,manifest=load_released_rows(release_manifest)
    revision=manifest['code_sha256']
    lock=campaign.HERE/'campaign.scheduler.lock'
    with lock.open('w') as stream:
        try:fcntl.flock(stream,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError as exc:raise RuntimeError('another campaign scheduler owns the writer lock') from exc
        return schedule(rows,workers,budget,experiment,kind,revision)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('stage',choices=('validate','run'))
    parser.add_argument('--release-manifest',type=Path,required=True)
    parser.add_argument('--workers',type=int,default=1)
    parser.add_argument('--budget',type=float,default=540.)
    parser.add_argument('--experiment',default='E1',help='E1–E7, or all')
    parser.add_argument('--kind',choices=('growth','depth','probe','all'),default='growth')
    args=parser.parse_args()
    rows,manifest=load_released_rows(args.release_manifest)
    if args.stage=='validate':
        print(json.dumps(dict(tasks=len(rows),code_sha256=manifest['code_sha256'],release_id=manifest['release_id']),indent=2));return
    experiment=None if args.experiment=='all' else args.experiment
    kind=None if args.kind=='all' else args.kind
    run(args.release_manifest,args.workers,args.budget,experiment,kind)


if __name__=='__main__':main()
