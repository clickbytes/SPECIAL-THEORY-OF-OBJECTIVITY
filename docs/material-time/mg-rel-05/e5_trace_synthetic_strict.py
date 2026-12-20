"""Opt-in strict synthetic entry points. Never admit a production trace manifest."""
import itertools
import json

import e5_trace_manifest_worker as worker

EXPECTED = frozenset(itertools.product(range(201, 209), (0, 1), range(3, 8), ('TD', 'B')))
FIXED = dict(family=50, q=50, epsilon=25, kernel='candidate', schedule='uniform_edge',
             initial_graph='single_edge')


def _validated_copy(manifest, allow_partial_test):
    if type(allow_partial_test) is not bool:
        raise ValueError('partial mode must be an explicit boolean')
    # Isolate all mutable dictionaries before validating or running the worker.
    encoded = worker._canonical_json(manifest)
    obj = json.loads(encoded)
    if not isinstance(obj, dict):
        raise ValueError('expected manifest object')
    rows = obj.get('rows')
    if not isinstance(rows, list) or not 1 <= len(rows) <= len(EXPECTED):
        raise ValueError('expected 1 to 160 synthetic rows')
    worker._verify_manifest(obj, allow_partial_test=allow_partial_test)
    seen = set()
    for row in rows:
        if not isinstance(row, dict) or row.get('synthetic') is not True or row.get('tag') != 'base':
            raise ValueError('expected synthetic base row')
        task = row.get('task')
        if not isinstance(task, dict) or any(
                type(task.get(k)) is not type(v) or task[k] != v for k, v in FIXED.items()):
            raise ValueError('incorrect fixed task')
        key = (task.get('history'), task.get('root'), row.get('generation'), task.get('grammar'))
        if (any(type(x) is not int for x in key[:3]) or type(key[3]) is not str
                or key not in EXPECTED or key in seen):
            raise ValueError('duplicate or invalid selection key')
        seen.add(key)
        if row.get('id') != worker._row_id(task, key[2], 'base'):
            raise ValueError('invalid synthetic row ID')
        if (type(row.get('n')) is not int or row['n'] < 2
                or not isinstance(row.get('snapshot_path'), str)):
            raise ValueError('invalid snapshot descriptor')
    complete = seen == EXPECTED
    if obj.get('selection_complete') is not complete or (not complete and not allow_partial_test):
        raise ValueError('inconsistent synthetic selection')
    # Rebuild from source files, including all cost totals and row hashes.
    # No worker output may be written until even the last row passes.
    with worker._memory_cap():
        rebuilt = worker.build_synthetic_manifest(rows)
    if worker._canonical_json(rebuilt) != encoded:
        raise ValueError('manifest disagrees with source reconstruction')
    return rebuilt


def verify_manifest(manifest, *, allow_partial_test=False):
    return _validated_copy(manifest, allow_partial_test)['manifest_sha256']


def run_manifest(manifest, output_dir, *, allow_partial_test=False):
    validated = _validated_copy(manifest, allow_partial_test)
    return worker.run_manifest(validated, output_dir, allow_partial_test=allow_partial_test)


def run_row(manifest, row_id, output_path, *, allow_partial_test=False):
    validated = _validated_copy(manifest, allow_partial_test)
    return worker.run_row(validated, row_id, output_path, allow_partial_test=allow_partial_test)
