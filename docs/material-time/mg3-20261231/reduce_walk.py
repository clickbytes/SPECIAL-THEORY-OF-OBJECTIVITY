"""Columns are relative speed spreads, MSE about each own limit and checks."""
import json
rows=[json.loads(line) for line in open('walk.jsonl')]
assert len(rows)==8
print("law start exact_spread mean16 mean65536 SE65536 q05 q50 q95 MSE65536 max_abs_z pass")
for r in rows:
    a=r['rows'][0]
    b=r['rows'][-1]
    z=max(abs(t.get("z",0)) for t in r['rows'])
    print(r['law'],'stationary' if r['stationary'] else 'origin',
          *('%.8g'%u for u in [r['spread'],a['spread'][0],*b['spread'],b['squared'][0]]),
          ('%.5f'%z if r['stationary'] else '-'),r['end_ok'] and z<=5)
    assert r['end_ok'] and z<=5
