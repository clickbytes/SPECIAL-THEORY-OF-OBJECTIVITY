"""Append operational coverage after a successful drained audit, without changing claims."""
import fcntl
import hashlib
import json
from pathlib import Path
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def archive(summary, paths, directory, stamp):
    target = HERE / 'window-evidence'
    target.mkdir(exist_ok=True)
    name = stamp + '.json'
    entry = target / name
    data = dict(summary, timestamp_utc=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
                release_sha256=hashlib.sha256((HERE / 'PILOT-RELEASE.json').read_bytes()).hexdigest(),
                code={f: hashlib.sha256((HERE / f).read_bytes()).hexdigest()
                      for f in ('continue_pilot.py', 'window_evidence.py', 'gap_screen.py')})
    for path in paths:
        raw = path.read_bytes()
        if hashlib.sha256(raw).hexdigest() != summary['hashes'][path.name]:
            raise RuntimeError('report changed while archiving')
        report = json.loads(raw)
        for key in ('records', 'decisions'):
            report.pop(key, None)
        data.setdefault('summaries', {})[path.name] = report
    with (directory / 'index.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        with entry.open('x') as out:
            json.dump(data, out, indent=2, sort_keys=True)
            out.write('\n')
        digest = hashlib.sha256(entry.read_bytes()).hexdigest()
        with (target / 'SHA256SUMS').open('a') as out:
            out.write(f'{digest}  {name}\n')
        identifier = 'MG5-WINDOW-' + stamp
        msg = (f"{summary['lane']} drained audit at {data['timestamp_utc']}, "
               f"{summary['pending']:,} pending. Next stage {summary['stage']}.")
        with (ROOT / 'FINDINGS.md').open('a') as out:
            out.write(f'\n**{identifier} — OPERATIONAL COUNTS.** {msg} '
                      f'[Audit summary]({entry.relative_to(ROOT)}) and '
                      '[method](docs/material-time/mg-rel-05/WINDOWS-839.md). '
                      'Coverage only. Pending counts exclude held-out families.\n')
        with (ROOT / 'docs/material-time.md').open('a') as out:
            out.write(f'\n[{identifier}](material-time/mg-rel-05/window-evidence/{name}) {msg}\n')
