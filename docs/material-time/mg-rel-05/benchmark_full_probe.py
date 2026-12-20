"""Profile one verified scratch TD snapshot in an isolated CLI process."""
import argparse
import hashlib
import json
import shutil
import tempfile
import time
from contextlib import ExitStack
from pathlib import Path
from unittest.mock import patch

import numpy as np
import mechanisms
import runner
import scaling

FIXTURE = Path(__file__).parent / 'scratch-probe-benchmark'
NAMESPACE = 0xE705A11


def digest(record):
    scientific = {key: value for key, value in record.items()
                  if key not in ('elapsed_seconds', 'software_sha256')}
    return hashlib.sha256(json.dumps(scientific, sort_keys=True, allow_nan=False).encode()).hexdigest()


def timed(function, stats):
    def measure(*args, **kwargs):
        start = time.perf_counter()
        result = function(*args, **kwargs)
        stats['seconds'] += time.perf_counter() - start
        stats['calls'] += 1
        return result
    return measure


def profile(generation, mode):
    task = mechanisms.Task(family=50, history=208, root=0, q=12.34, a=17.89,
                           b=31.23, kernel='candidate', grammar='TD')
    manifest = json.loads((FIXTURE / 'manifest.json').read_text())
    stats = {}
    with tempfile.TemporaryDirectory() as scratch, ExitStack() as stack:
        stack.enter_context(patch.object(runner, 'DATA', Path(scratch)))
        folder = runner.task_folder(task)
        folder.mkdir(parents=True, exist_ok=True)
        for entry in manifest['files']:
            source = FIXTURE / entry['path']
            if hashlib.sha256(source.read_bytes()).hexdigest() != entry['sha256']:
                raise ValueError(f'changed fixture {source.name}')
            if '-probe-' not in source.name:
                shutil.copyfile(source, folder / source.name)
        words = [NAMESPACE, 3, generation, 0]
        stack.enter_context(patch.object(scaling, '_seed_words', return_value=words))
        stack.enter_context(patch.object(scaling, '_rng', return_value=np.random.default_rng([NAMESPACE, *words])))
        correlation = scaling._tag_geometry_correlation
        def scratch_correlation(n, edges, tags, seed=0, **kwargs):
            return correlation(n, edges, tags, seed=NAMESPACE + seed, **kwargs)
        stack.enter_context(patch.object(scaling, '_tag_geometry_correlation', scratch_correlation))
        if mode != 'reference':
            from probe_acceleration import install
            install(stack)
        for name in ('_walk', '_ball_counts', '_sampled_distance_scale', '_contract',
                     '_maximal_matching_map', 'propagation', '_energy_density',
                     '_radius_summary', '_energy_radius_summary', '_relaxation',
                     '_ancestry_summary', 'growing_generation_probe', '_tag_geometry_correlation'):
            stats[name] = dict(seconds=0, calls=0)
            stack.enter_context(patch.object(scaling, name, timed(getattr(scaling, name), stats[name])))
        start = time.perf_counter()
        scaling.job(task, generation, 'base')
        elapsed = time.perf_counter() - start
        record = json.loads(scaling.result_path(task, generation, 'base').read_text())
        peak = next(line for line in Path('/proc/self/status').read_text().splitlines()
                    if line.startswith('VmHWM:'))
        relaxation = record['E6'].pop('relaxation')
        return dict(mode=mode, generation=generation, seconds=elapsed,
                    peak_kib=int(peak.split()[1]), stages=stats, relaxation=relaxation,
                    other_fields_sha256=digest(record), metadata=record['metadata_status'],
                    event_status=record['event_level_dynamics']['status'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('generation', type=int, choices=(5, 6, 7))
    parser.add_argument('mode', choices=('reference', 'fast'))
    args = parser.parse_args()
    print(json.dumps(profile(args.generation, args.mode), indent=2))
