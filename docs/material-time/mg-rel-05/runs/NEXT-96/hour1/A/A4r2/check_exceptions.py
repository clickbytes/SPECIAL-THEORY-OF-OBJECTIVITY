"""Post hoc native checks for observed low g6 ratios."""
import json
from verify_replication import HERE, replay


if __name__=='__main__':
    rows=[]
    for h in (118,53,107,26):
        rows.extend(replay(json.loads((HERE/'history'/f'h{h:03d}.json').read_text())['record']))
    text=json.dumps(rows,sort_keys=True,indent=2)+'\n'
    path=HERE/'exception_checks.json'
    if path.exists():
        assert path.read_text()==text
    else:
        tmp=path.with_suffix('.tmp')
        tmp.write_text(text)
        tmp.replace(path)
    print(max(r['error'] for r in rows if r['g']==6))
