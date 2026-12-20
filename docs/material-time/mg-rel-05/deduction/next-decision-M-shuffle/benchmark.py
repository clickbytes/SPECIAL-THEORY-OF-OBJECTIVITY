import json
import resource
import time
from experiment import *
def main():
    task=FreshTask(50,201,0,'candidate')
    draw,accept,ages=streams(task,6)
    t0=time.monotonic()
    events,graphs=grow(task,draw,accept,{216,1296,7776,46656})
    grow_sec=time.monotonic()-t0
    native=list(runner.growth(task,m.targets_through(4),detailed=False))[-1]
    assert np.array_equal(native[1],graphs[1][1]) and np.array_equal(native[2],events[:len(native[2])])
    out=[]
    for M,edges,tags in graphs[-2:]:
        g=5 if M==7776 else 6
        t0=time.monotonic()
        result=diagnostics(task,g,edges,rank=True,audit=True)
        out.append(dict(g=g,seconds=time.monotonic()-t0,rank_status=result['10'].get('rank16',{}).get('status'),F64=result['10']['F64']))
    print(json.dumps(dict(growth_seconds=grow_sec,diagnostics=out,RSS_kib=resource.getrusage(0).ru_maxrss),indent=2))
if __name__=='__main__':main()
