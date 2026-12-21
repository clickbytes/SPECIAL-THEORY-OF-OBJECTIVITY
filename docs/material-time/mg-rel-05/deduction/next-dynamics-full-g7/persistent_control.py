"""Read-only full R3 replay in one persistent process, separate evidence only."""
import time
START=time.perf_counter()
import argparse
from copy import deepcopy
import gzip
import json
from pathlib import Path
import resource
import tempfile

import executor as ex
from native import canonical,digest,sha


def current_rss():
    return int(next(line.split()[1] for line in Path('/proc/self/status').read_text().splitlines() if line.startswith('VmRSS:')))


def scientific(record):
    record=deepcopy(record)
    record.pop('elapsed_seconds')
    record['distance_cache'].pop('sparse_distance_seconds')
    gap=record['E6'].pop('relaxation')
    return record,gap


def run(low,mid,source,output):
    ex.atomic.enforce_worker_limits()
    root=Path(output).resolve()
    if root.exists():raise ValueError('replay evidence directory already exists')
    root.mkdir(parents=True)
    setup=time.perf_counter()
    manifests=[ex.read_manifest(p) for p in (low,mid)]
    cat=ex.NativeCatalog(source)
    proposals=manifests[0][-1]
    selected={}
    for folder,header,manifest,tasks,*_ in manifests:
        for task in tasks:
            probe=task['identity']['native_probe_id']
            if probe.startswith('probe:f50-h201-r0-q05000-a02500-b02500-TD-candidate:'):
                value=cat.probe(probe)
                if value['generation'] in (3,4,5,6):
                    if probe in selected: raise ValueError('duplicate replay control')
                    result=ex.validate_result(folder,task,manifest)
                    selected[probe]=(task,result,header['seed'])
    if len(selected)!=8:raise ValueError('wrong replay census')
    setup_seconds=time.perf_counter()-setup
    original=(ex.runner.DATA,ex.scaling._distances,ex.scaling._relaxation,ex.scaling.propagation,ex.scaling._rng)
    rows=[]
    for probe,(task,previous,seed) in sorted(selected.items()):
        start=time.perf_counter()
        replay=ex.compute_task(root,cat,task,proposals,seed)
        seconds=time.perf_counter()-start
        expected,old_gap=scientific(previous['native_compatibility_view'])
        actual,new_gap=scientific(replay)
        exact=canonical(expected)==canonical(actual)
        gap_relative=abs(old_gap['gap']/new_gap['gap']-1) if old_gap.get('gap') and new_gap.get('gap') else None
        gap_ok=old_gap['status']==new_gap['status']=='NUMERIC_INDEX_BRACKET' and gap_relative is not None and gap_relative<=1e-7
        restored=(ex.runner.DATA,ex.scaling._distances,ex.scaling._relaxation,ex.scaling.propagation,ex.scaling._rng)==original
        evidence=dict(schema='R3-PERSISTENT-REPLAY-CONTROL',original_task_id=task['id'],native_probe_id=probe,
                      replay_code_sha256=sha(Path(__file__)),record=replay)
        path=root/(digest(evidence)+'.json.gz')
        ex.atomic.atomic_bytes(path,gzip.compress(canonical(evidence)+b'\n',mtime=0))
        rows.append(dict(native_probe_id=probe,original_id=task['id'],exact_science=exact,old_science_sha256=digest(expected),new_science_sha256=digest(actual),
                         gap_relative_difference=gap_relative,gap_ok=gap_ok,globals_restored=restored,
                         previous_seconds=previous['seconds'],replay_seconds=seconds,current_rss_kib=current_rss(),
                         peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,replay_path=path.name,replay_sha256=sha(path)))
        print(json.dumps(rows[-1]),flush=True)
    result=dict(import_and_argument_seconds=setup-START,setup_seconds=setup_seconds,wall_seconds=time.perf_counter()-START,
                previous_child_seconds=sum(r['previous_seconds'] for r in rows),replay_child_seconds=sum(r['replay_seconds'] for r in rows),
                all_exact=all(r['exact_science'] and r['gap_ok'] and r['globals_restored'] for r in rows),rows=rows)
    ex.atomic.atomic_json(root/'readout.json',result)
    return result


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--low',required=True);p.add_argument('--mid',required=True)
    p.add_argument('--source',required=True);p.add_argument('--output',required=True)
    a=p.parse_args();r=run(a.low,a.mid,a.source,a.output)
    if not r['all_exact']:raise SystemExit(2)
