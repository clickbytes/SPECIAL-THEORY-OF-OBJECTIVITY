"""One isolated noncampaign benchmark per training grammar, root, method and repeat."""
import json
import resource
import subprocess
import sys
import tempfile
import time
from contextlib import ExitStack
from pathlib import Path

import numpy as np
import scipy
import campaign
import mechanisms as m
import runner
import scaling
from benchmark_full_probe import digest
from probe_acceleration import install

NS = 0xB0839A1


def trial(folder, grammar, root, mode, repeat, maximum):
    task = m.Task(family=50, history=208, root=root, q=12.34, a=17.89,
                  b=31.23, kernel="candidate", grammar=grammar)
    for ledger in ("tasks.jsonl", "tasks-addendum.jsonl"):
        with (Path(__file__).parent / ledger).open() as source:
            if any(json.loads(line)["task"] == task.as_dict() for line in source):
                raise ValueError("pilot key collision")

    def rng(*words):
        return np.random.default_rng([NS, *map(int, words)])

    def config(task):
        m.mg4.run.core.rng = lambda model, history, stream: rng(1, model, history, stream)
        m.mg4.run.model_number = lambda family, model: model
        m.mg4.trap_audit.HERE = folder

    runner.configure = config
    runner.DATA = folder
    if not runner.task_folder(task).resolve().is_relative_to(folder):
        raise ValueError("unsafe folder")
    m.rng = lambda task, stream, diagnostic=False: rng(2, stream, diagnostic)
    scaling._seed_words = lambda task, g, tag: [NS, 3, g, int(tag == '10')]
    scaling._rng = lambda task, g, tag: rng(3, g, int(tag == '10'))
    corr = scaling._tag_geometry_correlation
    scaling._tag_geometry_correlation = lambda n, edges, tags, seed=0, **kw: corr(
        n, edges, tags, seed=NS + seed, **kw)
    runner.run_task(task, gmax=maximum, metrics="cheap", grammar=campaign.grammar(task))
    rows = []
    for g in range(3, maximum + 1):
        for tag in ('base', '10'):
            cheap = json.loads(runner.cheap_path(task, g, tag).read_text())
            row = dict(g=g, tag=tag, growth=cheap['status'])
            rows.append(row)
            if cheap['status'] != 'COMPUTED':
                continue
            with ExitStack() as stack:
                if mode == 'fast':
                    install(stack)
                start = time.monotonic()
                scaling.job(task, g, tag)
                row['seconds'] = time.monotonic() - start
            record = json.loads(scaling.result_path(task, g, tag).read_text())
            gap = record['E6'].pop('relaxation')
            row.update(metadata=record['metadata_status'], graph=record['source_graph_sha256'],
                       digest=digest(record), gap=gap, event=record['event_level_dynamics']['status'])
            if g == 3:
                n, edges, _ = scaling._graph(task, g, tag)
                adjacency = np.zeros((n, n))
                u, v = edges.T
                adjacency[u, v] = adjacency[v, u] = 1
                d = adjacency.sum(axis=1)
                row['dense_gap'] = np.linalg.eigvalsh(np.eye(n)-adjacency / np.sqrt(np.outer(d, d)))[1]
    return dict(grammar=grammar, root=root, mode=mode, repeat=repeat, rows=rows,
                bytes=sum(p.stat().st_size for p in folder.rglob('*') if p.is_file()),
                peak_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)


def run(maximum):
    for grammar in ('TD', 'B'):
        for root in (0, 1):
            for repeat in range(2):
                for mode in (('reference', 'fast') if repeat == 0 else ('fast', 'reference')):
                    cmd = [sys.executable, __file__, grammar, str(root), mode, str(repeat), str(maximum)]
                    result = json.loads(subprocess.check_output(cmd))
                    print(json.dumps(result, allow_nan=False), flush=True)


if __name__ == '__main__':
    if len(sys.argv) == 2:
        print(json.dumps(dict(namespace=NS, python=sys.version, numpy=np.__version__, scipy=scipy.__version__)), flush=True)
        run(int(sys.argv[1]))
    else:
        _, grammar, root, mode, repeat, maximum = sys.argv
        with tempfile.TemporaryDirectory() as scratch:
            print(json.dumps(trial(Path(scratch), grammar, int(root), mode, int(repeat), int(maximum))))
