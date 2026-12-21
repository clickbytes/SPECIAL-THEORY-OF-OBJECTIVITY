"""Read-only predeclared actual R3 calibration for the separate R4 numerical gate."""
import argparse
import json
from pathlib import Path
import resource
import time

import executor as r3
import fast_executor as r4
from native import digest,sha


def expected_probes():
    return {f'probe:f50-h201-r{root}-q05000-a02500-b02500-{grammar}-candidate:g{g}:{tag}'
            for grammar in ('TD','B') for g in (3,4,5,6,7) for root in ((0,1) if g==7 else (0,)) for tag in ('base','10')}


def compare_numeric(candidate,reference):
    if candidate.get('status')!='NUMERIC_INDEX_BRACKET' or reference.get('status')!='NUMERIC_INDEX_BRACKET':
        return dict(relative_difference=None,bracket_overlap=False,parity=False)
    relative=abs(candidate['gap']/reference['gap']-1)
    left=candidate['brackets'][-1];right=reference['brackets'][-1]
    overlap=max(left['lower'],right['lower'])<min(left['upper'],right['upper'])
    return dict(relative_difference=relative,bracket_overlap=overlap,parity=relative<=1e-7 and overlap)


def run(workspaces,output):
    r3.atomic.enforce_worker_limits();root=Path(output).resolve();root.mkdir(parents=True,exist_ok=True)
    expected=expected_probes();status={probe:'UNMAPPED_R3' for probe in expected};code=r4.code_manifest();revision=digest(code)
    reports=[];seen=set()
    for workspace in workspaces:
        folder,header,manifest,tasks,_,cat,proposals=r3.read_manifest(workspace)
        for task in tasks:
            probe=task['identity']['native_probe_id']
            if probe not in expected:continue
            if probe in seen:raise ValueError('duplicate original calibration route')
            seen.add(probe)
            observed=r3.inspect(folder,task,manifest,active_writer=r3.atomic.writer_active(folder))['status']
            status[probe]=observed
            if observed not in r3.TERMINAL:continue
            value=r3.validate_result(folder,task,manifest);record=value['native_compatibility_view'];reference=record['E6']['relaxation']
            if not r4.n02_gate(reference):status[probe]='HELD_R3_REFERENCE';continue
            original_hash=sha(r3.paths(folder,task)[1]);identity=dict(probe=probe,original_task_id=task['id'],original_result_sha256=original_hash,code_sha256=revision)
            target=root/(digest(identity)+'.json')
            if target.exists():
                row=json.loads(target.read_bytes())
                if row['identity']!=identity:raise ValueError('calibration receipt identity mismatch')
                reports.append(row);status[probe]=row['status'];continue
            if not r3.atomic.resources(root)['ok']:
                status[probe]='DEFERRED_RESOURCES';continue
            refs,_=r3.verify_task(cat,task,proposals,header['seed'])
            n,edges,_,ref=cat.verify_snapshot(probe)
            if ref not in refs or ref['graph_sha256']!=record['source_graph_sha256']:
                raise ValueError('calibration source identity mismatch')
            begin=time.perf_counter();selected=r4.fast_first(n,edges,force_candidate=True);seconds=time.perf_counter()-begin
            candidate=selected['fast_first']['candidate']
            numeric=compare_numeric(selected,reference)
            if selected['fast_first']['selected']=='fast':valid=r4.fast_gate(candidate) and numeric['parity']; label='FAST_PARITY' if valid else 'HELD_DISAGREEMENT'
            elif selected['fast_first']['selected']=='N02_fallback':valid=r4.n02_gate(selected['fast_first']['fallback']) and numeric['parity'];label='FALLBACK_PARITY' if valid else 'HELD_DISAGREEMENT'
            else:label='HELD_BOTH'
            del edges
            r3.verify_task(cat,task,proposals,header['seed'])
            if original_hash!=sha(r3.paths(folder,task)[1]):raise ValueError('R3 original result changed')
            row=dict(identity=identity,status=label,n=n,source_ref=ref,production_policy='N02_small' if n<=r4.SMALL_DENSE_LIMIT else 'fast_first',
                     selected=selected,comparison=numeric,reference_gap=reference['gap'],reference_seconds=reference['seconds'],
                     reference_bracket_sha256=digest(reference['brackets']),seconds=seconds,peak_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
            r3.atomic.atomic_json(target,row);reports.append(row);status[probe]=label
            print(probe,label,seconds,numeric['relative_difference'],flush=True)
        del folder,header,manifest,tasks,cat,proposals
    result=dict(expected=len(expected),status=status,rows=reports,code=code,code_sha256=revision)
    r3.atomic.atomic_json(root/'report.json',result)
    return result


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--workspace',action='append',required=True);p.add_argument('--output',required=True)
    a=p.parse_args();run(a.workspace,a.output)
