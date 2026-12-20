"""One common untreated stream per history/replicate. No queue access."""
from pathlib import Path
from contextlib import contextmanager
import ctypes
import subprocess
import sys
import tempfile
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[0]))
from evidence import SNAP
from B1.check import deletion

PILOT = 0x4e394250
MAIN = 0x4e394249


@contextmanager
def build():
    ptr = np.ctypeslib.ndpointer
    i,d,u = [ptr(dtype=t,flags='C_CONTIGUOUS') for t in (np.int32,np.float64,np.uint8)]
    with tempfile.TemporaryDirectory() as temp:
        path = Path(temp)/'tree.so'
        subprocess.run(['g++','-std=c++17','-O3','-fPIC','-shared',str(HERE/'tree.cpp'),'-o',str(path)],check=True)
        lib = ctypes.CDLL(str(path))
        lib.control.argtypes = [ctypes.c_int,i,u,i,d,d,d,u]
        lib.contract.argtypes = [ctypes.c_int,i,u,ctypes.c_int,i,ptr(dtype=np.int64,flags='C_CONTIGUOUS')]
        lib.control.restype = lib.contract.restype = None
        yield lib


def load(h,r,archive):
    k = f'h{h}_r{r}_g3_'
    cuts,rows = [],0
    for j,arm in enumerate(('local','far')):
        edges = archive[k+arm+'_passive_edges'].tolist()
        for i,(u,v,left) in deletion(edges)[1].items():
            vertices = set(left)
            inside = [i for i,(a,b) in enumerate(edges) if a in vertices and b in vertices]
            assert u==2*len(inside)+1
            cuts.extend((j,i,u,len(inside),*inside))
            rows += 1
    return (archive[k+'control_edges'],archive[k+'control_tags'],rows,np.array(cuts,dtype=np.int32))


def streams(ns,h,k):
    targets = np.arange(216,6**7,5,dtype=np.int32)
    def rng(stream):
        return np.random.default_rng(np.random.SeedSequence([ns,h,k,stream]))
    return (rng(0).integers(targets,dtype=np.int32),
            *(rng(s).random(len(targets)) for s in (1,2,3)))


def replay(lib,state,draws,gens=(6,7)):
    edges,tags,n,cuts = state
    slots = draws[0]
    births = np.empty(len(slots),dtype=np.uint8)
    lib.control(len(slots),edges,tags,*draws,births)
    output = np.empty((len(gens),4),dtype=np.int64)
    for i,g in enumerate(gens):
        steps = (6**g-216)//5
        assert steps<=len(slots)
        lib.contract(steps,slots,births,n,cuts,output[i])
    return births,output


def estimates(scores):
    delta = (scores[...,2:]-scores[...,:2]).astype(float)
    m = np.array([6**6,6**7],dtype=float)
    delta[...,0] /= m
    delta[...,1] /= 2*m*m
    return delta
