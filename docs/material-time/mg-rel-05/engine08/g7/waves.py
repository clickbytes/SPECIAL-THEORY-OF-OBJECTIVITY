"""Linux only. Two dedicated processes in independent temporary roots."""
from pathlib import Path
import subprocess
import time
import json
import sys
import os
import resource
import tempfile
import hashlib

HERE = Path(__file__).resolve().parent
BASE = HERE.parent.parent
sys.path.insert(0,str(HERE.parent))
sys.path.insert(0, str(BASE))


def available_kib():
    return int(next(x for x in Path('/proc/meminfo').read_text().splitlines()
                    if x.startswith('MemAvailable:')).split()[1])


def launch(mode):
    minimum = available_kib()
    if minimum < 11*1024**2:
        raise RuntimeError('reserve insufficient to start')
    start = time.monotonic()
    with tempfile.TemporaryDirectory() as temp:
        dest = Path(temp)
        jobs = []
        for grammar, root in [('TD', 0), ('B', 1)]:
            out = dest / grammar
            with out.open('wb') as stream:
                jobs.append((subprocess.Popen([sys.executable, __file__, mode, grammar, str(root)], stdout=stream), out))
        peak = 0
        while any(p.poll() is None for p, _ in jobs):
            minimum = min(minimum, available_kib())
            if minimum < 7*1024**2:
                for p, _ in jobs:
                    if p.poll() is None:
                        p.terminate()
                    p.wait()
                raise RuntimeError('memory reserve low')
            rss = 0
            for p, _ in jobs:
                try:
                    rss += int(Path(f'/proc/{p.pid}/statm').read_text().split()[1]) * os.sysconf('SC_PAGE_SIZE') // 1024
                except (FileNotFoundError, ProcessLookupError, IndexError):
                    pass
            peak = max(peak, rss)
            time.sleep(.025)
        if any(p.wait() for p, _ in jobs):
            raise RuntimeError('worker failed')
        return dict(minimum_available_kib=minimum, wall_s=time.monotonic()-start, sampled_pair_peak_kib=peak,
                    runs=[json.loads(path.read_text()) for _, path in jobs])


def worker(mode, grammar, root):
    import b0_transfer
    if mode == 'fast':
        import verified
        b0_transfer.install = verified.install
    with tempfile.TemporaryDirectory() as temp:
        return b0_transfer.trial(Path(temp), grammar, int(root), mode, 0, 7)


if __name__ == '__main__':
    resource.setrlimit(resource.RLIMIT_AS, (3 * 1024**3,) * 2)
    os.environ.update(OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1', MKL_NUM_THREADS='1')
    if sys.argv[1] != 'fast':
        raise ValueError('unsupported mode')
    result = launch(sys.argv[1]) if len(sys.argv) == 2 else worker(*sys.argv[1:])
    print(json.dumps(result, indent=2, allow_nan=False))
