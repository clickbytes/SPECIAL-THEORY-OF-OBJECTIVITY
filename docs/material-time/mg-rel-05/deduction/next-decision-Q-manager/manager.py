"""Versioned continuation of unchanged native released jobs."""
import argparse
from collections import Counter
import hashlib
import json
import os
import resource
from pathlib import Path
import sys
import time

HERE = Path(__file__).resolve().parent
AUDIT = HERE.parent/'next-decision-Q-audit'
sys.path.insert(0,str(AUDIT))
from audit_once import summarize

def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream,'sha256').hexdigest()


def command(previous, stage, growth_workers, probe_workers, stop_before_probe=False, growth_worker=None):
    if stage=='probe' and stop_before_probe:
        print(json.dumps(dict(event='probe_admission_held',reason='separate corrected full-probe qualification and release')),flush=True)
        raise SystemExit(0)
    args = previous(stage)
    if stage=='growth' and growth_worker is not None:
        args[0]=str(growth_worker)
    if stage in ('growth','probe'):
        index = args.index('--workers') + 1
        args[index] = str(growth_workers if stage=='growth' else probe_workers)
    return args


def pilot_audit(native, campaign, run):
    begin = time.monotonic()
    rows, release = campaign.validate_release(native.HERE/'PILOT-RELEASE.json',campaign.load_plan())
    revision = release['code_sha256']
    check,report = summarize(rows,revision,campaign.state,campaign.check_output,campaign.sha(campaign.PLAN))
    audit_path = native.HERE/'campaign-audit.json'
    status_path = native.HERE/'campaign-status.json'
    campaign.atomic(audit_path,check)
    if check['errors'] or check['checked'] != report['counts'].get('COMPUTED',0):
        raise RuntimeError('one-pass native audit mismatch')
    campaign.atomic(status_path,report)
    run(['audit_e1_depth.py'])
    from gap_screen import inventory
    screen_path = native.HERE/'e6-gap-screen.json'
    campaign.atomic(screen_path,inventory(rows,campaign))
    remaining = Counter()
    for row in rows:
        path=campaign.state_path(row)
        state=json.loads(path.read_text())['status'] if path.exists() else 'PENDING'
        if state in ('CORRUPT','STALE','FAILED'):
            raise RuntimeError(f"review {row['id']} before further admissions")
        if state=='PENDING':
            remaining[native.phase(row)] += 1
    if sum(remaining.values()) != report['counts'].get('PENDING',0):
        raise RuntimeError('pending split mismatch')
    print(json.dumps(dict(event='one_pass_audit',seconds=time.monotonic()-begin,
                          checked=check['checked'])),flush=True)
    return native.choose(remaining),sum(remaining.values()),dict(remaining),[
        audit_path,status_path,native.HERE/'e1-depth-audit.json',screen_path]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo',type=Path,required=True)
    parser.add_argument('--growth-workers',type=int,choices=(1,2,3),default=3)
    parser.add_argument('--probe-workers',type=int,choices=(1,2,3),default=1)
    parser.add_argument('--audit-only',action='store_true')
    parser.add_argument('--stop-before-probe',action='store_true')
    parser.add_argument('--variant-growth-worker',type=Path)
    args=parser.parse_args()
    site=args.repo.resolve()/'docs/material-time/mg-rel-05'
    if not (site/'PILOT-RELEASE.json').is_file():
        raise ValueError('native pilot worktree required')
    os.environ.update(OPENBLAS_NUM_THREADS='1',MKL_NUM_THREADS='1',OMP_NUM_THREADS='1')
    resource.setrlimit(resource.RLIMIT_AS,(3*1024**3,)*2)
    sys.path.insert(0,str(site))
    import continue_pilot as native
    import campaign
    import window_evidence
    assert native.HERE==site and campaign.HERE==site and window_evidence.HERE==site
    variant_worker=args.variant_growth_worker.resolve() if args.variant_growth_worker else None
    if variant_worker and not (variant_worker.parent/'variant_trap.py').is_file():
        raise ValueError('versioned variant trap augmentation source required')
    original_command=native.command
    original_audit=native.audit
    original_archive=window_evidence.archive
    native.command=lambda stage: command(original_command,stage,args.growth_workers,args.probe_workers,args.stop_before_probe,variant_worker)
    native.audit=lambda history,run: original_audit(history,run) if history else pilot_audit(native,campaign,run)

    def archive(summary, paths, directory, stamp):
        provenance=dict(wrapper_sha256=digest(Path(__file__)),single_pass_sha256=digest(AUDIT/'audit_once.py'),
                        growth_workers=args.growth_workers,probe_workers=args.probe_workers,stop_before_probe=args.stop_before_probe)
        if variant_worker:
            provenance.update(variant_growth_worker_sha256=digest(variant_worker),
                              variant_trap_sha256=digest(variant_worker.parent/'variant_trap.py'))
            verifier=variant_worker.parent/'variant_verify.py'
            if verifier.is_file():
                provenance['variant_verify_sha256']=digest(verifier)
        original_archive(dict(summary,manager=provenance),paths,directory,stamp)

    window_evidence.archive=archive
    sys.argv=[sys.argv[0],'pilot']+(['--audit-only'] if args.audit_only else [])
    native.main()

if __name__=='__main__':
    main()
