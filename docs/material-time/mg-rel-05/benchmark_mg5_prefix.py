"""MG5 native vs MG4 exact-prefix spectrum benchmark.

Default mode creates nonregistered g6 graphs in TemporaryDirectory with a
separate RNG namespace and evaluates native/prefix spectrum in child
processes. The explicit --compare-verified-e1-g7 mode reads one authorized,
state-verified native E1 record and its source graph, then evaluates prefix on
a temporary copy. Neither mode writes under the MG5 data/state directories.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import resource
import subprocess
import sys
import tempfile
from unittest.mock import patch
import time

import numpy as np
from scipy.sparse import diags, eye

import mechanisms as m
import runner

SYNTHETIC_SEED=991122


def _configure_synthetic(task):
    runner.configure(task)
    m.mg4.run.core.rng=lambda model,history,stream:np.random.default_rng(
        np.random.SeedSequence([SYNTHETIC_SEED,task.family,task.history,int(stream),int(model),m.grammar_word(task.grammar)]))


def _serial(value):
    result=m.mg4.run.core.gs.serial(value)
    return {k:v for k,v in result.items() if k!='numeric_continuation'}


def _configure_native(task):
    runner.configure(task)


def _measure(graph_path, task_json, method, generation=6, rng_mode='synthetic'):
    task=m.Task(**json.loads(Path(task_json).read_text()))
    with np.load(graph_path) as data:n=int(data['n']);edges=np.asarray(data['edges'],dtype=np.int64)
    adjacency,degree=m.mg4.run.core.adjacency(edges,n)
    inv=diags(1/np.sqrt(degree));lap=(eye(n)-inv@adjacency@inv).tocsr()
    if np.linalg.norm(lap@np.sqrt(degree/degree.sum()))>=1e-10:raise RuntimeError('stationary-vector residual failed')
    (_configure_synthetic if rng_mode=='synthetic' else _configure_native)(task)
    model=task.model_word;stream=200+generation
    probe_rng=m.mg4.run.core.rng(model,task.history,stream)
    probe_words=probe_rng.integers(0,2,size=n,dtype=np.int8)
    probe_sha=hashlib.sha256(probe_words.tobytes()).hexdigest()
    start=time.monotonic()
    if method=='native':
        value=m.mg4.run.core.spectrum(lap,degree,model,task.history,generation)
    elif method=='prefix':
        legacy=str(m.HERE.parent/'mg-rel-04')
        if legacy not in sys.path:sys.path.insert(0,legacy)
        import depth_prefix
        optimized=depth_prefix.load_prefix()
        # load_prefix configures legacy Family 8. Restore the exact synthetic
        # MG5 stream namespace after importing its optional modules.
        (_configure_synthetic if rng_mode=='synthetic' else _configure_native)(task)
        value=optimized(lap,degree,model,task.history,generation)
    else:raise ValueError(method)
    elapsed=time.monotonic()-start
    payload=_serial(value)
    seed_words=([SYNTHETIC_SEED,task.family,task.history,stream,model,m.grammar_word(task.grammar)]
                if rng_mode=='synthetic' else [20261222,task.family,task.history,stream,model,m.grammar_word(task.grammar)])
    return dict(method=method,status='COMPUTED',payload=payload,
                payload_sha256=hashlib.sha256(json.dumps(payload,sort_keys=True,allow_nan=False).encode()).hexdigest(),
                probe_seed_sha256=probe_sha,seconds=elapsed,maxrss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                stationary_residual=float(np.linalg.norm(lap@np.sqrt(degree/degree.sum()))),
                graph_sha256=m.mg4.run.hash_edges(edges),n=n,m=int(len(edges)),
                seed_words=seed_words)


def compare_verified_g7():
    """Read and compare exactly the frozen E1 h201 pure-T g7 spectrum row."""
    import campaign
    import diagnostics
    rows,release=campaign.validate_release(campaign.HERE/'PILOT-RELEASE.json',campaign.load_plan())
    task_id='depth:f50-h201-r0-q05000-a02500-b02500-TD-pure_t:g7:base:spectrum'
    row=next((r for r in rows if r['id']==task_id),None)
    if row is None:raise RuntimeError('authorized E1 g7 pure-T row is absent from the frozen ledger')
    revision=campaign.code_hash();state=campaign.state(row,revision)
    if release.get('code_sha256')!=revision:raise RuntimeError('validated release/runtime revision mismatch')
    if state.get('status')!='COMPUTED' or state.get('code_sha256')!=revision:
        raise RuntimeError('authorized native row is not COMPUTED at the frozen runtime revision')
    output_path=diagnostics.depth_path(m.Task(**row['task']),7,'base','spectrum')
    manifest=[x for x in state.get('output_manifest',[]) if x.get('path')==str(output_path.relative_to(campaign.HERE))]
    if len(manifest)!=1 or campaign.sha(output_path)!=manifest[0]['sha256']:
        raise RuntimeError('native output is not covered by its verified state manifest')
    native_record=json.loads(output_path.read_text())
    task=m.Task(**row['task'])
    cheap_path=runner.cheap_path(task,7,'base');cheap=runner.load_row(cheap_path)
    snapshot=cheap_path.with_suffix('.npz')
    if (cheap is None or cheap.get('status')!='COMPUTED'
            or cheap.get('task')!=task.as_dict() or cheap.get('generation')!=7 or cheap_path.name!='g7-base.json'
            or native_record.get('source_row_sha256')!=campaign.sha(cheap_path)
            or m.mg4.run.hash_file(snapshot)!=cheap.get('snapshot_sha256')
            or native_record.get('source_snapshot_sha256')!=cheap.get('snapshot_sha256')
            or native_record.get('source_graph_sha256')!=cheap.get('graph_sha256')):
        raise RuntimeError('native g7 source graph/snapshot provenance did not verify')
    with np.load(snapshot) as data:
        edges=np.asarray(data['edges'],dtype=np.int64);n=int(data['n'])
    if m.mg4.run.hash_edges(edges)!=cheap['graph_sha256']:
        raise RuntimeError('native g7 source graph hash did not verify')
    with tempfile.TemporaryDirectory(prefix='mg5-prefix-verified-g7-') as tmp:
        tmp=Path(tmp);graph_copy=tmp/'g7-base.npz';graph_copy.write_bytes(snapshot.read_bytes())
        task_path=tmp/'task.json';task_path.write_text(json.dumps(task.as_dict()))
        prefix_path=tmp/'prefix.json';env=os.environ.copy()
        env.update(OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1')
        cmd=[sys.executable,str(Path(__file__).resolve()),'--evaluate',str(graph_copy),
             '--task-json',str(task_path),'--method','prefix','--generation','7','--rng-mode','native',
             '--output',str(prefix_path)]
        subprocess.run(cmd,check=True,env=env,cwd=Path(__file__).resolve().parent)
        prefix=json.loads(prefix_path.read_text())
    native_payload={k:v for k,v in native_record['spectrum'].items() if k!='numeric_continuation'}
    identical=native_payload==prefix['payload']
    native_sha=hashlib.sha256(json.dumps(native_payload,sort_keys=True,allow_nan=False).encode()).hexdigest()
    result=dict(status='PASS' if identical and prefix['probe_seed_sha256']==_native_seed_sha(task,7,n) else 'FAIL',
        task_id=task_id,runtime_revision=revision,output_manifest_sha256=manifest[0]['sha256'],
        source_graph_sha256=cheap['graph_sha256'],source_snapshot_sha256=cheap['snapshot_sha256'],
        n=n,m=len(edges),native_payload_sha256=native_sha,prefix_payload_sha256=prefix['payload_sha256'],
        canonical_payload_identical=identical,max_absolute_payload_residual=0. if identical else None,
        probe_seed_sha256=prefix['probe_seed_sha256'],native_seconds=native_record.get('seconds'),
        native_process_maxrss_kib=state.get('maxrss_kib'),prefix_seconds=prefix['seconds'],
        prefix_process_maxrss_kib=prefix['maxrss_kib'],stationary_residual=prefix['stationary_residual'],
        operational_scope='read-only comparison; no native task/output/state writes')
    return result


def _native_seed_sha(task,generation,n):
    _configure_native(task)
    rng=m.mg4.run.core.rng(task.model_word,task.history,200+generation)
    return hashlib.sha256(rng.integers(0,2,size=n,dtype=np.int8).tobytes()).hexdigest()


def benchmark():
    original_data=runner.DATA;original_config=runner.configure
    tasks=(m.Task(family=50,history=208,root=0,kernel='candidate',grammar='TD'),
           m.Task(family=50,history=208,root=0,kernel='pure_t',grammar='TD'),
           m.Task(family=50,history=208,root=1,kernel='pure_d',grammar='TD'))
    def synthetic_config(t):
        original_config(t)
        m.mg4.trap_audit.HERE=Path(runner.DATA)
        m.mg4.run.core.rng=lambda model,history,stream:np.random.default_rng(
            np.random.SeedSequence([SYNTHETIC_SEED,t.family,t.history,int(stream),int(model),m.grammar_word(t.grammar)]))
    def synthetic_rng(t,stream,diagnostic=False):
        words=[SYNTHETIC_SEED,t.family,t.history,int(stream)]
        if diagnostic:words.extend((t.model_word,m.grammar_word(t.grammar)))
        return np.random.default_rng(np.random.SeedSequence(words))
    cases=[]
    try:
        with tempfile.TemporaryDirectory(prefix='mg5-prefix-data-') as data_root, \
             tempfile.TemporaryDirectory(prefix='mg5-prefix-eval-') as temp:
            runner.DATA=Path(data_root)
            with patch.object(runner,'configure',side_effect=synthetic_config),patch.object(m,'rng',side_effect=synthetic_rng):
                for index,task in enumerate(tasks):
                    start=time.monotonic();runner.run_task(task,gmax=6,metrics='growth',grammar=m.TD)
                    # Cheap snapshots provide exactly the graph input used by E1.
                    runner.run_task(task,gmax=6,metrics='cheap',grammar=m.TD)
                    growth_seconds=time.monotonic()-start
                    graph=runner.cheap_path(task,6,'base').with_suffix('.npz')
                    if not graph.is_file():raise RuntimeError(f'synthetic g6 graph was not produced: {task.kernel}')
                    tmp=Path(temp)/str(index);tmp.mkdir()
                    task_path=tmp/'task.json';task_path.write_text(json.dumps(task.as_dict()))
                    graph_copy=tmp/'g6-base.npz';graph_copy.write_bytes(graph.read_bytes())
                    outputs=[]
                    for method in ('native','prefix'):
                        path=tmp/f'{method}.json'
                        env=os.environ.copy();env.update(OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1')
                        cmd=[sys.executable,str(Path(__file__).resolve()),'--evaluate',str(graph_copy),'--task-json',str(task_path),'--method',method,'--output',str(path)]
                        subprocess.run(cmd,check=True,env=env,cwd=Path(__file__).resolve().parent)
                        outputs.append(json.loads(path.read_text()))
                    native,prefix=outputs
                    identical=native['payload']==prefix['payload']
                    seed_identical=native['probe_seed_sha256']==prefix['probe_seed_sha256']
                    cases.append(dict(status='PASS' if identical and seed_identical else 'FAIL',task=task.as_dict(),
                        growth_and_fixture_seconds=growth_seconds,graph_sha256=native['graph_sha256'],
                        snapshot_sha256=hashlib.sha256(graph_copy.read_bytes()).hexdigest(),
                        native={k:v for k,v in native.items() if k!='payload'},
                        prefix={k:v for k,v in prefix.items() if k!='payload'},
                        canonical_payload_identical=identical,probe_seed_identical=seed_identical,
                        max_absolute_payload_residual=0. if identical else None))
    finally:runner.DATA=original_data
    return dict(status='PASS' if all(c['status']=='PASS' for c in cases) else 'FAIL',
                synthetic_seed_namespace=SYNTHETIC_SEED,generation=6,cases=cases,
                limitations=['three synthetic graphs and one synthetic seed namespace only',
                              'no independent repeated-graph precision estimate','no mode/projector optimization tested',
                              'exact-prefix import parity does not establish all MG5 model namespaces'])


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--evaluate',type=Path)
    parser.add_argument('--task-json',type=Path)
    parser.add_argument('--method',choices=('native','prefix'))
    parser.add_argument('--output',type=Path)
    parser.add_argument('--generation',type=int,default=6)
    parser.add_argument('--rng-mode',choices=('synthetic','native'),default='synthetic')
    parser.add_argument('--compare-verified-e1-g7',action='store_true')
    args=parser.parse_args()
    if args.evaluate:
        value=_measure(args.evaluate,args.task_json,args.method,args.generation,args.rng_mode)
        args.output.write_text(json.dumps(value,indent=2,allow_nan=False)+'\n')
    elif args.compare_verified_e1_g7:
        print(json.dumps(compare_verified_g7(),indent=2,allow_nan=False))
    else:
        result=benchmark();print(json.dumps(result,indent=2,allow_nan=False))


if __name__=='__main__':main()
