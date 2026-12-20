"""Reconcile B root 1 across g3-g6 and previously archived g3/g4 data."""
import json
import math
import sys
from pathlib import Path


def audit(folder):
    archive = Path(__file__).with_name('b0-transfer.jsonl')
    with archive.open() as stream:
        next(stream)
        archived, = [r for r in map(json.loads, stream) if r['grammar']=='B' and
                     r['root']==1 and r['mode']=='fast' and r['repeat']==0]
    prior = {(r['g'], r['tag']):r['digest'] for r in archived['rows']}
    data = {}
    for mode in ('reference','fast'):
        record = json.loads((folder / f'b0-large-B1-{mode}.json').read_text())
        if (record['grammar'],record['root'],record['mode']) != ('B',1,mode):
            raise ValueError('unexpected fixture')
        data[mode] = {(r['g'],r['tag']):r for r in record['rows']}
        if len(record['rows'])!=8 or len(data[mode])!=8:
            raise ValueError('incomplete or duplicate cells')
    results = []
    for g in range(3,7):
        for tag in ('base','10'):
            key = g, tag
            ref, fast = data['reference'][key], data['fast'][key]
            for field in ('digest','graph','metadata','event','growth'):
                if ref[field]!=fast[field]:
                    raise ValueError((key,field))
            if key in prior and prior[key]!=fast['digest']:
                raise ValueError((key,'unmatched archived g3/g4'))
            if (fast['metadata']!=('VERIFIED' if tag=='base' else 'BLOCKED_TRANSFER')
                    or fast['event']!='BLOCKED_COST_NOT_RELEASED' or fast['growth']!='COMPUTED'):
                raise ValueError((key,'unexpected nested status'))
            gap = fast['gap']
            for record in gap, gap['crosscheck']:
                if (record['status']!='COMPUTED' or abs(record['eigenvalues'][0])>=1e-12
                        or not max(record['residuals'])<min(1e-10,record['gap']*1e-4)
                        or not math.isclose(record['gap'],gap['gap'],rel_tol=1e-7)):
                    raise ValueError((key,'unverified fast gap'))
            native = ref['gap']
            status = native['status']
            if status=='COMPUTED':
                if abs(native['eigenvalues'][0])>=1e-12:
                    status='MISSING_NULL'
                elif not math.isclose(native['gap'],gap['gap'],rel_tol=1e-5):
                    status='DISAGREEMENT'
            results.append(dict(g=g,tag=tag,reference=status,fast_gap=gap['gap'],
                                ratio=ref['seconds']/fast['seconds']))
    return results


if __name__ == '__main__':
    print(json.dumps(audit(Path(sys.argv[1])), indent=2))
