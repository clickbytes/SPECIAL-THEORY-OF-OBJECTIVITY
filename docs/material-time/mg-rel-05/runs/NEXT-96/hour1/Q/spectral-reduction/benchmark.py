"""Small generalized spectral reduction; no production scheduler."""
from pathlib import Path
import ctypes
import csv
import hashlib
import json
import subprocess
import sys
import tempfile
import time
import numpy as np
from scipy import sparse
from scipy.linalg import eigvalsh

HERE=Path(__file__).resolve().parent
LAB=HERE.parents[4]
C=HERE.parents[1]/'C/continuation'
sys.path.insert(0,str(C))
import kernel
from execute import streams

class Reducer:
    def __init__(self, path,temp):
        library=Path(temp)/'elimination.so'
        subprocess.run(['g++','-std=c++17','-O3','-shared','-fPIC',str(path),'-o',str(library)],check=True)
        self.lib=ctypes.CDLL(str(library))
        self.fn=self.lib.reduce_inertia
        self.fn.argtypes=[ctypes.c_void_p,ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_double,ctypes.c_void_p,ctypes.POINTER(ctypes.c_double)]
        self.fn.restype=ctypes.c_int

    def count(self,slots,births,cutoff,original,threshold):
        out=np.empty((len(original),3),dtype=np.float64)
        pivot=ctypes.c_double()
        count=self.fn(slots.ctypes.data,births.ctypes.data,len(births),cutoff,threshold,out.ctypes.data,ctypes.byref(pivot))
        if count==-1:
            return None,pivot.value
        if count<0:
            raise ValueError(f'Elimination error {count}')
        n=int(original.max())+1
        mat=np.zeros((n,n))
        u,v=original.T
        np.add.at(mat,(u,u),out[:,0])
        np.add.at(mat,(u,v),out[:,1])
        np.add.at(mat,(v,u),out[:,1])
        np.add.at(mat,(v,v),out[:,2])
        spectrum=eigvalsh(mat)
        guard=16*n*np.finfo(float).eps*max(abs(spectrum))
        if np.min(abs(spectrum))<=guard:
            return None,pivot.value
        return count+int((spectrum<0).sum()),pivot.value

    def gap(self,slots,births,cutoff,original):
        slots=np.ascontiguousarray(slots,dtype=np.int32)
        births=np.ascontiguousarray(births,dtype=np.uint8)
        start=time.perf_counter()
        lower,upper=0.,2.
        observed,ambiguous=0,0
        minimum_pivot=1.
        for iteration in range(90):
            if lower>0 and (upper-lower)/lower<=1e-7:
                return dict(lower=lower,upper=upper,gap=(lower+upper)/2,iterations=observed,
                            ambiguous=ambiguous,min_scaled_pivot=minimum_pivot,seconds=time.perf_counter()-start)
            found=False
            for fraction in (.5,.49,.51,.37,.63,.24,.76):
                threshold=lower+(upper-lower)*fraction
                count,pivot=self.count(slots,births,cutoff,original,threshold)
                observed+=1
                minimum_pivot=min(minimum_pivot,pivot)
                if count is None:
                    ambiguous+=1
                    continue
                assert count>=1, (threshold,count)
                if count>=2:
                    upper=threshold
                else:
                    lower=threshold
                found=True
                break
            if not found:
                raise ArithmeticError(f'unresolved inertia bracket {lower} {upper}')
        raise ArithmeticError(f'iteration budget {lower} {upper}')


