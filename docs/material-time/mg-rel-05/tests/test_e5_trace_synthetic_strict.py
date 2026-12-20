"""Strict manifest controls, including self-consistently rehashed errors."""
import hashlib
from pathlib import Path
import sys

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import e5_trace_synthetic_strict as strict
import e5_trace_manifest_worker as worker


def build(tmp_path, count=1):
    path = tmp_path / 'cycle.npz'
    np.savez(path, edges=np.asarray([(i, (i+1) % 16) for i in range(16)]))
    rows = [dict(n=16, snapshot_path=str(path), tag='base', synthetic=True, generation=g,
                 task=dict(strict.FIXED, history=h, root=r, grammar=grammar))
            for h in range(201, 209) for r in (0, 1) for g in range(3, 8)
            for grammar in ('TD', 'B')]
    return worker.build_synthetic_manifest(rows[:count])


def rehash(obj, key='manifest_sha256'):
    obj.pop(key)
    obj[key] = hashlib.sha256(worker._canonical_json(obj)).hexdigest()


def test_complete_manifest_and_single_row_execution(tmp_path):
    m = build(tmp_path, 160)
    assert strict.verify_manifest(m) == m['manifest_sha256']
    path = tmp_path / 'one.json'
    for status in ('COMPUTED', 'ALREADY_COMPLETE'):
        assert strict.run_row(m, m['rows'][-1]['id'], path)['status'] == status


def test_partial_opt_in_and_restart(tmp_path):
    m = build(tmp_path)
    with pytest.raises(ValueError):
        strict.verify_manifest(m)
    with pytest.raises(ValueError):
        strict.verify_manifest(m, allow_partial_test='false')
    for status in ('COMPUTED', 'ALREADY_COMPLETE'):
        assert strict.run_manifest(m, tmp_path / 'out', allow_partial_test=True)[0]['status'] == status


@pytest.mark.parametrize('partial', [True, False])
def test_one_row_claiming_complete(tmp_path, partial):
    m = build(tmp_path)
    m['selection_complete'] = True
    rehash(m)
    # Archived verifier accepts this malformed synthetic set.
    worker._verify_manifest(m)
    with pytest.raises(ValueError, match='inconsistent'):
        strict.run_manifest(m, tmp_path / 'out', allow_partial_test=partial)
    assert not (tmp_path / 'out').exists()


@pytest.mark.parametrize('field,value', [
    ('selection_present_rows', 160), ('selection_expected_rows', 1),
    ('release_id', 'unexpected'), ('selection.q', 51), ('budget.row_count', 0),
    ('budget.max_sparse_matvecs_total', 1), ('budget.estimated_edge_visits_total', 0),
    ('budget.thread_cap', 8), ('row.synthetic', False), ('row.generation', 3.5),
    ('row.tag', '10'), ('row.id', 'other'), ('row.source_row_sha256', 'bad'),
    ('row.raw_probe_curve_bytes', 0), ('task.root', False), ('task.history', 209),
    ('task.grammar', 'C'), ('task.q', 50.1), ('task.kernel', 'other')])
def test_rehashed_negative_controls(tmp_path, field, value):
    m = build(tmp_path, 2)
    row = m['rows'][-1]
    group, _, key = field.rpartition('.')
    target = {'': m, 'task': row['task'], 'row': row, 'selection': m['selection'],
              'budget': m['budget']}[group]
    target[key] = value
    if key != 'source_row_sha256':
        rehash(row, 'source_row_sha256')
    rehash(m)
    with pytest.raises(ValueError):
        strict.run_row(m, m['rows'][0]['id'], tmp_path / 'first.json', allow_partial_test=True)
    assert not (tmp_path / 'first.json').exists()


def test_duplicate_in_full_manifest(tmp_path):
    m = build(tmp_path, 160)
    m['rows'][-1] = m['rows'][0]
    rehash(m)
    with pytest.raises(ValueError, match='duplicate'):
        strict.verify_manifest(m)
