"""Simulate interruption at the last rename of a fast scratch probe."""
import json
import tempfile
from pathlib import Path
from unittest.mock import patch

from b0_transfer import trial
import scaling


def verify(scratch):
    rename = Path.replace
    destination = []

    def interrupted(source, target):
        if source.name == 'g3-probe-base.json.tmp':
            destination.append(Path(target))
            raise InterruptedError('Injected failure before atomic publication')
        return rename(source, target)

    with patch.object(Path, 'replace', interrupted), patch.object(
            scaling, '_tag_geometry_correlation', scaling._tag_geometry_correlation):
        try:
            trial(scratch, 'TD', 0, 'fast', 0, 3)
        except InterruptedError:
            pass
        else:
            raise AssertionError('missing interruption')
    target, = destination
    temporary = target.with_suffix('.json.tmp')
    if target.exists() or not temporary.is_file():
        raise AssertionError('unexpected pre-recovery visibility')
    temporary.write_text('{broken')
    recovered = trial(scratch, 'TD', 0, 'fast', 0, 3)
    if temporary.exists() or not target.exists():
        raise AssertionError('unexpected recovery files')
    with Path(__file__).with_name('b0-transfer.jsonl').open() as stream:
        next(stream)
        next(stream)
        expected = json.loads(next(stream))['rows'][:2]
    for actual, ref in zip(recovered['rows'], expected, strict=True):
        if actual['digest'] != ref['digest'] or actual['gap'] != ref['gap']:
            raise AssertionError('recovery disagreement')
    print('PASS: no partial publication, corrupt temporary file replaced, both recovered probes match')


if __name__ == '__main__':
    with tempfile.TemporaryDirectory() as folder:
        verify(Path(folder))
