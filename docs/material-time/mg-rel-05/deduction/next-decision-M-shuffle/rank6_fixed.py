"""Fixed first-four independent g6 projector audit, no new growth draws."""
import argparse
import json
from pathlib import Path
import traceback
import numpy as np
from experiment import HERE,FreshTask,m,arrayhash,digest,diagnostics,write
import importlib.util
spec=importlib.util.spec_from_file_location('shuffle_rank_audit',HERE/'audit.py')
rank_audit=importlib.util.module_from_spec(spec)
spec.loader.exec_module(rank_audit)
independent_modes=rank_audit.independent_modes

def run(history,output):
    source=HERE/'validation'/f'h{history:03d}.json'
    record=json.loads(source.read_text())
    path=output/f'h{history:03d}.json'
    if path.exists():
        r=json.loads(path.read_text())
        assert r['source_sha256']==digest(source.read_bytes()) and r['freeze']==digest((HERE/'RANK6-R01.sha256').read_bytes())
        return r
    rows=[]
    with np.load(source.with_suffix('.npz'),allow_pickle=False) as data:
        for row in record['rows']:
            r,rule,arm=[row[k] for k in ('root','rule','arm')]
            try:
                assert 'error' not in row
                task=FreshTask(record['family'],history,r,rule if arm==rule else arm,None if arm==rule else rule)
                slots=data[f'r{r}_slots']
                seq=data[f'r{r}_{rule}_{arm}_events']
                edges=[(0,1)]
                n=2
                for i,birth in zip(slots,seq):
                    e=edges[i]
                    edges[i]=edges[-1]
                    edges.pop()
                    patch,n=m.mg4.run.insert(e,m.TD.patch(int(birth)),n)
                    edges.extend(patch)
                edges=np.asarray(edges,dtype='<i4')
                assert len(edges)==46656 and arrayhash(edges)==row['levels']['6']['ordered_edges_sha256']
                diag=diagnostics(task,6,edges,rank=True,audit=True)
                old=row['levels']['6']['diagnostics']
                for tag,d in old.items():
                    assert all(diag[tag][key]==value for key,value in d.items())
                perturb=m.mg4.run.core.Perturbation(edges,n,m.rng(task,16,diagnostic=True))
                for frac in (.02,.1):
                    perturb.advance(frac)
                A,d=m.mg4.run.core.adjacency(perturb.edges,n)
                ref,masks=m.mg4.run.core.bridges(A,d)
                native=diag['10']['rank16']
                try:
                    check=independent_modes(task,6,A,d,masks,diag['10'])
                except Exception:
                    check='INDEPENDENT_FAILED'
                    error=traceback.format_exc()
                info=dict(root=r,rule=rule,arm=arm,native=native,starts=diag['10'].get('starts'),independent=check,
                          F64=old['10']['F64'],rank5=row['levels']['5']['diagnostics']['10'].get('rank16'))
                if check=='INDEPENDENT_FAILED':
                    info['independent_error']=error
                rows.append(info)
            except Exception:
                rows.append(dict(root=r,rule=rule,arm=arm,error=traceback.format_exc()))
    out=dict(history=history,source_sha256=digest(source.read_bytes()),freeze=digest((HERE/'RANK6-R01.sha256').read_bytes()),rows=rows)
    write(path,out)
    print(history,sum(r.get('independent')=='INDEPENDENT_CHECKED' for r in rows),'of',len(rows),flush=True)
    return out

def summary(records):
    out={}
    for root in (0,1):
        for rule in ('candidate','balanced','identity'):
            for sh in ('shuffle','age_shuffle'):
                v5=[];v6=[];f64=[];ids=[]
                for record in records:
                    idx={(r['root'],r['rule'],r['arm']):r for r in record['rows']}
                    a=idx.get((root,rule,rule),{})
                    b=idx.get((root,rule,sh),{})
                    if a.get('independent')!='INDEPENDENT_CHECKED' or b.get('independent')!='INDEPENDENT_CHECKED':
                        continue
                    v6.append(b['native']['trap_share']['64']-a['native']['trap_share']['64'])
                    f64.append(b['F64']-a['F64'])
                    v5.append(b['rank5']['trap_share']['64']-a['rank5']['trap_share']['64'] if a['rank5'].get('status')==b['rank5'].get('status')=='COMPUTED' else None)
                    ids.append(record['history'])
                out[f'{rule}/{sh}/r{root}']=dict(complete=len(ids),ids=ids,rank5_benefit=v5,rank6_benefit=v6,F64_benefit=f64,
                                               mean_rank6=float(np.mean(v6)) if v6 else None)
    return out

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    args.output.mkdir(parents=True,exist_ok=True)
    rows=[run(h,args.output) for h in range(1,5)]
    write(args.output/'summary.json',summary(rows))
