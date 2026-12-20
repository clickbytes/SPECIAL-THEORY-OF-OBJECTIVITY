"""Versioned triangle recovery for invariant parity and guarded numerical gap."""
import argparse
import json
from pathlib import Path
from unittest.mock import patch

import full_probe
import verified_relaxation

HERE=Path(__file__).resolve().parent
FAILED=HERE/'evidence/case4-base-gap_only.receipt.json'
FAILED_HASH='03c34396351f2361b660c8aa78b32429bdfbfa170445dc04a84faed42f3c0d70'


def run(root,case,mode,output):
    if case not in (4,5) or mode not in ('cached','gap_only'):
        raise ValueError('triangle guarded scope only')
    if full_probe.sha(FAILED)!=FAILED_HASH:
        raise ValueError('prior resource failure hash mismatch')
    prior=json.loads(FAILED.read_bytes())
    if prior['status']!='FAILED' or 'SUPERLU_MALLOC' not in prior['reason']:
        raise ValueError('prior resource failure mismatch')
    original_manifest=full_probe.code_manifest
    original_gap=verified_relaxation.verified_gap
    def manifest(which):
        value=original_manifest(which)
        for path in (Path(__file__).resolve(),HERE/'TRIANGLE-GUARD-ADDENDUM.md',FAILED):
            value['files'][str(path.relative_to(full_probe.LAB))]=full_probe.sha(path)
        value['gap_policy']='guarded_N02' if mode=='cached' else 'preheld_reference_resource_triage'
        return value
    def gap(n,edges):
        if mode=='gap_only':
            return dict(status='WITHHELD_INDEX',gap=None,attempt_status='NOT_RUN_RESOURCE_TRIAGE',
                        prior_reference_failure_sha256=FAILED_HASH)
        try:
            return original_gap(n,edges)
        except Exception as error:
            return dict(status='WITHHELD_INDEX',gap=None,attempt_status='FAILED_SOLVER',reason=repr(error))
    with patch.object(full_probe,'code_manifest',manifest),patch.object(verified_relaxation,'verified_gap',gap):
        result=full_probe.run(root,case,'base',mode,output)
    return result


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',required=True)
    p.add_argument('--case',type=int,choices=(4,5),required=True)
    p.add_argument('--mode',choices=('cached','gap_only'),required=True)
    p.add_argument('--output',required=True)
    a=p.parse_args()
    run(a.root,a.case,a.mode,a.output)
