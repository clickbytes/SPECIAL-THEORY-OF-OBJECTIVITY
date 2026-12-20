"""Double provisional search, long-double bracket certification."""
import csv
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import time

import numpy as np
from benchmark import HERE,LAB,C,Reducer,compare
import kernel
from execute import streams

B=HERE.parents[1]/'B/B3'
sys.path.insert(0,str(B))
import core


def sha(a):
    return hashlib.sha256(a.tobytes()).hexdigest()


def assisted(high,low,slots,births,original):
    slots=np.ascontiguousarray(slots,dtype=np.int32)
    births=np.ascontiguousarray(births,dtype=np.uint8)
    start=time.perf_counter()
    expanded=0
    try:
        provisional=low.gap(slots,births,43,original)
        center=provisional['gap']
        half=(provisional['upper']-provisional['lower'])/2
        for expanded in range(9):
            lo,hi=max(center-half,1e-300),min(center+half,2.)
            a,p=high.count(slots,births,43,original,lo)
            b,q=high.count(slots,births,43,original,hi)
            if a==1 and b is not None and b>=2:
                break
            half*=2
        else:
            raise ArithmeticError('No certified candidate bracket')
        ambiguous=0
        for k in range(90):
            if (hi-lo)/lo<=1e-7:
                return dict(lower=lo,upper=hi,gap=(lo+hi)/2,seconds=time.perf_counter()-start,
                            expanded=expanded,ambiguous=ambiguous,fallback=False,
                            provisional_seconds=provisional['seconds'])
            for fraction in (.5,.49,.51,.37,.63,.24,.76):
                trial=lo+(hi-lo)*fraction
                n,_=high.count(slots,births,43,original,trial)
                if n is None:
                    ambiguous+=1
                    continue
                assert n>=1
                if n==1:lo=trial
                else:hi=trial
                break
            else:
                raise ArithmeticError('Ambiguous candidate refinement')
        raise ArithmeticError('Candidate iteration budget')
    except (ArithmeticError,AssertionError) as err:
        result=high.gap(slots,births,43,original)
        result.update(seconds=time.perf_counter()-start,fallback=True,reason=str(err))
        return result


def main():
    rows=[];failures=[]
    with tempfile.TemporaryDirectory() as temp:
        temp=Path(temp)
        hi_dir=temp/'high';lo_dir=temp/'low';hi_dir.mkdir();lo_dir.mkdir()
        hi=Reducer(HERE/'elimination.cpp',hi_dir)
        low_source=lo_dir/'double.cpp'
        low_source.write_text((HERE/'elimination.cpp').read_text().replace('long double','double').replace('1.0L','1.0'))
        lo=Reducer(low_source,lo_dir)
        b3_rows={}
        with (B/'continuations.csv').open() as f:
            for r in csv.DictReader(f):
                if r['repeat']=='0':b3_rows[int(r['history']),int(r['root'])]=r
        with np.load(LAB/'recovery05/snapshots.npz',allow_pickle=False) as archive:
            for g,histories in [(6,(1,12,20)),(7,(12,20))]:
                for h in histories:
                    draws=streams(h) if g==6 else core.streams(core.MAIN,h,0)
                    for root in (0,1):
                        old,tags=kernel.archived(archive,h,root,3)
                        original=np.asarray(old,dtype=np.int32)
                        start=time.perf_counter()
                        edges,tags,births=kernel.expand(old,tags,*draws)
                        generation_seconds=time.perf_counter()-start
                        if g==6:
                            ref=json.loads((C/'records'/f'h{h:02d}.json').read_text())['record']['records'][root]
                            assert sha(births)==ref['births_sha256']
                        else:
                            ref=b3_rows[h,root]
                            assert sha(births)==ref['untreated_births_sha256'] and sha(draws[0])==ref['slots_sha256']
                        slots=np.r_[np.zeros(43,np.int32),draws[0]]
                        bits=np.r_[np.zeros(43,np.uint8),births]
                        for i,arm in [(1,'local_passive'),(2,'far_passive')]:
                            if g==6:
                                assert sha(edges[i])==ref['graph_sha256'][arm]
                            start=time.perf_counter()
                            ref_gap=kernel.gaps(kernel.matrix(int(edges[i].max())+1,edges[i]))[0][0]
                            sparse_seconds=time.perf_counter()-start
                            try:
                                original_result=compare(hi,slots,bits,original[i],ref_gap)
                                result=assisted(hi,lo,slots,bits,original[i])
                                error=abs(result['gap']/ref_gap-1)
                                assert error<1e-7
                                rows.append(dict(g=g,h=h,root=root,arm=arm,reference=ref_gap,
                                                 reference_seconds=sparse_seconds,growth_seconds=generation_seconds,
                                                 long_double=original_result,assisted=result,relative_error=error))
                            except (ArithmeticError,AssertionError) as err:
                                failures.append(dict(g=g,h=h,root=root,arm=arm,error=str(err)))
                            print(g,h,root,arm,len(rows),len(failures),flush=True)
    (HERE/'assisted-result.json').write_text(json.dumps(dict(rows=rows,failures=failures,peak_rss_kib=int(Path('/proc/self/status').read_text().split('VmHWM:')[1].split()[0])),indent=2,allow_nan=False)+'\n')

if __name__=='__main__':
    main()
