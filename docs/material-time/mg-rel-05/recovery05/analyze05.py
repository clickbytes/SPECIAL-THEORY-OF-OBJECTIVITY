"""Re-use REC04 inference under the REC05 prespecified sample and seed."""
import hashlib
import json
from pathlib import Path
import sys
HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from recovery04.analysis import analyze


def compute(rows):
    slots = {}
    for r in rows:
        if r['g'] == 3 and r['arm'] in ('local','far'):
            edges = {}
            for s in r['switch_info']['switches']:
                for i,old,new in zip(s['slots'],s['removed'],s['added'],strict=True):
                    if i in edges or old[0] != new[0] or old[1] == new[1]:
                        raise ValueError('slot or orientation mismatch')
                    edges[i] = old
            if len(edges)!=20:
                raise ValueError('wrong footprint')
            key = (r['history'],r['root'])
            if slots.setdefault(key,edges)!=edges:
                raise ValueError('unmatched deletions')
    return analyze(rows,seed=202612208,switches=10)


if __name__ == '__main__':
    data = (HERE/'observations.json').read_bytes()
    report = compute(json.loads(data))
    report['input_sha256'] = hashlib.sha256(data).hexdigest()
    (HERE/'analysis.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
    for k,v in report['primary'].items():
        print(k,{a:b for a,b in v.items() if a!='log_deltas'})
    print(report['inserted_hops'])
