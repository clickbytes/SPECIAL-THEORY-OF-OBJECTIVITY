from collections import Counter
import json
from pathlib import Path
import sys

import pytest

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
import continue_pilot as driver
from gap_screen import screen


def test_disjoint_phase_order():
    counts = Counter(driver.phase(json.loads(line)) for f in ('tasks.jsonl', 'tasks-addendum.jsonl')
                     for line in (HERE / f).read_text().splitlines())
    assert counts == {'mixed': 9296, 'growth': 704, 'probe': 7680}
    for stage in ('mixed', 'growth', 'probe'):
        assert driver.choose(counts) == stage
        assert 'PILOT-RELEASE.json' in driver.command(stage)
        counts.pop(stage)
    assert driver.choose(counts) == 'done'
    with pytest.raises(ValueError):
        driver.command('confirm')


def test_detect_omitted_null():
    rows = [json.loads(line) for line in (HERE / 'b0-transfer.jsonl').read_text().splitlines()[1:]]
    counts = Counter(screen(row['gap']) for batch in rows if batch['mode'] == 'reference'
                     for row in batch['rows'])
    assert counts['MISSING_NULL'] == 16
    assert sum(counts.values()) == 32


def test_withhold_incomplete_and_inconsistent():
    gap = dict(status='COMPUTED', eigenvalues=[0., .5], gap=.5, residuals=[0., 0.], relaxation_time=2.)
    assert screen(gap) == 'NEEDS_INDEPENDENT_CHECK'
    assert screen(None) == 'NO_GAP'
    assert screen(dict(gap, residuals=[0., 1e-6])) == 'RESIDUAL'
    assert screen(dict(gap, eigenvalues=[float('nan'), .5])) == 'INVALID'
    assert screen(dict(gap, gap=.1)) == 'INVALID'
