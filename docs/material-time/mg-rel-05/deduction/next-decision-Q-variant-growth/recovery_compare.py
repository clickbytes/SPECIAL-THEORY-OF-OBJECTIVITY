"""Read-only comparison of archived native failed/blocked states against recovered native outputs."""
import argparse
import hashlib
import json
from pathlib import Path
from collections import Counter


def sha(path):
    with path.open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--repo',type=Path,required=True)
    parser.add_argument('--failure-receipt',type=Path,required=True)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    site=args.repo.resolve()/'docs/material-time/mg-rel-05'
    origin=json.loads(args.failure_receipt.read_text())
    summary=Counter();details=[]
    for item in origin['records']:
        identifier=item['id']
        state=site/'state'/(hashlib.sha256(identifier.encode()).hexdigest()+'.json')
        previous=args.failure_receipt.parent/item['file']
        assert sha(previous)==item['state_sha256']
        current=json.loads(state.read_bytes()) if state.exists() else {'status':'PENDING'}
        result=dict(id=identifier,prior=item['status'],current=current['status'])
        summary[item['status']+'->'+current['status']]+=1
        if item['status']=='FAILED' and current['status']=='COMPUTED':
            assert current['id']==identifier and current['code_sha256']==json.loads(previous.read_bytes())['code_sha256']
            manifested={r['path']:r for r in current['output_manifest']}
            for artifact in item['partial_artifacts']:
                path=site/artifact['path']
                assert path.stat().st_size==artifact['size'] and sha(path)==artifact['sha256']
                assert manifested[artifact['path']]==artifact
            augmented=current['output'].get('variant_trap_augmentation',[])
            assert len(augmented)==4 and all(name in manifested for name in augmented)
            for name in augmented:
                path=site/name
                row=json.loads(path.read_bytes())
                assert row['schema']=='mgrel05.variant-trap-audit-v1' and row['legacy_metrics_status']=='BLOCKED'
                assert sha(path)==manifested[name]['sha256']
            result.update(unchanged_original_artifacts=len(item['partial_artifacts']),added_trap_artifacts=augmented,
                          state_sha256=sha(state))
        if item['status']=='BLOCKED' and current['status']!='BLOCKED':
            archives=list(state.parent.glob(state.name+'.recovery*.json'))
            assert any(json.loads(p.read_bytes())==json.loads(previous.read_bytes()) for p in archives),identifier
            result['archived_blocked_version']=True
        details.append(result)
    args.output.write_text(json.dumps(dict(transitions=dict(summary),details=details),indent=2,allow_nan=False)+'\n')
    print(json.dumps(dict(summary),indent=2))

if __name__=='__main__':main()
