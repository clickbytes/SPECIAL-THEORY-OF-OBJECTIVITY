"""Independent exploratory E1 growth/cheap endpoint readout (family 50 only)."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
from pathlib import Path
from typing import Any

import numpy as np

import campaign
import mechanisms as m

BRANCHES=("pure_t","pure_d","candidate","balanced","identity","shuffle")
PAIRED_BRANCHES=("candidate","balanced","identity","shuffle")
GENERATIONS=(3,4,5,6,7)
BOOTSTRAPS=10_000
SEED=20261222


def _sha(path: Path) -> str:
    h=hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''):h.update(chunk)
    return h.hexdigest()


def read_verified_rows(root: Path) -> tuple[list[dict[str,Any]],dict[str,str]]:
    root=root.resolve(); release=json.loads((root/'PILOT-RELEASE.json').read_text())
    if release.get('stage')!='pilot':raise ValueError('not a pilot release')
    for spec in release.get('ledger_files',[]):
        p=root/spec['path']
        if _sha(p)!=spec['sha256']:raise ValueError(f"release ledger hash mismatch: {p.name}")
    # This readout is confined to family-50 E1 growth rows before any state path is opened.
    all_rows=campaign.load_plan()
    rows=[r for r in all_rows if r.get('kind')=='growth' and 'E1' in r.get('experiments',[]) and r.get('task',{}).get('family')==50]
    if any(r['task'].get('family')!=50 for r in rows):raise AssertionError('family filter failed')
    if len(rows)!=80:raise ValueError(f'expected 80 family-50 E1 growth rows, found {len(rows)}')
    revision=campaign.code_hash()
    if revision!=release.get('code_sha256'):raise ValueError('runtime code hash does not match frozen release')
    audit={}
    for row in rows:
        state=campaign.state(row,revision)
        if state.get('status')!='COMPUTED':raise ValueError(f"unverified E1 row {row['id']}: {state.get('status')}")
        audit[row['id']]=state
    return rows,audit


def _verified_json(root: Path,state: dict[str,Any],suffix: str) -> tuple[dict[str,Any],dict[str,Any]]:
    matches=[x for x in state['output_manifest'] if x['path'].endswith(suffix)]
    if len(matches)!=1:raise ValueError(f'expected one artifact matching {suffix}, got {len(matches)}')
    item=matches[0];path=root/item['path']
    if path.stat().st_size!=item['size'] or _sha(path)!=item['sha256']:raise ValueError(f'artifact changed after state verification: {item["path"]}')
    return json.loads(path.read_text()),item


def extract_records(root: Path) -> tuple[list[dict[str,Any]],dict[str,str]]:
    rows,states=read_verified_rows(root);records=[];hashes={}
    for taskrow in rows:
        task=taskrow['task']; key=taskrow['id'].split(':',1)[1]; state=states[taskrow['id']]
        for g in GENERATIONS:
            growth,gi=_verified_json(root,state,f'data/{key}/g{g}-growth.json')
            meta,mi=_verified_json(root,state,f'data/{key}/g{g}-base.meta-v1.json')
            local=growth['local']
            record={"history":int(task['history']),"root":int(task['root']),"kernel":task['kernel'],"generation":g,
                "active_D_share":float(local['active_D_share']),"active_D_count":int(local['active_D_count']),
                "edge_count":int(meta['M']),"cumulative_D_count":int(growth['D_count']),
                "cumulative_events":int(growth['total_substitutions']),
                "cumulative_D_share":float(growth['D_count']/growth['total_substitutions']) if growth['total_substitutions'] else None,
                "task_id":taskrow['id'],"growth_artifact":gi['path'],"growth_sha256":gi['sha256'],
                "metadata_artifact":mi['path'],"metadata_sha256":mi['sha256']}
            if g==7 and task['kernel'] in ('candidate','shuffle'):
                cheap,ci=_verified_json(root,state,f'data/{key}/g7-10.json')
                record['f64_10']=cheap.get('bridges',{}).get('F64')
                record['cheap10_artifact']=ci['path'];record['cheap10_sha256']=ci['sha256']
            records.append(record)
            hashes[gi['path']]=gi['sha256']
            hashes[mi['path']]=mi['sha256']
            if g==7 and task['kernel'] in ('candidate','shuffle'):hashes[ci['path']]=ci['sha256']
    return records,hashes


def _bootstrap_simultaneous(raw: dict[int,dict[str,float]], keys: list[str], reps=BOOTSTRAPS, seed=SEED):
    histories=sorted(raw);mat=np.asarray([[raw[h][k] for k in keys] for h in histories],float)
    estimate=mat.mean(axis=0);rng=np.random.default_rng(seed);idx=rng.integers(0,len(histories),size=(reps,len(histories)))
    draws=mat[idx].mean(axis=1);sd=draws.std(axis=0,ddof=1)
    denom=np.where(sd>0,sd,1.);maxstat=np.max(np.abs((draws-estimate)/denom),axis=1);critical=float(np.quantile(maxstat,.95))
    out={}
    for j,key in enumerate(keys):
        point=np.quantile(draws[:,j],[.025,.975]);sim=[estimate[j]-critical*sd[j],estimate[j]+critical*sd[j]]
        out[key]={"mean":float(estimate[j]),"pointwise_bootstrap_ci95":[float(point[0]),float(point[1])],
                  "simultaneous_max_t_ci95":[float(sim[0]),float(sim[1])],"bootstrap_sd":float(sd[j]),"n_histories":len(histories)}
    return out,dict(replicates=reps,seed=seed,independent_unit='whole history block',simultaneous_method='max absolute centered bootstrap t across all listed contrasts',critical_value=critical)


def analyze(records: list[dict[str,Any]], reps=BOOTSTRAPS, seed=SEED) -> dict[str,Any]:
    by={}
    for r in records:by.setdefault(int(r['history']),{}).setdefault((r['kernel'],int(r['root']),int(r['generation'])),r)
    histories=sorted(by)
    if len(histories)!=8:raise ValueError(f'expected eight whole-history blocks, got {len(histories)}')
    raw={h:{} for h in histories}
    minority={k:{'active':[],'cumulative':[]} for k in BRANCHES}
    for h in histories:
        for kernel in PAIRED_BRANCHES:
            for g in GENERATIONS:
                pair=[by[h][(kernel,root,g)] for root in (0,1)]
                active=[x['active_D_share'] for x in pair];cumulative=[x['cumulative_D_share'] for x in pair]
                raw[h][f'active_root_gap:{kernel}:g{g}']=active[0]-active[1]
                raw[h][f'cumulative_root_gap:{kernel}:g{g}']=cumulative[0]-cumulative[1]
                if g==7:
                    minority[kernel]['active'].extend(min(x,1-x) for x in active)
                    minority[kernel]['cumulative'].extend(min(x,1-x) for x in cumulative)
        for kernel,root in (("pure_t",0),("pure_d",1)):
            for g in GENERATIONS:
                row=by[h][(kernel,root,g)]
                for measure,key in (("active","active_D_share"),("cumulative","cumulative_D_share")):
                    raw[h][f'{measure}_reference:{kernel}:root{root}:g{g}']=row[key]
                if g==7:
                    minority[kernel]['active'].append(min(row['active_D_share'],1-row['active_D_share']))
                    minority[kernel]['cumulative'].append(min(row['cumulative_D_share'],1-row['cumulative_D_share']))
        for contrast,other in (('candidate-balanced','balanced'),('candidate-identity','identity')):
            for g in GENERATIONS:
                for measure,key in (('active','active_D_share'),('cumulative','cumulative_D_share')):
                    vals=[]
                    for root in (0,1):
                        cand=by[h][('candidate',root,g)][key];alt=by[h][(other,root,g)][key]
                        vals.append(cand-alt)
                    raw[h][f'{measure}_paired_difference:{contrast}:g{g}']=float(np.mean(vals))
        for root in (0,1):
            fshuffle=by[h][('shuffle',root,7)].get('f64_10');fcandidate=by[h][('candidate',root,7)].get('f64_10')
            raw[h][f'f64_10:shuffle-minus-candidate:root{root}']=float(fshuffle-fcandidate)
        raw[h]['f64_10:shuffle-minus-candidate:both_roots']=float(np.mean([raw[h][f'f64_10:shuffle-minus-candidate:root{r}'] for r in (0,1)]))
    keys=sorted(raw[histories[0]])
    if any(set(raw[h])!=set(keys) for h in histories):raise ValueError('incomplete paired histories in a fixed contrast')
    intervals,bootstrap=_bootstrap_simultaneous(raw,keys,reps,seed)
    raw_rows=[]
    for h in histories:
        for (kernel,root,g),r in sorted(by[h].items()):
            raw_rows.append({k:r[k] for k in ('history','root','kernel','generation','active_D_share','cumulative_D_share','edge_count','cumulative_D_count','cumulative_events')}
                            | {k:r[k] for k in ('f64_10','task_id','growth_artifact','growth_sha256','cheap10_artifact','cheap10_sha256') if k in r})
    return {"status":"EXPLORATORY_E1_GROWTH_ONLY","histories":histories,"raw_per_history":raw_rows,
        "contrast_means_and_intervals":intervals,"bootstrap":bootstrap,
        "minimum_minority_fractions_g7":{k:{measure:{"minimum":float(min(vals)),"values":vals} for measure,vals in v.items()} for k,v in minority.items()},
        "branch_comparison":"candidate minus balanced/identity, paired within history/root then averaged over both roots",
        "f64_contrast":"F64_10(shuffle)-F64_10(candidate), paired within history/root; pooled both-root contrast is the within-history mean",
        "limitations":["Exploratory pilot growth/cheap endpoints only.","No depth/G1 or final hypothesis conclusion.","No confirmatory or blind inference.","All eight histories retained.","Intervals are simultaneous max-t bootstrap intervals across the fixed listed contrast family."]}


def write_outputs(result: dict[str,Any], hashes: dict[str,str], outdir: Path) -> dict[str,str]:
    outdir.mkdir(parents=True,exist_ok=True)
    result['input_artifact_hashes']=hashes
    j=outdir/'e1-growth-readout.json';j.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    c=outdir/'e1-growth-raw.csv'
    rows=result['raw_per_history']
    with c.open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=sorted({k for r in rows for k in r}),lineterminator="\n");writer.writeheader();writer.writerows(rows)
    intervals=outdir/'e1-growth-contrasts.csv'
    with intervals.open('w',newline='') as f:
        w=csv.writer(f,lineterminator="\n");w.writerow(['contrast','mean','pointwise_lo','pointwise_hi','simultaneous_lo','simultaneous_hi','n_histories'])
        for key,v in result['contrast_means_and_intervals'].items():w.writerow([key,v['mean'],*v['pointwise_bootstrap_ci95'],*v['simultaneous_max_t_ci95'],v['n_histories']])
    return {"json":str(j),"raw_csv":str(c),"contrasts_csv":str(intervals)}


def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,default=Path(__file__).resolve().parent)
    p.add_argument('--outdir',type=Path,required=True);a=p.parse_args(argv)
    records,hashes=extract_records(a.root);result=analyze(records);paths=write_outputs(result,hashes,a.outdir)
    print(json.dumps({"status":result['status'],"histories":len(result['histories']),"raw_rows":len(result['raw_per_history']),"outputs":paths},indent=2))


if __name__=='__main__':main()
