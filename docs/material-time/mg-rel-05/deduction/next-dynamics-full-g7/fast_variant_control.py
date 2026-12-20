"""Independent large triangle numerical candidate replay against pinned N02."""
import argparse
import json
from pathlib import Path
import resource
import time

import numpy as np

from fixture import safe_root,write_json,HERE
from full_probe import verify_fixture,code_manifest
from gap_bench import fast_candidate,enforce_resources,headroom
from native import sha,digest


def run(root,case,output):
    enforce_resources();root=safe_root(root)
    if case not in (4,5) or not headroom(root)['ok']:
        raise ValueError('triangle scope or insufficient resource headroom')
    output=Path(output).resolve();output.mkdir(parents=True,exist_ok=True)
    target=output/f'case{case}-fast-variant.json'
    if target.exists():raise ValueError('retain existing fast result')
    start=time.perf_counter()
    _,folder,_,source=verify_fixture(root,case,'base')
    receipt=HERE/'evidence/triangle-guarded'/f'case{case}-base-cached.receipt.json'
    prior=json.loads(receipt.read_bytes());n02=prior['relaxation']
    if prior['status']!='COMPUTED' or prior['identity']['source']!=source or n02['status']!='NUMERIC_INDEX_BRACKET':
        raise ValueError('N02 verified source mismatch')
    snapshot=folder/'g7-base.npz'
    if sha(snapshot)!=source['snapshot_sha256']:
        raise ValueError('source snapshot changed')
    with np.load(snapshot,allow_pickle=False) as arrays:
        n=int(arrays['n']);edges=np.asarray(arrays['edges'],dtype='<i8')
    try:
        fast=fast_candidate(n,edges)
    except Exception as error:
        fast=dict(status='FAILED',reason=repr(error))
    relative=abs(fast['gap']/n02['gap']-1) if fast.get('status')=='NUMERIC_INDEX_BRACKET' else None
    result=dict(case=case,n=n,m=len(edges),source=source,cached_receipt_sha256=sha(receipt),
        code_sha256={str(x.relative_to(HERE)):sha(x) for x in (HERE/'FAST-VARIANT-PROTOCOL.md',Path(__file__).resolve(),HERE/'gap_bench.py')},
        native_dependency_code=code_manifest('cached'),n02_gap=n02['gap'],n02_seconds=n02['seconds'],n02_bracket_sha256=digest(n02['brackets']),
        candidate=fast,relative_difference=relative,status='PARITY_PASS' if relative is not None and relative<=1e-7 else 'HELD',
        peak_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,total_seconds=time.perf_counter()-start)
    if sha(snapshot)!=source['snapshot_sha256']:
        raise ValueError('source snapshot changed during candidate')
    write_json(target,result)
    print(case,result['status'],fast.get('seconds'),result['peak_kib'],relative,flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',required=True);p.add_argument('--case',type=int,choices=(4,5),required=True);p.add_argument('--output',required=True)
    a=p.parse_args();run(a.root,a.case,a.output)
