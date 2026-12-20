"""Reproduce the 16 g3 controls through the native REC growth implementation."""
from pathlib import Path
import gzip
import json
import sys
import numpy as np
from collections import Counter

HERE=Path(__file__).resolve().parent
LAB=HERE.parents[4]
sys.path.insert(0,str(LAB))
from recovery01.experiment import Draws, Growth


def verify():
    rows=json.loads((HERE/'pilot.json').read_text())['records']
    traces=json.loads(gzip.decompress((HERE/'trace.json.gz').read_bytes()))
    assert len(rows)==len(traces)==16
    totals=Counter()
    for i,(record,trace) in enumerate(zip(rows,traces,strict=True)):
        h=i//2+1
        root=i%2
        row=record['row']
        assert trace['h']==row['history']==h and trace['r']==row['root']==root
        rng=[np.random.Generator(np.random.PCG64([0x4e394132,h,s])) for s in range(4)]
        slots=[int(rng[0].integers(1+5*t)) for t in range(43)]
        draws=Draws(np.array(slots),*(stream.random(43) for stream in rng[1:]))
        control=Growth(root)
        control.grow(draws,3)
        assert record['graph']==dict(edges=[list(x) for x in control.edges],tags=control.tags,
                                     slots=slots,births=control.births)
        assert len(trace['proposals'])==row['attempts']<=512
        counts=Counter(p[2] for p in trace['proposals'])
        assert all(row[k]==v for k,v in counts.items())
        assert all(0<=a<=b<=len(trace['orders']) for a,b,status in trace['proposals'])
        totals.update(counts)
    print('16 native g3 controls reproduced',dict(totals))


if __name__=='__main__':
    verify()
