"""One disposable cost pass with 128-bit moments. No retained g9 scores."""
import csv
import ctypes
import io
import json
import math
import os
from pathlib import Path
import resource
import subprocess
import sys
import tempfile
import time
import numpy as np
from scipy.stats import norm,t

HERE=Path(__file__).resolve().parent
B=HERE.parent
sys.path[:0]=[str(B),str(B/'B3'),str(B/'variance')]
from evidence import SNAP,digest,write,receipt
from moments import growth,load
from core import load as control
M=6**9
STEPS=(M-216)//5
NS=0x4e395047


def compile_wide(folder):
    source=(B/'B3/tree.cpp').read_text()
    assert source.count('using I = std::int64_t;')==1
    source=source.replace('using I = std::int64_t;', 'using I = __int128;')
    source+='\nstatic_assert(sizeof(I)==16 && sizeof(Node)==64 && sizeof(Edge)==12 && sizeof(Star)==16);\n'
    target=folder/'wide.cpp'
    target.write_text(source)
    libpath=folder/'wide.so'
    subprocess.run(['g++','-std=c++17','-O3','-fPIC','-shared',str(target),
                    str(B/'g8/direct.cpp'),'-o',str(libpath)],check=True)
    lib=ctypes.CDLL(str(libpath))
    i,d,u,l=[np.ctypeslib.ndpointer(dtype=kind,flags='C_CONTIGUOUS')
             for kind in (np.int32,np.float64,np.uint8,np.int64)]
    lib.control.argtypes=[ctypes.c_int,i,u,i,d,d,d,u]
    lib.contract.argtypes=[ctypes.c_int,i,u,ctypes.c_int,i,ctypes.c_void_p]
    lib.direct.argtypes=[ctypes.c_int,i,i,u,l]
    lib.control.restype=lib.contract.restype=lib.direct.restype=None
    return lib,dict(wide_cpp_sha256=digest(target),shared_object_bytes=libpath.stat().st_size,
                    source_bytes=target.stat().st_size)


def reverse(lib,state,draws,births,g):
    opaque=(ctypes.c_longdouble*4)()
    assert ctypes.sizeof(opaque)==64 and ctypes.addressof(opaque)%16==0
    steps=(6**g-216)//5
    lib.contract(steps,draws[0],births,state[2],state[3],ctypes.byref(opaque))
    raw=bytes(opaque)
    return [int.from_bytes(raw[i:i+16],sys.byteorder,signed=True) for i in range(0,64,16)]


