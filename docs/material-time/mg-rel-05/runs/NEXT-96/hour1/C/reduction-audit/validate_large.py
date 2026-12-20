"""Recount all 128 g6 and 20 paired assisted records with guarded v2."""
from pathlib import Path
import tempfile
import json
import csv
import numpy as np
from guard import GuardedReducer,Q
from large import HERE,core,sha,streams,BASE


def main(factory=GuardedReducer):
    checks = []
    failures = []
    samples = []
    full = json.loads((Q/'result.json').read_text())
    assisted = json.loads((Q/'assisted-result.json').read_text())
    assert len(full['fresh'])==128 and not full['failed'] and len(assisted['rows'])==20
    work = [(row,{'full':row}) for row in full['fresh']]
    work.extend((row,{key:row[key] for key in ('long_double','assisted')}) for row in assisted['rows'])
    with (Q.parents[1]/'B/B3/continuations.csv').open() as f:
        hashes = {(int(r['history']),int(r['root'])):r for r in csv.DictReader(f)
                  if r['repeat']=='0' and r['g']=='7'}
    with tempfile.TemporaryDirectory() as tmp,core.build() as lib,np.load(BASE/'snapshots.npz',allow_pickle=False) as archive:
        hi = factory(Q/'elimination.cpp',tmp)
        for row,methods in work:
            g,h,r,arm = (row[k] for k in ('g','h','root','arm'))
            key = f'h{h}_r{r}_g3_'
            draws = streams(h) if g==6 else core.streams(core.MAIN,h,0)
            births = np.empty(len(draws[0]),np.uint8)
            lib.control(len(births),archive[key+'control_edges'],archive[key+'control_tags'],*draws,births)
            if g==6:
                original = json.loads((HERE.parent/f'continuation/records/h{h:02d}.json').read_text())['record']
                assert sha(draws[0])==original['slot_sha256']
                assert sha(births)==original['records'][r]['births_sha256']
            else:
                assert sha(draws[0])==hashes[h,r]['slots_sha256']
                assert sha(births)==hashes[h,r]['untreated_births_sha256']
            old = archive[key+arm+'_edges']
            slots = np.r_[np.zeros(43,np.int32),draws[0]]
            bits = np.r_[np.zeros(43,np.uint8),births]
            for label,info in methods.items():
                lo,up = info['lower'],info['upper']
                c,p = hi.count(slots,bits,43,old,lo)
                d,q = hi.count(slots,bits,43,old,up)
                item = dict(g=g,h=h,r=r,arm=arm,method=label,lower=c,upper=d,
                            min_pivot=min(p,q),reference_inside=lo<row['reference']<up)
                checks.append(item)
                if c!=1 or d is None or d<2 or not item['reference_inside']:
                    failures.append(item)
            if ('assisted' in methods and (g,h,r) in ((6,1,0),(7,12,0))):
                try:
                    bracket = hi.gap(slots,bits,43,old)
                    del bracket['seconds']
                    assert bracket['lower']<row['reference']<bracket['upper']
                    samples.append(dict(g=g,h=h,r=r,arm=arm,**bracket))
                except (ArithmeticError,AssertionError) as err:
                    failures.append(dict(g=g,h=h,r=r,arm=arm,error=str(err)))
    print(json.dumps(dict(brackets=len(checks),failures=failures,reruns=samples,checks=checks),indent=2))


if __name__=='__main__':
    main()
