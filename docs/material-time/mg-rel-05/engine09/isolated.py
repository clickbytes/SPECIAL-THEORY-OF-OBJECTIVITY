"""Linux single-use subprocess adapter for two fixed scratch probes only."""
import argparse
from contextlib import ExitStack
import fcntl
import hashlib
import json
import math
import os
from pathlib import Path
for variable in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    if __name__ == "__main__":
        os.environ[variable] = "1"
import platform
import re
import resource
import sys
import tempfile
import time
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
LAB = HERE.parent
sys.path[:0] = [str(LAB/'engine08'), str(LAB)]
import b0_transfer as b
import sidecar
import verified

SCHEMA = 'mg5.engine09.scratch.1'
ANCHOR = '0e904d7eed3a7b8a90da8f38f9cf179c2f83e41e2b5f19af8741bc0c5d554b46'
TAGS = ('base', '10')


def encode(obj):
    return json.dumps(obj, sort_keys=True, allow_nan=False, separators=(',', ':')).encode()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def plan():
    receipt = (LAB/'engine08/receipt.json').read_bytes()
    if sha(receipt) != ANCHOR:
        raise ValueError('receipt changed')
    sources = [HERE/'isolated.py', *(LAB/'engine08'/s for s in sidecar.SOURCES),
               *(LAB.parents[2]/s for s in b.campaign.REQUIRED_SOURCE_FILES),
               LAB/'tasks.jsonl', LAB/'tasks-addendum.jsonl']
    code = {str(p.resolve().relative_to(LAB.parents[2])): sha(p.read_bytes()) for p in sources}
    env = [platform.python_version(), b.np.__version__, b.scipy.__version__]
    result = {}
    for tag in TAGS:
        ref, = (r for r in json.loads(receipt)['rows'] if r['key']==['TD',0,5,tag])
        desc = dict(schema=SCHEMA, anchor=ANCHOR, code=code, versions=env, solver=verified.VERSION,
                    namespace=b.NS, fixture=ref, scope='scratch_only')
        result[tag] = dict(id='scratch09-'+sha(encode(desc)), descriptor=desc)
    return result


def pack(spec, record):
    # The receipt binds every scientific field except the separately verified gap.
    ref = spec['descriptor']['fixture']
    scientific = dict(record)
    e6 = dict(record['E6'])
    gap = e6.pop('relaxation')
    scientific['E6'] = e6
    sidecar.validate_gap(gap)
    if (gap['edge_sha256'] != ref['edge_sha256'] or
            not math.isclose(gap['gap'], ref['fast_gap'], rel_tol=1e-7) or
            record['source_graph_sha256'] != ref['snapshot'] or
            b.digest(scientific) != ref['non_gap_sha256']):
        raise ValueError('probe diverged from fixture')
    payload = dict(**spec, record=record)
    return dict(payload=payload, sha256=sha(encode(payload)))


def valid(path, spec):
    try:
        archived = json.loads(path.read_bytes())
        return archived == pack(spec, archived['payload']['record'])
    except (ValueError, KeyError, TypeError, AttributeError, OverflowError):
        return False


def publish(path, spec, record):
    raw = encode(pack(spec, record)) + b'\n'
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False, prefix='.pending-') as tmp:
        tmp.write(raw)
        tmp.flush()
        os.fsync(tmp.fileno())
    os.replace(tmp.name, path)
    fd = os.open(path.parent, os.O_DIRECTORY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def ledger(spec, status):
    print(encode(dict(id=spec['id'], status=status,
                      tag=spec['descriptor']['fixture']['key'][-1])).decode(), flush=True)


def process(root, audit):
    if directory(root.name) != root:
        raise ValueError("unexpected work root")
    specs = plan()
    todo = []
    for tag, spec in specs.items():
        path = root/(spec['id']+'.json')
        if path.is_symlink() or (path.exists() and (not path.is_file() or path.stat().st_nlink != 1)):
            raise ValueError('unsafe cache item')
        if path.exists() and valid(path, spec):
            ledger(spec, 'VERIFIED')
            continue
        if audit:
            raise ValueError('absent or invalid '+tag)
        if path.exists():
            os.replace(path, root/('quarantine-'+spec['id']+'-'+str(time.time_ns())))
            ledger(spec, 'QUARANTINED')
        todo.append((tag, spec, path))
    if not todo:
        return

    # b0_transfer sets process globals. Stop at the boundary before it loops
    # over all generations. Only the dedicated CLI subprocess may enter here.
    class Ready(Exception):
        pass
    with tempfile.TemporaryDirectory(dir=root) as scratch:
        try:
            with patch.object(b.scaling, 'job', side_effect=Ready):
                b.trial(Path(scratch), 'TD', 0, 'reference', 0, 5)
        except Ready:
            pass
        task = b.m.Task(family=50, history=208, root=0, q=12.34, a=17.89,
                        b=31.23, kernel='candidate', grammar='TD')
        if not b.runner.task_folder(task).resolve().is_relative_to(Path(scratch)):
            raise ValueError('unexpected scratch root')
        for tag, spec, path in todo:
            ledger(spec,'STARTED')
            with ExitStack() as stack:
                verified.install(stack)
                b.scaling.job(task,5,tag)
            record = json.loads(b.scaling.result_path(task,5,tag).read_bytes())
            publish(path, spec, record)
            if not valid(path, spec):
                raise ValueError('readback failure')
            ledger(spec, 'COMPUTED')


def directory(token):
    if not re.fullmatch(r'mg5scratch09-[a-z0-9_]{8}',token):
        raise ValueError('expected generated scratch token')
    path = Path('/tmp')/token
    if path.resolve()!=path or not path.is_dir() or path.stat().st_uid!=os.getuid() or path.stat().st_mode & 0o077:
        raise ValueError('unsafe scratch directory')
    return path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('stage', choices=['init','run','audit'])
    parser.add_argument('token', nargs='?')
    args = parser.parse_args()
    resource.setrlimit(resource.RLIMIT_AS,(3*1024**3,)*2)
    if args.stage=='init':
        if args.token is not None:
            parser.error('init does not accept a path')
        print(Path(tempfile.mkdtemp(prefix='mg5scratch09-',dir='/tmp')).name)
        return
    root = directory(args.token or '')
    fd = os.open(root,os.O_DIRECTORY|os.O_NOFOLLOW)
    try:
        fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB)
        process(root,args.stage=='audit')
    finally:
        os.close(fd)


if __name__ == '__main__':
    main()
