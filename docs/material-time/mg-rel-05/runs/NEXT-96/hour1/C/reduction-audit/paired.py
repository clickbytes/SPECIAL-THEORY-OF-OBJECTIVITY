"""Balanced order timing of v2/v3 on the same h12 g7 trajectories."""
from contextlib import ExitStack
from pathlib import Path
import tempfile
import json
import csv
import time
import numpy as np
from guard import GuardedReducer,checked,Q
from large import HERE,core,sha,streams,BASE
from small import Reducer
from assisted import assisted
from pivot import BlockReducer


def main():
    data = json.loads((Q/'assisted-result.json').read_text())
    rows = []
    failures = []
    with (Q.parents[1]/'B/B3/continuations.csv').open() as f:
        hashes = {(int(r['history']),int(r['root'])):r for r in csv.DictReader(f)
                  if r['repeat']=='0' and r['g']=='7'}
    with ExitStack() as stack:
        lib = stack.enter_context(core.build())
        dirs = [Path(stack.enter_context(tempfile.TemporaryDirectory())) for _ in range(3)]
        source = dirs[2]/'double.cpp'
        source.write_text((Q/'elimination.cpp').read_text().replace('long double','double').replace('1.0L','1.0'))
        start = time.perf_counter()
        high = [GuardedReducer(Q/'elimination.cpp',dirs[0]),BlockReducer(Q/'elimination.cpp',dirs[1])]
        low = Reducer(source,dirs[2])
        compilation = time.perf_counter()-start
        with np.load(BASE/'snapshots.npz',allow_pickle=False) as archive:
            for ref in data['rows']:
                g,h,r,arm = (ref[k] for k in ('g','h','root','arm'))
                if (g,h)!=(7,12):
                    continue
                key = f'h{h}_r{r}_g3_'
                draws = core.streams(core.MAIN,h,0)
                births = np.empty(len(draws[0]),np.uint8)
                lib.control(len(births),archive[key+'control_edges'],archive[key+'control_tags'],*draws,births)
                assert sha(draws[0])==hashes[h,r]['slots_sha256']
                assert sha(births)==hashes[h,r]['untreated_births_sha256']
                old = archive[key+arm+'_edges']
                slots = np.r_[np.zeros(43,np.int32),draws[0]]
                bits = np.r_[np.zeros(43,np.uint8),births]
                for version in ((0,1) if r==0 else (1,0)):
                    try:
                        solver = high[version]
                        start = time.perf_counter()
                        s,b,e = checked(slots,bits,43,old,.5)
                        result = assisted(solver,low,s,b,e)
                        elapsed = time.perf_counter()-start
                        lo,up = result['lower'],result['upper']
                        assert lo<ref['reference']<up and (up-lo)/lo<=1e-7
                        assert solver.count(s,b,43,e,lo)[0]==1
                        assert solver.count(s,b,43,e,up)[0]>=2
                        rows.append(dict(version=version+2,g=g,h=h,r=r,arm=arm,wall_s=elapsed,
                                relative_error=abs(result['gap']/ref['reference']-1),**result))
                    except (ArithmeticError,AssertionError,ValueError,TypeError) as err:
                        failures.append(dict(g=g,h=h,r=r,arm=arm,version=version+2,error=repr(err)))
    print(json.dumps(dict(compile_three_reducers_s=compilation,
        medians={k:float(np.median([r['wall_s'] for r in rows if r['version']==k])) for k in (2,3)},
        failures=failures,rows=rows),indent=2))


if __name__=='__main__':
    main()
