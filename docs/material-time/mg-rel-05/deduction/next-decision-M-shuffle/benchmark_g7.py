"""Reproduce the known family50 g7 F64-only resource benchmark."""
import json
import resource
import time
from experiment import FreshTask,streams,grow,diagnostics

def main():
    task=FreshTask(50,201,0,'candidate')
    draw,accept,ages=streams(task,7)
    a=time.monotonic()
    events,graphs=grow(task,draw,accept,{46656,279936})
    gs=time.monotonic()-a
    out=[]
    for M,edges,tags in graphs:
        g=6 if M==46656 else 7
        a=time.monotonic()
        result=diagnostics(task,g,edges,rank=False,audit=False)
        out.append(dict(g=g,seconds=time.monotonic()-a,F64=result['10']['F64']))
    print(json.dumps(dict(growth_seconds=gs,diagnostics=out,RSS_kib=resource.getrusage(0).ru_maxrss),indent=2))
if __name__=='__main__':main()
