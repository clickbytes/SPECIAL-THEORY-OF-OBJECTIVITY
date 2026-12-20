"""Reproduce the actual triangle matched-shuffle failure and test variant-only correction."""
import argparse
import hashlib
import itertools
import json
from pathlib import Path
import shutil
import sys
import tempfile
import numpy as np
from variant_verify import install
from variant_trap import augment

def sha(path):
    with path.open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--repo',type=Path,required=True)
    parser.add_argument('--output',type=Path,required=True)
    a=parser.parse_args()
    site=a.repo.resolve()/'docs/material-time/mg-rel-05'
    sys.path.insert(0,str(site))
    import campaign,runner
    m=runner.m
    task=m.Task(family=50,history=201,root=0,q=50,a=25,b=25,kernel='shuffle',match_kernel='candidate',initial_graph='triangle')
    key='grow:'+task.key
    oldpath=site/'state'/(hashlib.sha256(key.encode()).hexdigest()+'.json')
    failure=json.loads(oldpath.read_bytes())
    assert failure['status']=='FAILED'
    log=site/failure['log']
    assert 'self.vertex_tags[shared]' in log.read_text()
    source=site/'data'/task.source.key/'sequence-g7.npy'
    sequence=runner.load_sequence(source)
    targets=tuple(n for _,n in runner.targets_for_initial(7,task.initial_graph))
    perm,_=runner.make_matched_sequence(task,sequence,targets)
    try:next(iter(runner.growth(task,targets,perm,m.TD)))
    except AssertionError:original_failed=True
    else:raise AssertionError('original triangle failure not reproduced')
    provenance=install(m)
    small=[]
    for initial in ('single_edge','path_2','triangle'):
        for root,pattern in itertools.product((0,1),itertools.product((0,1),repeat=4)):
            graph=m.TrackedGraph(root,m.TD,initial)
            for tag in pattern:
                graph.replace(0,tag)
                result=graph.verify()
                actual=sum(len(x)*(len(x)-1) for x in graph.incident)
                offset={'single_edge':0,'path_2':2,'triangle':6}[initial]
                assert actual==result['degree_weighted_total']+offset
            small.append((initial,root,pattern))
    with tempfile.TemporaryDirectory() as tmp:
        work=Path(tmp);runner.HERE=work;runner.DATA=work/'data';campaign.HERE=work;campaign.STATE=work/'state'
        target=runner.task_folder(task.source);target.mkdir(parents=True)
        for p in (source,source.with_suffix('.json')):shutil.copyfile(p,target/p.name)
        original=runner.run_task
        def wrapped(task,gmax,metrics,grammar):
            result=original(task,gmax,metrics,grammar)
            result['variant_trap_augmentation']=[str(p.relative_to(runner.HERE)) for p in augment(task,gmax,metrics,runner)]
            result['variant_initial_vertex_validation']=provenance
            result['legacy_degree_weighted_total_initial_offset']=6
            return result
        runner.run_task=wrapped
        result=campaign.run_one(failure['task'],failure['code_sha256'])
        assert result['status']=='COMPUTED',result
        assert campaign.check_output(failure['task'])
        measures={}
        for g in (3,4,5,6,7):
            path=runner.cheap_path(task,g,'base')
            with np.load(path.with_suffix('.npz'),allow_pickle=False) as data:
                degrees=np.bincount(data['edges'].ravel(),minlength=int(data['n']))
                total=int(np.sum(degrees*(degrees-1)))
            row=runner.load_row(runner.growth_row_path(task,g))
            assert total==row['local']['interface']['degree_weighted_total']+6
            measures[str(g)]=dict(actual_line_degree_total=total,legacy_increment=total-6)
        evidence=dict(original_failed=original_failed,original_failure_sha256=sha(oldpath),original_log_sha256=sha(log),
            source_sequence_sha256=sha(source),validator=provenance,small_sequences=len(small),
            computed_state=result,degree_totals=measures)
    a.output.write_text(json.dumps(evidence,indent=2,allow_nan=False)+'\n')
    print('Original actual triangle failure reproduced; scoped validator passes 96 tiny sequences and full g7 replay.')

if __name__=='__main__':main()