def small(reducer):
    motifs=[[(0,2),(2,1),(2,3),(3,4),(4,5),(5,3)],[(0,2),(2,3),(3,5),(2,4),(4,5),(5,1)]]
    results=[]
    for kind in (0,1):
        for count in (1,2,3):
            edges=[(0,1)];n=2;slots=[];births=[]
            for event in range(count):
                i=len(edges)-1 if event%2 else 0
                x,y=edges[i];edges[i]=edges[-1];edges.pop()
                ix=[x,y,*range(n,n+4)];n+=4
                edges.extend((ix[u],ix[v]) for u,v in motifs[kind])
                slots.append(i);births.append(kind)
            A=np.zeros((n,n))
            for u,v in edges:A[u,v]=A[v,u]=1
            q=np.diag(1/np.sqrt(A.sum(axis=1)))
            reference=eigvalsh(np.eye(n)-q@A@q)[1]
            result=reducer.gap(slots,births,0,np.array([[0,1]]))
            assert abs(result['gap']/reference-1)<1e-7
            results.append(dict(kind=kind,events=count,reference=reference,**result))
    # Near zero has a deliberately unresolved eigenvalue count.
    c,p=reducer.count(np.array([0],np.int32),np.array([0],np.uint8),0,np.array([[0,1]]),0.)
    assert c is None
    return results

def compare(reducer,slots,births,original,reference):
    result=reducer.gap(slots,births,43,original)
    rel=abs(result['gap']/reference-1)
    assert rel<1e-7,(result,reference,rel)
    # A two-shift reference can depart slightly from the numerical bracket.
    assert result['lower']*(1-1e-8)<=reference<=result['upper']*(1+1e-8)
    return dict(reference=reference,relative_error=rel,**result)


def main():
    archived=[]; fresh=[]; failed=[]
    with tempfile.TemporaryDirectory() as temp:
        reducer=Reducer(HERE/'elimination.cpp',temp)
        controls=small(reducer)
        observations=json.loads((LAB/'recovery05/observations.json').read_text())
        gaps={(r['history'],r['root'],r['g'],r['arm']):r['gap'] for r in observations}
        with np.load(LAB/'recovery05/snapshots.npz',allow_pickle=False) as archive:
            for h in (1,12,20):
                for root in (0,1):
                    for g in (3,4,5):
                        for arm in ('local_passive','far_passive'):
                            key=f'h{h}_r{root}_g{g}_{arm}'
                            original=archive[f'h{h}_r{root}_g3_{arm}_edges']
                            try:
                                archived.append(dict(h=h,root=root,g=g,arm=arm,**compare(reducer,archive[key+'_slots'],archive[key+'_births'],original,gaps[h,root,g,arm])))
                            except (ArithmeticError,AssertionError) as err:
                                failed.append(dict(h=h,root=root,g=g,arm=arm,error=str(err)))
            print('archive',len(archived),'failed',len(failed),flush=True)
            if not failed:
                for h in range(1,33):
                    draw=streams(h)
                    record=json.loads((C/'records'/f'h{h:02d}.json').read_text())['record']
                    for root in (0,1):
                        old,tags=kernel.archived(archive,h,root,3)
                        original=np.asarray(old,dtype=np.int32)
                        start=time.perf_counter()
                        edges,tags,births=kernel.expand(old,tags,*draw)
                        generation_seconds=time.perf_counter()-start
                        ref=record['records'][root]
                        assert hashlib.sha256(births.tobytes()).hexdigest()==ref['births_sha256']
                        slots=np.r_[np.zeros(43,np.int32),draw[0]]
                        bits=np.r_[np.zeros(43,np.uint8),births]
                        for index,arm in [(1,'local_passive'),(2,'far_passive')]:
                            assert hashlib.sha256(edges[index].tobytes()).hexdigest()==ref['graph_sha256'][arm]
                            try:
                                result=compare(reducer,slots,bits,original[index],ref['arms'][arm]['shifts'][0][0])
                                fresh.append(dict(h=h,root=root,g=6,arm=arm,**result,
                                                  generation_seconds=generation_seconds,reference_seconds=ref['arms'][arm]['gap_seconds']))
                            except (ArithmeticError,AssertionError) as err:
                                failed.append(dict(h=h,root=root,g=6,arm=arm,error=str(err)))
                    print('g6',h,len(fresh),'failed',len(failed),flush=True)
    data=dict(controls=controls,archived=archived,fresh=fresh,failed=failed,
              peak_rss_kib=int(Path('/proc/self/status').read_text().split('VmHWM:')[1].split()[0]))
    (HERE/'result.json').write_text(json.dumps(data,indent=2,allow_nan=False)+'\n')

if __name__=='__main__':
    main()
