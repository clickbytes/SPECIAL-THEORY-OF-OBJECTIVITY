"""Summarize matching and anisotropy separately across independent realizations."""
import json
import numpy as np
from statistics import mean, stdev
from plane import control

control()
rows=[json.loads(s) for p in ['plane.jsonl','large.jsonl'] for s in open(p)]
print('records',len(rows),'max residual',max(r['residual'] for r in rows),
      'max energy discrepancy',max(r['energy_error'] for r in rows))
print('L motif_D_translation motif_D_memory mean(D) SD(D) SE(D) mean(A) SD(A) SE(A)')
for n in [12,24,48,96,192,384]:
    block=[r for r in rows if r['n']==n]
    assert [r['rep'] for r in block]==list(range(-2,24))
    assert block[0]['D']<1.e-7 and block[1]['D']>1.e-6
    vals=[r['D'] for r in block[:2]]
    for key in ['D','A']:
        a=[r[key] for r in block[2:]]
        vals.extend((mean(a),stdev(a),stdev(a)/np.sqrt(len(a))))
    print(n,*('%.9g'%v for v in vals))
