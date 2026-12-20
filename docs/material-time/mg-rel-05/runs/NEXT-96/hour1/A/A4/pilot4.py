"""NEXT-96 A4 exploratory pilot. Stop at g5, independently of response values."""
import json
import os
from pathlib import Path
import sys
import time
import traceback
import numpy as np
from summarize import summarize

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'A3/revision'))
from redesign import assess, BANDS
from recheck import check
from evidence import LAB, dump, finish, hashes, sha
sys.path.insert(0,str(HERE.parent/'A2'))
from diagnose import graph, map_cuts, spectrum
sys.path.insert(0,str(LAB/'review04'))
from check04 import Network, shock

NS=1312375092
MODES=('active','passive','quantile')


def grow(nets,streams,slots,limit,uniforms):
    base=nets['control']
    while len(base.edges)<limit:
        i=int(streams[0].integers(len(base.edges)))
        slots.append(i)
        draws=[stream.random() for stream in streams[1:4]]
        p,birth=base.branch(i,*draws)
        base.change(i,birth)
        if len(nets)>1:
            rank=streams[4].random()
            u=rank*p if birth else p+rank*(1-p)
            assert int(u<p)==birth
            uniforms.append([*draws,rank,u,p])
            for arm,net in nets.items():
                if arm=='control':
                    continue
                if arm.endswith('_passive'):
                    value=birth
                elif arm.endswith('_quantile'):
                    value=int(u<net.branch(i,*draws)[0])
                else:
                    value=net.branch(i,*draws)[1]
                net.change(i,value)
        else:
            uniforms.append([*draws,-1.,-1.,p])


def select(h,r):
    streams=[np.random.default_rng([NS,h,s]) for s in (0,1,2,3,7)]
    nets={'control':Network(r)}
    slots=[]
    uniforms=[]
    grow(nets,streams,slots,216,uniforms)
    base=nets['control']
    prefix=f'h{h}_r{r}_g3_control_'
    archive={prefix+'edges':np.asarray(base.edges,dtype='<i4'),prefix+'tags':np.asarray(base.tags(),dtype='<i4')}
    eligibility=assess(archive,h,r)
    eligibility['passed']=False
    if eligibility['feasible']:
        eligibility['checks']=dict(check(archive,eligibility,True))
        eligibility['passed']=10*eligibility['span']<=eligibility['Z0']
        for band in BANDS:
            changed=base.edges.copy()
            for switch in eligibility[band+'_switches'].split():
                i,j=map(int,switch.split('-'))
                (a,b),(c,d)=changed[i],changed[j]
                changed[i],changed[j]=(a,d),(c,b)
            for mode in MODES:
                nets[band+'_'+mode]=shock(base,changed)
    return eligibility,(nets,streams,slots,uniforms)


def measure(h,r,g,state,entry,arrays,rows):
    nets,streams,slots,uniforms=state
    grow(nets,streams,slots,6**g,uniforms)
    prefix=f'h{h}_r{r}_g{g}_'
    arrays[prefix+'slots']=np.asarray(slots,dtype='<i4')
    arrays[prefix+'draws']=np.asarray(uniforms,dtype='<f8')
    base=nets['control']
    for arm,net in nets.items():
        key=prefix+arm
        edges=arrays[key+'_edges']=np.asarray(net.edges,dtype='<i4')
        tags=arrays[key+'_tags']=np.asarray(net.tags(),dtype='i1')
        births=arrays[key+'_births']=np.frombuffer(bytes(net.bits),dtype='i1')
        m=len(edges)
        row=dict(history=h,root=r,g=g,arm=arm,key=key,eligible=entry['passed'],m=m,
                 edges_sha256=sha(edges.tobytes()),tags_sha256=sha(tags.tobytes()),
                 births_sha256=sha(births.tobytes()),mismatch=float(np.mean(tags!=base.tags())))
        try:
            if arm!='control' and (g==3 or arm.endswith('_passive')):
                assert net.bits==base.bits and row['mismatch']==0
                assert np.array_equal(np.bincount(edges.ravel()),np.bincount(np.ravel(base.edges)))
                assert sum(x!=y for x,y in zip(net.edges,base.edges))==20
            lam,sep,res,f,d=spectrum(edges)
            cuts=map_cuts(graph(edges),d,f,lam)
            s=sum(v*(2*m-v) for _,v,_,_ in cuts.values())
            z=s+(2*m+1)*len(cuts)
            if g==3:
                assert z==entry['Z0' if arm=='control' else arm.split('_')[0]+'_Z']
            row.update(status='ok',gap=lam,separation=sep,residual=res,B=len(cuts),U=s/(2*m**2),Z=z)
        except Exception:
            row.update(status='failed',error=traceback.format_exc())
        rows.append(row)


