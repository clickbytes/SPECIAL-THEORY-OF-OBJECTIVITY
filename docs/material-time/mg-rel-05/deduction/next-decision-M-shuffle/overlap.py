"""Audit only known family50 task metadata before any new measurement."""
from collections import Counter
import json
from pathlib import Path
HERE=Path(__file__).resolve().parent
LAB=HERE.parents[1]
def main():
    rows=[json.loads(line) for name in ('tasks.jsonl','tasks-addendum.jsonl') for line in (LAB/name).read_text().splitlines()]
    out={}
    for exp in ('E1','E3'):
        selected=[r for r in rows if r['task']['family']==50 and exp in r.get('experiments',[])]
        c=Counter((r['kind'],r['task']['kernel'],r['task'].get('match_kernel') or '-') for r in selected)
        out[exp]=dict(tasks=len(selected),counts={'/'.join(k):v for k,v in sorted(c.items())})
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
