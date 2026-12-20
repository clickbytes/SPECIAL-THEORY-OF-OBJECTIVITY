"""Small atomic writer for NEXT-96 archived geometry receipts."""
import csv
import hashlib
import io
import json
import os
from pathlib import Path
import resource
import sys
import time
import numpy as np
import scipy

START = time.perf_counter()
REV = Path(__file__).resolve().parents[2]
LAB = REV.parents[2]
BASE = LAB/'recovery05'
CODE = Path(__file__).resolve()
assert __debug__, "checks require assertions"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def hashes(paths):
    return {str(p.relative_to(LAB)):sha(p.read_bytes()) for p in paths}


def inputs(*sources):
    return hashes([LAB/'flow-next'/p for p in ('README.md','A.md','plan.json')]+
                  [BASE/'PROTOCOL.md', BASE/'snapshots.npz', CODE, *sources])


def verify(task, artifact):
    directory = REV/task[0]/task
    record = json.loads((directory/'receipt.json').read_text())
    assert record['id']==task and record['owner']==task[0]
    assert record['output_sha256']==sha((directory/artifact).read_bytes())
    return [directory/'receipt.json', directory/artifact]


def dump(path, value):
    if path.suffix=='.csv':
        f = io.StringIO()
        out = csv.DictWriter(f, fieldnames=value[0].keys(), lineterminator='\n')
        out.writeheader()
        out.writerows(value)
        data = f.getvalue()
    else:
        data = json.dumps(value,indent=2,sort_keys=True,allow_nan=False)+'\n'
    tmp = path.with_suffix(path.suffix+'.tmp')
    tmp.write_text(data)
    if path.exists() and path.read_text()!=data:
        tmp.unlink()
        raise RuntimeError(f'Differing replay, preserve prior evidence in {path}')
    os.replace(tmp,path)


def finish(script, src, files, counts, tests, limitations, next_action, seeds='deterministic'):
    root = Path(script).resolve().parent
    assert src==hashes([LAB/p for p in src])
    outputs = hashes([root/name for name in files])
    receipt = dict(id=root.name, owner='A', revision=REV.name,
        source_commit=json.loads((REV/'Q/Q0/intake.json').read_text())['source_commit'],
        input_sha256=src, code_revision=hashes([Path(script).resolve(),CODE]), protocol='flow-next/A.md',
        seeds=seeds, invocation='OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python '+str(Path(script).resolve().relative_to(LAB)),
        outputs=outputs, output_sha256=next(iter(outputs.values())), counts=counts, missing_ids=[],
        tests=tests, uncertainty=limitations, limitations=limitations, next_safe_action=next_action,
        resources=dict(seconds=time.perf_counter()-START,max_rss_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                       python=sys.version.split()[0], numpy=np.__version__, scipy=scipy.__version__,blas_threads=1))
    path=root/'receipt.json'
    if path.exists():
        previous=json.loads(path.read_text())
        assert all(previous[k]==v for k,v in receipt.items() if k!='resources')
    else:
        dump(path,receipt)
    print(root.name, counts, receipt['resources'])