def preserve(path,data):
    if path.exists():
        assert path.read_bytes()==data, path
        return
    tmp=path.with_suffix('.tmp')
    tmp.write_bytes(data)
    os.replace(tmp,path)


def main():
    frozen=HERE/'FREEZE.sha256'
    source={name:digest for digest,name in (line.split(None,1) for line in frozen.read_text().splitlines())}
    assert source==hashes([LAB/k for k in source])
    source.update(hashes([frozen]))
    entries={}
    states={}
    failures=[]
    start=time.perf_counter()
    for h in range(1,9):
        for r in range(2):
            try:
                entries[h,r],states[h,r]=select(h,r)
            except Exception:
                failures.append(dict(history=h,root=r,stage='select',error=traceback.format_exc()))
                entries[h,r]=dict(history=h,root=r,passed=False)
    dump(HERE/'eligibility.json',list(entries.values()))
    selected=time.perf_counter()
    rows=[]
    arrays={}
    for (h,r),state in states.items():
        for g in (3,4,5):
            try:
                measure(h,r,g,state,entries[h,r],arrays,rows)
            except Exception:
                failures.append(dict(history=h,root=r,g=g,stage='measure',error=traceback.format_exc()))
                break
    for h in range(1,9):
        for g in (3,4,5):
            a,b=[arrays.get(f'h{h}_r{r}_g{g}_slots') for r in range(2)]
            if a is not None and b is not None:
                assert np.array_equal(a,b)
    failed=[row['key'] for row in rows if row['status']!='ok']
    observed={row['key'] for row in rows}
    expected={f'h{h}_r{r}_g{g}_{arm}' for h in range(1,9) for r in range(2) for g in (3,4,5)
              for arm in ['control']+[k+'_'+m for k in BANDS for m in MODES]}
    missing=sorted(expected-observed)
    dump(HERE/'failures.json',dict(errors=failures,failed=failed,missing=missing))
    preserve(HERE/'training.jsonl',''.join(json.dumps(x,sort_keys=True,allow_nan=False)+'\n' for x in rows).encode())
    tmp=HERE/'snapshots.tmp.npz'
    np.savez_compressed(tmp,**arrays)
    preserve(HERE/'snapshots.npz',tmp.read_bytes())
    tmp.unlink()
    results=summarize(rows,entries,NS)
    dump(HERE/'contrasts.json',results)
    outputs=['training.jsonl','eligibility.json','failures.json','snapshots.npz','contrasts.json']
    counts=dict(rows=len(rows),failed=len(failed),missing=missing,complete=results['complete'],exact=results['exact'],
                accepted_roots=sum(entry['passed'] for entry in entries.values()),
                max_residual=max((row['residual'] for row in rows if row['status']=='ok'),default=None),
                bytes=sum((HERE/name).stat().st_size for name in outputs))
    print('Selection seconds',selected-start,'measurement and analysis seconds',time.perf_counter()-selected,flush=True)
    finish(__file__,source,outputs,counts,
           'Independent g3 witness checks, shared slot streams, passive birth/tag/degree checks, modal flux and residuals.',
           'Eight exploratory paired histories only. Any incomplete history withholds interval and p summaries. See failures.json.',
           'Q reviews before any new work. No transfer or promotion.',
           '1312375092 h1..8 streams 0..3,7. Resampling h0 stream 8. Optimizer Random(5).')


if __name__=='__main__':
    main()
