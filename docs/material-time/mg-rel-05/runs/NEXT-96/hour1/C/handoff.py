"""Immutable publication and dependency checks for NEXT-96 C cards."""
import hashlib
import json
import os
from pathlib import Path
import platform
import resource
import sys
import tempfile
import time
import numpy as np
import scipy

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[3]
TASKS = {'Q0':'intake.json','C1':'fixtures.json','C2':'costs.csv','C3':'clock-plan.json'}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def publish(path, data):
    with tempfile.NamedTemporaryFile(dir=path.parent,delete=False) as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    try:
        os.link(f.name,path)
    finally:
        os.unlink(f.name)


def encode(data):
    return (json.dumps(data,indent=2,allow_nan=False)+'\n').encode()


def run(task, action):
    start = time.perf_counter()
    if not __debug__ or resource.getrlimit(resource.RLIMIT_AS)[0] != 3145728*1024:
        raise RuntimeError('Require assertions and ulimit -v 3145728')
    for var in ['OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS']:
        assert os.environ[var]=='1'
    dep = {'C1':'Q0','C2':'C1','C3':'C2'}[task]
    parent = HERE.parent/dep[0]/dep
    prior = json.loads((parent/'receipt.json').read_text())
    assert prior['id']==dep and prior['output_sha256']==digest(parent/TASKS[dep])
    if dep=='Q0':
        assert prior['status']=='ACCEPTED'
    else:
        for path,sha in prior['code_sha256'].items():
            assert digest(HERE/path)==sha
    inp = [parent/'receipt.json',parent/TASKS[dep],BASE/'flow-next'/'C.md',BASE/'flow-next'/'plan.json']
    source = Path(sys.argv[0]).resolve()
    code = [HERE/'handoff.py',source]
    output = HERE/task/TASKS[task]
    kwargs = dict(id=task,owner='C',revision='hour1',status='SUBMITTED',requires=[dep],
                  input_sha256={str(x.relative_to(BASE)):digest(x) for x in inp},
                  code_sha256={str(x.relative_to(HERE)):digest(x) for x in code},
                  protocol='NEXT-96 flow-next/C.md at '+json.loads((HERE.parent/'Q/Q0/intake.json').read_text())['source_commit'],
                  command='export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 && ulimit -v 3145728 && python '+source.name+' --publish',
                  cwd=str(HERE.relative_to(BASE)),
                  versions=dict(python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__))
    commit = sys.argv[1:]==['--publish']
    if sys.argv[1:] and not commit:
        raise ValueError('Run without options for read-only reproduction')
    if commit and (output.exists() or (output.parent/'receipt.json').exists()):
        raise FileExistsError('Retain the prior attempt. Use a fresh revision.')
    data,meta = action()
    raw = data if isinstance(data,bytes) else encode(data)
    receipt = dict(**kwargs,**meta,missing=[],output_sha256=hashlib.sha256(raw).hexdigest(),
                   resources=dict(wall_s=time.perf_counter()-start,
                                  peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                                  output_bytes=len(raw),blas_threads=1,vm_limit_kib=3145728))
    if commit:
        publish(output,raw)
        publish(output.parent/'receipt.json',encode(receipt))
    else:
        sys.stdout.buffer.write(raw)
    print(json.dumps(receipt),file=sys.stderr)
