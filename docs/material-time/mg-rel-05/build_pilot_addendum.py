"""Build pre-data E5 variant tasks, preserving the original pilot ledger."""
from collections import Counter
from graphlib import TopologicalSorter
from pathlib import Path
import hashlib
import json

import mechanisms as m

HERE = Path(__file__).resolve().parent
ORIGINAL = HERE / 'tasks.jsonl'
ADDENDUM = HERE / 'tasks-addendum.jsonl'
ORIGINAL_SHA = 'aca6f9acd4a9feafdcea9ebe8d82260dc10b698a6f5d649ebc384b038f3022ed'


def make_rows():
    histories = json.loads((HERE / 'seeds.json').read_text())['pilot']['histories']
    rows = []
    for h in histories:
        for grammar in ('TD', 'B'):
            for schedule in ('uniform_edge', 'synchronous_generation'):
                for initial in ('single_edge', 'path_2', 'triangle'):
                    if (schedule, initial) == ('uniform_edge', 'single_edge'):
                        continue
                    for root in (0, 1):
                        for kernel, match in (('candidate', None), ('balanced', None), ('identity', None), ('shuffle', 'candidate')):
                            task = m.Task(family=50, history=h, root=root, q=50, a=25, b=25,
                                          kernel=kernel, match_kernel=match, grammar=grammar,
                                          schedule=schedule, initial_graph=initial)
                            task_config = task.as_dict()
                            identity = 'grow:' + task.key
                            rows.append(dict(id=identity, kind='growth', experiments=['E5'], task=task_config,
                                             gmax=7, metrics='cheap', dependencies=['grow:' + task.source.key] if match else []))
                            for g in (3, 4, 5, 6, 7):
                                for tag in ('base', '10'):
                                    rows.append(dict(id=f'probe:{task.key}:g{g}:{tag}', kind='probe', experiments=['E5', 'E6', 'E7'],
                                                     task=task_config, generation=g, tag=tag, dependencies=[identity]))
    return rows


def main():
    assert hashlib.sha256(ORIGINAL.read_bytes()).hexdigest() == ORIGINAL_SHA
    original = [json.loads(line) for line in ORIGINAL.read_text().splitlines()]
    added = make_rows()
    assert Counter(row['kind'] for row in added) == Counter(growth=640, probe=6400)
    all_rows = original + added
    graph = {row['id']: row['dependencies'] for row in all_rows}
    assert len(graph) == len(all_rows) == 17680
    assert all(set(deps) <= graph.keys() for deps in graph.values())
    list(TopologicalSorter(graph).static_order())
    assert all(row['task']['family'] == 50 and row['task']['grammar'] in ('TD', 'B') for row in added)
    payload = ''.join(json.dumps(row, sort_keys=True) + '\n' for row in added)
    if ADDENDUM.exists():
        assert ADDENDUM.read_text() == payload, 'Addendum differs from existing draft'
    else:
        ADDENDUM.write_text(payload)
    print(json.dumps(dict(status='PASS', original=len(original), added=len(added), total=len(all_rows),
                          kinds=dict(Counter(row['kind'] for row in all_rows)),
                          original_sha256=ORIGINAL_SHA, addendum_sha256=hashlib.sha256(payload.encode()).hexdigest()), indent=2))

if __name__ == '__main__':
    main()