def benchmark():
    if (HERE/'resources.json').exists():
        return json.loads((HERE/'resources.json').read_text())
    resource.setrlimit(resource.RLIMIT_CPU,(120,120))
    assert 0<resource.getrlimit(resource.RLIMIT_AS)[0]<=3*2**30
    assert all(os.environ[k]=='1' for k in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'))
    available=int(next(x.split()[1] for x in open('/proc/meminfo') if x.startswith('MemAvailable:')))
    assert available>=5*1024**2
    # Include room for retained allocations and the smaller independent direct graph.
    vm=int(next(x.split()[1] for x in open('/proc/self/status') if x.startswith('VmSize:')))*1024
    estimate=vm+M*64+M*12+(174+4*STEPS)*16+64*STEPS+512*2**20
    assert estimate<resource.getrlimit(resource.RLIMIT_AS)[0]
    assert M<2**31 and 2*M<2**31
    bound=max(M**3,(STEPS+1)*(2*M)**2*2)
    assert 2**63<bound<2**127
    with tempfile.TemporaryDirectory() as temp,np.load(SNAP) as archive:
        lib,compilation=compile_wide(Path(temp))
        targets=np.arange(216,M,5,dtype=np.int32)
        times=[]
        checks=0
        for h in (12,20):
            start=time.monotonic()
            cpu=time.process_time()
            rng=[np.random.default_rng([NS,h,0,s]) for s in range(4)]
            draws=(rng[0].integers(targets,dtype=np.int32),*(gen.random(STEPS) for gen in rng[1:]))
            validations=[]
            for r in (0,1):
                state=control(h,r,archive)
                births=np.empty(STEPS,dtype=np.uint8)
                lib.control(STEPS,state[0],state[1],*draws,births)
                for g in (7,8,9):
                    val=reverse(lib,state,draws,births,g)
                    assert all(0<=val[i]<=6**g and 0<=val[i+1]<=(6**g)**3 for i in (0,2))
                    if g<9:
                        validations.append((r,g,births,val))
                    del val
            times.append(dict(history=h,seconds=time.monotonic()-start,cpu=time.process_time()-cpu))
            for root,g,born,values in validations:
                for i,arm in enumerate(('local','far')):
                    graph=archive[f'h{h}_r{root}_g3_{arm}_passive_edges']
                    absolute=np.empty(2,dtype=np.int64)
                    lib.direct((6**g-216)//5,graph,draws[0],born,absolute)
                    assert absolute.tolist()==values[2*i:2*i+2]
                    checks+=1
        assert checks==16
    data=dict(available_ram_kib=available,linux_kib={line.split(':')[0]:int(line.split()[1])
              for line in open('/proc/self/status') if line.startswith(('VmPeak','VmHWM'))},
              preflight_bytes=estimate,intermediate_bound=bound,compiler=compilation,
              measured_components='Untreated forward control, reverse g7,g8,g9 passes and g3 source cuts. Independent validation timed separately from projection.',
              paired_times=times,prefix_checks=checks,threads=1,namespace=hex(NS),rows_retained=0)
    write(HERE/'resources.json',data)
    return data


def plan():
    assert digest(HERE/'PROTOCOL.md')=='4026a204385f17e14edd05846347e187dead6e49890d58087864f8ee33727771'
    assert digest(B/'g8/continuations.csv')==json.loads((B/'g8/receipt.json').read_text())['output_sha256']
    assert digest(B/'a3-review/audit.json')==json.loads((B/'a3-review/receipt.json').read_text())['output_sha256']
    assert digest(B/'variance/moments.json')=='4b7497c0a2fc5f721386f3215cbc9ea3fb112cc7452de240ecca6e113ab4687d'
    signs,_=load()
    timing=benchmark()
    summaries=json.loads((B/'variance/moments.json').read_text())['summary']
    prior=json.loads((B/'B2/targets.json').read_text())['targets']
    g8=json.loads((B/'g8/statistics.json').read_text())['cells']
    pairs=json.loads((B/'B1/law-check.json').read_text())['pairs']
    p1,p2,p11=[growth(k,M) for k in (1,2,11)]
    masks=signs.sum(axis=-1)
    h=np.abs(signs).sum(axis=-1)
    var=(masks**2*(p2-p1**2)+h*(p2-p1)).mean(axis=0)/32
    joint=signs[:,0]*signs[:,1]
    upper=((p2-p1*p1)*masks[:,0]*masks[:,1]+(p2-p1)*(joint==1).sum(axis=1)
           -(p2-1)/2*(joint==-1).sum(axis=1)).mean()/32
    variances=[*var,(sum(var)+2*upper)/4]
    target={}
    for i,root in enumerate(('T','D','pooled')):
        initial=[v['delta'] for v in pairs if i==2 or v['root']==i]
        b=p1*np.mean([row['B'] for row in initial])
        z=p11*np.mean([row['Z'] for row in initial])
        u=(z-(2*M+1)*b)/(2*M*M)
        target[root+'_B_over_M']=dict(expected=b/M,sd_per_repeat=math.sqrt(variances[i])/M,
            basis='upper bound' if i==2 else 'analytic')
        cv=max(math.sqrt(summaries[root]['empirical_U_full_repeat']['var'+str(g)])/
               abs(prior[f'{root}_g{g}_U']['expected']) for g in (6,7))
        latest=g8[root+'_U']
        cv=max(cv,math.sqrt(80)*latest['se']/abs(latest['prediction']))
        target[root+'_U']=dict(expected=u,sd_per_repeat=cv*abs(u),basis='empirical proxy')
    grid=[]
    for k in (64,80,96,112,128,160,192,224,256,320,384,512):
        critical=t.ppf(1-.025/6,k-1)
        error=0.
        for cell in target.values():
            width=.05*abs(cell['expected'])*math.sqrt(k)/(1.25*cell['sd_per_repeat'])
            error+=min(1.,2*norm.sf(width-critical))
        grid.append(dict(K=k,approximate_lower_power=max(0.,1-error)))
        if error<=.10:
            break
    seconds=32*1.25*max(x['seconds'] for x in timing['paired_times'])
    cpu=32*1.25*max(x['cpu'] for x in timing['paired_times'])
    result=dict(targets=target,plan_grid=grid,underpowered=bool(grid[-1]['approximate_lower_power']<.90),
                wall_seconds_per_repeat=seconds,cpu_seconds_per_repeat=cpu,
                projected_wall_minutes=grid[-1]['K']*seconds/60,projected_cpu_minutes=grid[-1]['K']*cpu/60,
                decision='NOT_RELEASED',observed_g9_scores=None)
    out=HERE/'prospect.json'
    write(out,result)
    receipt('g9-plan',out,'prospect9.py',[SNAP,HERE/'resources.json',HERE/'PROTOCOL.md',
             B/'B1/law-check.json',B/'B2/targets.json',B/'variance/moments.json',B/'variance/moments.py',
             B/'B3/core.py',B/'B3/tree.cpp',B/'g8/direct.cpp',B/'B3/continuations.csv',B/'B1/check.py',
             B/'g8/statistics.json',B/'g8/receipt.json',B/'g8/continuations.csv',B/'a3-review/receipt.json'],
            dict(disposable_paired_starts=2,independent_prefix_checks=16,inference_repeats=0),
            'Independent g7 and g8 absolute cut checks and 128-bit integer bounds.',
            'Projected conditional resolution only. U variance proxy from g6 through g8.',
            'Projected timing excludes independent audit and I/O. No g9 inference.',
            'Only proceed under separate Q release and fresh namespace.',seeds=hex(NS))
    print(json.dumps(result,indent=2))


if __name__=='__main__':
    plan()
