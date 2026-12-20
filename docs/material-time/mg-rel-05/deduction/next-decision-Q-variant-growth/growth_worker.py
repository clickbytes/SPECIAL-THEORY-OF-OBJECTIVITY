"""Dispatch unchanged native standard scheduler with versioned real variant trap augmentation."""
import os
from pathlib import Path
import sys
import multiprocessing
import json

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from variant_trap import augment

def main():
    site=Path.cwd()
    if not (site/'PILOT-RELEASE.json').is_file():raise ValueError('native MG5 cwd required')
    os.environ.update(OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1')
    if multiprocessing.get_start_method()!='fork':raise RuntimeError('validated Linux fork pool required')
    sys.path.insert(0,str(site))
    import campaign_cached as scheduler
    import runner
    original=runner.run_task
    def wrapped(task,gmax=7,metrics='cheap',grammar=runner.m.TD):
        result=original(task,gmax,metrics,grammar)
        added=augment(task,gmax,metrics,runner)
        if added:
            result['variant_trap_augmentation']=[str(p.relative_to(runner.HERE)) for p in added]
        return result
    runner.run_task=wrapped
    print(json.dumps(dict(event='variant_trap_augmentation',native_runtime_unchanged=True)),flush=True)
    scheduler.main()

if __name__=='__main__':main()
