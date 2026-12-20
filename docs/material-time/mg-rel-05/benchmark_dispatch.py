"""Measure scheduler overhead with a fixed ledger and simulated worker results."""
from concurrent.futures import Future
import hashlib
import json
import time
from types import SimpleNamespace
from unittest.mock import patch

import campaign
import campaign_cached as scheduler


class InlinePool:
    def __init__(self, max_workers):
        self.capacity = max_workers

    def __enter__(self):
        return self

    def __exit__(self, *args):
        pass

    def submit(self, worker, *args):
        future = Future()
        future.set_result(worker(*args))
        return future


def main():
    rows, release = scheduler.load_released_rows(campaign.HERE / 'PILOT-RELEASE.json')
    states = {row['id']: 'PENDING' for row in rows}
    growth = [row for row in rows if row['kind'] == 'growth']
    for row in growth[:600]:
        states[row['id']] = 'COMPUTED'
    sequence = []

    def read(row, revision):
        return dict(status=states[row['id']])

    def complete(row, revision):
        sequence.append(row['id'])
        states[row['id']] = 'COMPUTED'
        return dict(id=row['id'], status='COMPUTED')

    def clock():
        return len(sequence)

    def reject_write(*args):
        raise AssertionError('unexpected disk write')

    resources = dict(mem_available_bytes=15 * 1024**3, load1=0, logical_cpus=16)
    with (patch.object(campaign, 'state', read), patch.object(campaign, 'atomic', reject_write),
          patch.object(campaign, 'run_one', complete),
          patch.object(scheduler.runner, 'load_row', lambda path: {'status': 'COMPUTED'}),
          patch.object(scheduler, 'time', SimpleNamespace(monotonic=clock)),
          patch.object(scheduler, 'as_completed', iter)):
        start = time.perf_counter()
        cache = scheduler.schedule_mixed(rows, 4, 100, release['code_sha256'],
                                         pool_factory=InlinePool, emit=lambda line: None,
                                         resource_provider=lambda: resources)
        elapsed = time.perf_counter() - start
    assert len(sequence) == len(set(sequence)) == 100
    print(json.dumps(dict(seconds=elapsed, tasks=len(rows), audit=cache.last_full_audit,
                          order_sha256=hashlib.sha256(json.dumps(sequence).encode()).hexdigest())))


if __name__ == '__main__':
    main()
