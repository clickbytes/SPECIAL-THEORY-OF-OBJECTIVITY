"""Archive-only replay plus C2 synthetic scratch benchmark before Q release."""
from kernel import archived,expand,draw,BASE,matrix,evaluate,gaps
from pathlib import Path
import json
import sys
import time
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from capacity import passive,rss


def main():
    start = time.perf_counter()
    with np.load(BASE/'snapshots.npz',allow_pickle=False) as z:
        for h in range(1,33):
            draws = [np.random.default_rng([0x52564335,h,s]) for s in range(4)]
            slots = [draws[0].integers(i) for i in range(1,6**5,5)]
            noise = [gen.random(len(slots))[43:] for gen in draws[1:]]
            for r in range(2):
                start_graph = archived(z,h,r,3)
                for g in (4,5):
                    size = (6**g-216)//5
                    key = f'h{h}_r{r}_g{g}_control_'
                    assert np.array_equal(z[key+'slots'],slots[:43+size])
                    edges,tags,births = expand(*archived(z,h,r,3),slots[43:43+size],
                                               *(v[:size] for v in noise))
                    expected,kind = archived(z,h,r,g)
                    np.testing.assert_array_equal(edges,expected)
                    np.testing.assert_array_equal(tags,kind)
                    np.testing.assert_array_equal(births,z[key+'births'][43:])
    checked = time.perf_counter()-start
    # Same synthetic C2 fixture, with no future cohort draws.
    fake,_ = passive(6)
    prepared = time.perf_counter()
    s = matrix(37326,fake)
    curves,err = evaluate(s,np.arange(8))
    measured = time.perf_counter()
    values = gaps(s)
    finish = time.perf_counter()
    # Test expansion throughput on a synthetic g3 prefix, no REC05 inputs.
    initial,_ = passive(3)
    raw = [list(map(tuple,initial.tolist())) for _ in range(3)]
    length = (6**6-216)//5
    expand(raw,[0]*216,np.arange(length)//2,np.full(length,.9),
           np.full(length,.35),np.full(length,.25))
    result = dict(archived_g4_g5_graphs=384,replay_s=checked,
                  scratch='C2 synthetic TD plus deterministic mock expansion',
                  expand_s=time.perf_counter()-finish,
                  returns_s=measured-prepared,dual_shift_s=finish-measured,
                  values=values,truncation=err,peak_hwm_kib=rss())
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
