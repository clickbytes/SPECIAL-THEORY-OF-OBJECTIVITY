"""Native growth with independent initial-vertex validation in addition to trap augmentation."""
import os
from pathlib import Path
import sys
import multiprocessing
import json

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from variant_trap import augment
from variant_verify import install

def recovery_cache_type(original_cache):
    class RecoveryCache(original_cache):
        def __init__(self,*args,**kwargs):
            super().__init__(*args,**kwargs)
            reopened=[]
            for row in self.rows:
                if self.states[row['id']]['status']=='COMPUTED':
                    reopened.extend(self.recover_children(row))
            print(json.dumps(dict(event='startup_dependency_recovery',reopened=len(reopened))),flush=True)
    return RecoveryCache

def main():
    site=Path.cwd()
    if not (site/'PILOT-RELEASE.json').is_file():raise ValueError('native MG5 cwd required')
    os.environ.update(OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1')
    if multiprocessing.get_start_method()!='fork':raise RuntimeError('validated Linux fork pool required')
    sys.path.insert(0,str(site))
    import campaign_cached as scheduler
    import runner
    provenance=install(runner.m)
    original=runner.run_task
    def wrapped(task,gmax=7,metrics='cheap',grammar=runner.m.TD):
        result=original(task,gmax,metrics,grammar)
        added=augment(task,gmax,metrics,runner)
        if added:
            result['variant_trap_augmentation']=[str(p.relative_to(runner.HERE)) for p in added]
        if task.initial_graph!='single_edge':
            result['variant_initial_vertex_validation']=provenance
            result['legacy_degree_weighted_total_initial_offset']={'path_2':2,'triangle':6}[task.initial_graph]
        return result
    runner.run_task=wrapped
    scheduler.StateCache=recovery_cache_type(scheduler.StateCache)
    print(json.dumps(dict(event='variant_trap_and_initial_vertex_augmentation',
                          native_runtime_unchanged=True,validator=provenance)),flush=True)
    scheduler.main()

if __name__=='__main__':main()
