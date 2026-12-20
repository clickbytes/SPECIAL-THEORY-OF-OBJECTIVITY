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
import heapq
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
MIXED_DEPTH_LANES=2
MIXED_WORKER_LIMIT=4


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
    Depth can use six workers; mixed can explicitly use four; other kinds are capped at three.
    """
    ceiling={'depth':DEPTH_WORKER_LIMIT,'mixed':MIXED_WORKER_LIMIT}.get(kind,OTHER_WORKER_LIMIT)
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
        # Only a changed prerequisite can newly block a waiting dependent.
        self.order = {row['id']: index for index, row in enumerate(self.rows)}
        self.dirty = set(self.order)
        self.states={}
        if initial is None:
            self.full_audit('restart')
        else:
            if set(initial)!=set(self.by_id):raise ValueError('initial state map must cover exact task union')
            self.states={k:dict(v) for k,v in initial.items()}

    def full_audit(self, reason):
        self.dirty.update(self.order)
        self.states={row['id']:campaign.state(row,self.revision) for row in self.rows}
        self.last_full_audit=dict(reason=reason,checked=len(self.rows),counts=dict(Counter(x['status'] for x in self.states.values())))
        return self.last_full_audit

    def _record(self, row, value):
        key = row['id']
        if self.states[key]['status'] != value['status']:
            self.dirty.add(key)
            self.dirty.update(child['id'] for child in self.children[key])
        self.states[key] = value

    def refresh(self,row):
        value=campaign.state(row,self.revision)
        self._record(row, value)
        return value

    def state(self,row):return self.states[row['id']]

    def revalidate_for_dispatch(self,row):
        """Recheck only this row and direct prerequisites immediately pre-submit."""
        targets=[row]+[self.by_id[d] for d in row.get('dependencies',[])]
        changed=False
        for target in targets:
            previous=self.states[target['id']]
            current=campaign.state(target,self.revision)
            self._record(target, current)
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
            self._record(child, dict(status='PENDING', reason='prerequisites recomputed; prior BLOCKED state archived'))
            recovered.append(child['id'])
        return recovered

    def _cheap_probe_failure(self,row):
        if row.get('kind')!='probe':return None
        task=m.Task(**row['task']);path=runner.cheap_path(task,row['generation'],row['tag'])
        value=runner.load_row(path)
        if value is not None and value.get('status')=='BLOCKED':
            # A blocked sidecar may first be observed during pre-submit validation.
            self.dirty.add(row['id'])
            return dict(id=str(path.relative_to(campaign.HERE)),status='BLOCKED')
        return None

    def persist_dependency_blocks(self):
        changed=0
        # Process in ledger order, including descendants blocked in this wave.
        queue = [self.order[key] for key in self.dirty]
        heapq.heapify(queue)
        while queue:
            row = self.rows[heapq.heappop(queue)]
            self.dirty.remove(row['id'])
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
                self.dirty.discard(row['id'])
                self.states[row['id']] = value
                changed += 1
                for child in self.children[row['id']]:
                    if child['id'] not in self.dirty:
                        self.dirty.add(child['id'])
                        heapq.heappush(queue, self.order[child['id']])
        return changed

    def eligible(self, experiment=None, kind=None, *, candidates=None, attempted=(), limit=None):
        ready = []
        for row in self.rows if candidates is None else candidates:
            if kind and row['kind'] != kind:
                continue
            if experiment and experiment not in row.get('experiments', []):
                continue
            if row['id'] in attempted or self.state(row)['status'] in TERMINAL:
                continue
            if any(self.states[d]['status'] != 'COMPUTED' for d in row.get('dependencies', [])):
                continue
            if self._cheap_probe_failure(row) is None:
                ready.append(row)
                if len(ready) == limit:
                    break
        return ready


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
            pending = cache.eligible(experiment, kind, attempted=attempted, limit=workers) if accepting else []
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


def schedule_mixed(rows,workers,budget,revision,*,pool_factory=ProcessPoolExecutor,emit=print,
                   resource_provider=resource_snapshot):
    """Opt-in single-writer mix: two E1 depth lanes plus one or two E2/E3/E4 growth lanes.

    The explicit total worker cap is three or four. Lower live RAM/CPU headroom reduces
    the wave size. The growth lane takes ready E2/E3 work first, then E4. E1
    growth rows are prerequisites only and are never admitted by this mode.
    """
    if workers not in (3,4):raise ValueError('mixed mode requires an explicit three- or four-worker total cap')
    cache=StateCache(rows,revision)
    deadline=time.monotonic()+budget;attempted=set();active={};lane_by_future={}
    admitted=Counter();completed=Counter();lane_status={}
    lane_capacity={'e1_depth':MIXED_DEPTH_LANES,'e23_e4_growth':workers-MIXED_DEPTH_LANES}
    depth, early_growth, grid_growth = [], [], []
    for row in rows:
        experiments = set(row.get('experiments', []))
        if row['kind'] == 'depth' and 'E1' in experiments:
            depth.append(row)
        elif row['kind'] == 'growth':
            if experiments & {'E2', 'E3'}:
                early_growth.append(row)
            elif 'E4' in experiments:
                grid_growth.append(row)
    with pool_factory(max_workers=workers) as pool:
        while True:
            cache.persist_dependency_blocks()
            accepting=time.monotonic()<deadline
            allowed=resource_worker_limit(workers,'mixed',resource_provider()) if accepting else 0
            depth_active=sum(lane_by_future[f]=='e1_depth' for f in active)
            growth_active=sum(lane_by_future[f]=='e23_e4_growth' for f in active)
            growth_pending = cache.eligible(candidates=early_growth, attempted=attempted, limit=workers)
            if not growth_pending:
                growth_pending = cache.eligible(candidates=grid_growth, attempted=attempted, limit=workers)
            depth_ready = cache.eligible(candidates=depth, attempted=attempted, limit=workers)
            total_slots=max(0,allowed-len(active)) if accepting else 0
            selected=[]
            # Depth is filled first under reduced headroom so short growth
            # jobs cannot starve the reserved E1 lane. Growth uses remaining
            # total capacity, or runs alone when no E1 depth is eligible.
            depth_slots=min(total_slots,max(0,lane_capacity['e1_depth']-depth_active))
            for row in depth_ready[:depth_slots]:selected.append((row,'e1_depth','E1_depth'))
            total_slots-=min(depth_slots,len(depth_ready))
            growth_slots=min(total_slots,max(0,lane_capacity['e23_e4_growth']-growth_active))
            for row in growth_pending[:growth_slots]:
                if 'E2' in row.get('experiments',[]) or 'E3' in row.get('experiments',[]):
                    sublane='E2_E3_growth'
                else:sublane='E4_growth'
                selected.append((row,'e23_e4_growth',sublane))
            deferred=False
            for row,lane,sublane in selected:
                if not cache.revalidate_for_dispatch(row):deferred=True;continue
                attempted.add(row['id'])
                future=pool.submit(campaign.run_one,row,revision)
                active[future]=row;lane_by_future[future]=lane
                admitted[sublane]+=1
            if not active:
                if deferred:continue
                pending=bool(depth_ready or growth_pending)
                if accepting and pending and allowed==0:
                    time.sleep(min(5.,max(0.,deadline-time.monotonic())))
                    continue
                break
            # A temporary resource dip can leave both growth slots empty
            # while two long spectra run. Re-evaluate the live reserve.
            timeout = 5.0 if accepting and allowed < workers and len(active) < workers else None
            try:
                future = next(as_completed(active, timeout=timeout))
            except TimeoutError:
                continue
            row=active.pop(future);lane_by_future.pop(future)
            lane='E1_depth' if row['kind']=='depth' else (
                'E2_E3_growth' if set(row.get('experiments',[])) & {'E2','E3'} else 'E4_growth')
            try:
                result=future.result();state=cache.refresh(row)
                emit(json.dumps({k:result.get(k) for k in ('id','status','seconds','maxrss_kib','error')},allow_nan=False))
                if state['status'] not in (result.get('status'),'STALE','CORRUPT'):
                    raise RuntimeError(f"worker/state status mismatch for {row['id']}: {result.get('status')} vs {state['status']}")
                completed[lane]+=1
                lane_status.setdefault(lane,Counter())[state['status']]+=1
                if state['status']=='COMPUTED':cache.recover_children(row)
            except Exception as exc:
                emit(repr(exc));state=cache.refresh(row)
                lane_status.setdefault(lane,Counter())[state['status']]+=1
    audit=cache.full_audit('mixed-drained')
    lane_state_counts={}
    for row in rows:
        experiments=set(row.get('experiments',[]))
        if row.get('kind')=='depth' and 'E1' in experiments:lane='E1_depth'
        elif row.get('kind')=='growth' and experiments & {'E2','E3'}:lane='E2_E3_growth'
        elif row.get('kind')=='growth' and 'E4' in experiments and not (experiments & {'E2','E3'}):lane='E4_growth'
        else:continue
        lane_state_counts.setdefault(lane,Counter())[cache.state(row)['status']]+=1
    cache.mixed_summary=dict(total_worker_cap=workers,lane_capacity=lane_capacity,
        admitted=dict(admitted),completed=dict(completed),lane_status_counts={k:dict(v) for k,v in lane_status.items()},
        lane_final_state_counts={k:dict(v) for k,v in lane_state_counts.items()},full_audit=audit)
    emit(json.dumps(dict(event='mixed_drained_full_audit',**cache.mixed_summary),allow_nan=False))
    return cache


def run(release_manifest,workers=1,budget=540,experiment='E1',kind='growth',mode='standard'):
    rows,manifest=load_released_rows(release_manifest)
    revision=manifest['code_sha256']
    lock=campaign.HERE/'campaign.scheduler.lock'
    with lock.open('w') as stream:
        try:fcntl.flock(stream,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError as exc:raise RuntimeError('another campaign scheduler owns the writer lock') from exc
        if mode=='mixed':return schedule_mixed(rows,workers,budget,revision)
        if mode!='standard':raise ValueError(f'unknown scheduler mode {mode}')
        return schedule(rows,workers,budget,experiment,kind,revision)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('stage',choices=('validate','run'))
    parser.add_argument('--release-manifest',type=Path,required=True)
    parser.add_argument('--workers',type=int,default=1)
    parser.add_argument('--budget',type=float,default=540.)
    parser.add_argument('--experiment',default='E1',help='E1–E7, or all')
    parser.add_argument('--kind',choices=('growth','depth','probe','all'),default='growth')
    parser.add_argument('--mode',choices=('standard','mixed'),default='standard',
                        help='mixed reserves two E1 depth lanes and one or two E2/E3/E4 growth lanes')
    args=parser.parse_args()
    rows,manifest=load_released_rows(args.release_manifest)
    if args.stage=='validate':
        print(json.dumps(dict(tasks=len(rows),code_sha256=manifest['code_sha256'],release_id=manifest['release_id']),indent=2));return
    experiment=None if args.experiment=='all' else args.experiment
    kind=None if args.kind=='all' else args.kind
    run(args.release_manifest,args.workers,args.budget,experiment,kind,args.mode)


if __name__=='__main__':main()
