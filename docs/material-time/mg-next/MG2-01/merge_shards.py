"""Merge disjoint operational checkpoints without overwriting conflicting cells."""
import argparse
import hashlib
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('shards',nargs='+')
    args=p.parse_args()
    target=HERE/'results.json'
    data=json.loads(target.read_text())
    known={tuple(row['key']):row for row in data['rows']}
    provenance=data.setdefault('shards',{})
    for name in args.shards:
        path=HERE/name
        raw=path.read_bytes()
        shard=json.loads(raw)
        for row in shard['rows']:
            key=tuple(row['key'])
            if key in known:
                previous=known[key]
                if previous==row:continue
                if previous.get('modes',{}).get('status') in ('PENDING','UNVERIFIED'):
                    # Enrich a partial row only if all other observables match.
                    assert {k:v for k,v in previous.items() if k!='modes'}=={k:v for k,v in row.items() if k!='modes'},key
                    previous['modes']=row['modes']
                    continue
                raise ValueError(f'conflicting duplicate result {key}')
            data['rows'].append(row)
            known[key]=row
        provenance[name]={'sha256':hashlib.sha256(raw).hexdigest(),'row_count':len(shard['rows']),
                          'code_hashes':shard.get('hashes',shard.get('code_sha256')),
                          'stopped_before':shard.get('stopped_before'),'elapsed_seconds':shard.get('elapsed_seconds')}
    data['completed_cells']=len(known)
    data['pending_projector_cells']=[list(k) for k,r in known.items() if r.get('modes',{}).get('status')=='PENDING']
    data['status']='OPEN' if len(known)<data['expected_cells'] or data['pending_projector_cells'] else 'COMPUTED'
    temporary=target.with_suffix('.merge.tmp')
    temporary.write_text(json.dumps(data,allow_nan=False))
    temporary.replace(target)
    print(len(known), 'cells;',len(data['pending_projector_cells']),'partial projector cases')


if __name__=='__main__':main()
