"""One independent lane per process. Released jobs only."""
import argparse
from collections import Counter
import fcntl
import hashlib
import json
import os
from pathlib import Path
import resource
import select
import shutil
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
HISTORY = HERE.parent / 'mg-rel-04'
RELEASE = ['--release-manifest', 'PILOT-RELEASE.json']


def phase(row):
    if row['kind'] == 'probe':
        return 'probe'
    if row['kind'] == 'growth' and row['experiments'] == ['E5']:
        return 'growth'
    return 'mixed'


def choose(counts):
    return next((k for k in ('mixed', 'growth', 'probe') if counts.get(k)), 'done')


def command(stage):
    if stage == 'history':
        return ['depth_historical.py', 'run', '--scope', 'full', '--workers', '2']
    if stage == 'mixed':
        return ['campaign_cached.py', 'run', *RELEASE, '--mode', 'mixed', '--workers', '4']
    if stage in ('growth', 'probe'):
        return ['campaign_cached.py', 'run', *RELEASE, '--mode', 'standard',
                '--experiment', 'E5', '--kind', stage, '--workers', '1']
    raise ValueError(stage)


def audit(history, run):
    if history:
        run(['depth_historical_audit.py'])
        path = HISTORY / 'depth-historical-audit.json'
        doc = json.loads(path.read_text())
        pending = doc['counts'].get('pending', 0)
        return ('history' if pending else 'done', pending, doc['counts'], [path])
    run(['campaign_cached.py', 'validate', *RELEASE])
    run(['campaign.py', 'audit', *RELEASE])
    run(['campaign.py', 'report', *RELEASE])
    run(['audit_e1_depth.py'])
    paths = [HERE / name for name in ('campaign-status.json', 'campaign-audit.json', 'e1-depth-audit.json')]
    status, check = [json.loads(p.read_text()) for p in paths[:2]]
    if check['errors'] or check['checked'] != status['counts'].get('COMPUTED', 0):
        raise RuntimeError('pilot audit mismatch')
    import campaign
    rows, _ = campaign.validate_release(HERE / RELEASE[-1], campaign.load_plan())
    from gap_screen import inventory
    screen_path = HERE / "e6-gap-screen.json"
    campaign.atomic(screen_path, inventory(rows, campaign))
    paths.append(screen_path)
    remaining = Counter()
    for row in rows:
        path = campaign.state_path(row)
        state = json.loads(path.read_text())['status'] if path.exists() else 'PENDING'
        if state in ('CORRUPT', 'STALE', 'FAILED'):
            raise RuntimeError(f"review {row['id']} before further admissions")
        if state == 'PENDING':
            remaining[phase(row)] += 1
    if sum(remaining.values()) != status['counts'].get('PENDING', 0):
        raise RuntimeError('pending split mismatch')
    return choose(remaining), sum(remaining.values()), dict(remaining), paths


def wait_initial(pid, history):
    try:
        fd = os.pidfd_open(pid)
    except ProcessLookupError:
        return
    try:
        expected = b'depth_historical.py' if history else b'campaign_cached.py'
        if expected not in Path(f'/proc/{pid}/cmdline').read_bytes().split(b'\0'):
            raise ValueError('wrong initial scheduler PID')
        select.select([fd], [], [])
    finally:
        os.close(fd)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('lane', choices=['history', 'pilot'])
    parser.add_argument('--wait-pid', type=int)
    parser.add_argument('--audit-only', action='store_true')
    args = parser.parse_args()
    history = args.lane == 'history'
    base = HISTORY if history else HERE
    directory = Path(subprocess.check_output(['git', 'rev-parse', '--absolute-git-dir'],
                                             cwd=HERE, text=True).strip()) / 'mg-rel-windows'
    directory.mkdir(exist_ok=True)
    lock = (directory / (args.lane + '.lock')).open('a')
    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    resource.setrlimit(resource.RLIMIT_AS, (3 * 1024**3,) * 2)
    os.environ.update(OPENBLAS_NUM_THREADS='1', MKL_NUM_THREADS='1', OMP_NUM_THREADS='1')
    if args.wait_pid:
        wait_initial(args.wait_pid, history)
    last = None
    stalls = 0
    while True:
        stamp = f'{args.lane}-{time.time_ns()}'
        log = directory / (stamp + '.log')

        def run(argv):
            with log.open('a') as out:
                subprocess.run([sys.executable, '-u', *argv], cwd=base,
                               stdout=out, stderr=subprocess.STDOUT, check=True)

        if history:
            subprocess.run(['sha256sum', '--quiet', '-c', 'SOURCE-MANIFEST.sha256'],
                           cwd=base, check=True)
        stage, pending, counts, paths = audit(history, run)
        summary = dict(lane=args.lane, stage=stage, pending=pending, counts=counts,
                       hashes={p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                       log=log.name)
        print(json.dumps(summary), flush=True)
        tmp = directory / (stamp + '.tmp')
        tmp.write_text(json.dumps(summary, indent=2) + '\n')
        tmp.replace(directory / (stamp + '.json'))
        if not args.audit_only:
            from window_evidence import archive
            archive(summary, paths, directory, stamp)
        if args.audit_only or stage == 'done' or (directory / 'PAUSE').exists():
            break
        stalls = stalls + 1 if pending == last else 0
        if stalls >= 2:
            raise RuntimeError('two windows without progress, inspect logs and resources')
        if shutil.disk_usage(base).free < 15 * 1024**3:
            raise RuntimeError('less than 15 GiB free')
        last = pending
        while True:
            if (directory / 'PAUSE').exists():
                return
            available = int(next(x for x in Path('/proc/meminfo').read_text().splitlines()
                                 if x.startswith('MemAvailable:')).split()[1])
            if available >= 7 * 1024**2 and os.getloadavg()[0] <= (os.cpu_count() or 1) - 4:
                break
            time.sleep(30)
        run([*command(stage), '--budget', '900'])


if __name__ == '__main__':
    main()
