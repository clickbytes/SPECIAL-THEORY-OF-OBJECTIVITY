"""Write task artifacts atomically and retain completed evidence."""
from hashlib import sha256
from pathlib import Path
import json
import os
import resource
import time

B = Path(__file__).resolve().parent
MG = B.parents[3]
Q = B.parent/'Q'
SNAP = MG/'recovery05/snapshots.npz'
TRANS = MG/'deduction/transport'
START = time.monotonic()


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def write(path, obj):
    data = (json.dumps(obj, indent=2, allow_nan=False)+'\n').encode()
    if path.exists():
        if data != path.read_bytes():
            raise ValueError(f'Preserve original {path}')
        return
    temp = path.with_suffix('.tmp')
    temp.write_bytes(data)
    os.replace(temp,path)


def receipt(task, output, script, inputs, counts, tests, uncertainty, limitations, action,
            seeds='deterministic', command=None):
    target = B/task/'receipt.json'
    if target.exists():
        existing = json.loads(target.read_text())
        assert digest(output) == existing['output_sha256']
        for k,v in existing['input_hashes'].items():
            assert digest(MG/k)==v, k
        print('Reproduced',task)
        return
    paths = [B/task/script,B/'evidence.py',MG/'flow-next/B.md',*inputs]
    data = dict(id=task,owner='B',revision='hour1',source_commit='cb8c14e5871f1e8bfb160f4749f418fc3d3e266e',
                artifact=output.name,output_sha256=digest(output),
                input_hashes={str(p.relative_to(MG)):digest(p) for p in paths},
                invocation=command or f'cd runs/NEXT-96/hour1/B && python {task}/{script}',
                seeds=seeds,counts=counts,missing_ids=[],tests=tests,uncertainty=uncertainty,
                limitations=limitations,next_action=action,
                resources=dict(seconds=time.monotonic()-START,peak_rss_kib=resource.getrusage(0).ru_maxrss,
                               threads=1,vm_limit_kib=3145728))
    write(target,data)
    print(task, data['output_sha256'])
