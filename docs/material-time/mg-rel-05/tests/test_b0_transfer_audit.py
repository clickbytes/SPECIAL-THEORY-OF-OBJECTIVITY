"""Regression checks against the archived scratch transfer matrix."""
import json
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
from b0_audit import audit

RAW = HERE / 'b0-transfer.jsonl'


def test_archived_transfer():
    report = audit(RAW)
    assert report['pairs'] == 32
    assert ['TD', 0, 3, 'base', 0] in [list(x) for x in report['reference_gap_disagreement']]
    assert set(report['reference_gap_disagreement']) == set(report['reference_missing_null'])


@pytest.mark.parametrize('bad', ['digest', 'residuals', 'null', 'missing', 'duplicate'])
def test_corrupt_or_partial_matrix(tmp_path, bad):
    lines = RAW.read_text().splitlines()
    row = json.loads(lines[2])
    sample = row['rows'][0]
    if bad == 'digest':
        sample['digest'] = 'mismatch'
    if bad == 'residuals':
        sample['gap']['residuals'][0] = 1
    if bad == 'null':
        sample['gap']['crosscheck']['eigenvalues'][0] = 1
    if bad == 'missing':
        row['rows'].pop()
    if bad == 'duplicate':
        row['rows'].append(sample)
    lines[2] = json.dumps(row)
    artifact = tmp_path / RAW.name
    artifact.write_text('\n'.join(lines))
    with pytest.raises((ValueError, KeyError)):
        audit(artifact)
