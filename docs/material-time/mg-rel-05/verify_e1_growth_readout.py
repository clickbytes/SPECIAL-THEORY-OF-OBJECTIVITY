"""Independent read-only verification of the published E1 growth readout.

This verifier consumes only the published E1 growth/cheap readout, its
hash-pinned growth/metadata/10%-cheap inputs, and the two CSV exports. It does
not inspect depth, confirmation, blind or family-51/52 records and writes no
files.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
from pathlib import Path

import numpy as np


ROOT=Path(__file__).resolve().parent
EXPECTED_HISTORIES=list(range(201,209))
SEED=20261222
REPLICATES=10_000


def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()


def source_checks(project_root,report):
    base=project_root/'e1-growth-readout';artifacts=report['input_artifact_hashes']
    if len(artifacts)!=832:raise ValueError(f'expected 832 hashed readout inputs, got {len(artifacts)}')
    counts={'growth':0,'metadata':0,'cheap10':0}
    for rel,expected in artifacts.items():
        path=project_root/rel
        if not path.is_file() or sha(path)!=expected:raise ValueError(f'missing/hash-mismatch input {rel}')
        name=path.name
        if 'depth' in name or name.endswith(('spectrum.json','modes.json')):
            raise ValueError(f'forbidden depth-like input in growth readout manifest: {rel}')
        if name.endswith('-growth.json'):counts['growth']+=1
        elif '.meta-v1.json' in name:counts['metadata']+=1
        elif name.endswith('-10.json'):counts['cheap10']+=1
        else:raise ValueError(f'unexpected raw input type {rel}')
    if counts!={'growth':400,'metadata':400,'cheap10':32}:
        raise ValueError(f'unexpected readout source inventory {counts}')

    raw=report['raw_per_history']
    if len(raw)!=400:raise ValueError(f'expected 400 raw history rows, got {len(raw)}')
    if sorted({int(x['history']) for x in raw})!=EXPECTED_HISTORIES:
        raise ValueError('raw histories differ from the frozen eight-block set')
    for row in raw:
        key=row['task_id'].split(':',1)[1];g=int(row['generation'])
        growth_path=project_root/f'data/{key}/g{g}-growth.json'
        metadata_path=project_root/f'data/{key}/g{g}-base.meta-v1.json'
        growth=json.loads(growth_path.read_text());metadata=json.loads(metadata_path.read_text())
        local=growth['local']
        assert row['growth_artifact']==str(growth_path.relative_to(project_root))
        assert row['growth_sha256']==sha(growth_path)==report['input_artifact_hashes'][row['growth_artifact']]
        assert row['active_D_share']==local['active_D_share']
        assert row['cumulative_D_count']==growth['D_count']
        assert row['cumulative_events']==growth['total_substitutions']
        assert row['cumulative_D_share']==growth['D_count']/growth['total_substitutions']
        assert row['edge_count']==metadata['M']
        if g==7 and row['kernel'] in ('candidate','shuffle'):
            cheap_path=project_root/f'data/{key}/g7-10.json'
            cheap=json.loads(cheap_path.read_text())
            assert row['cheap10_artifact']==str(cheap_path.relative_to(project_root))
            assert row['cheap10_sha256']==sha(cheap_path)==report['input_artifact_hashes'][row['cheap10_artifact']]
            assert row['f64_10']==cheap['bridges']['F64']
    return counts


def recompute_contrasts(report):
    by={}
    for row in report['raw_per_history']:
        by.setdefault(int(row['history']),{})[(row['kernel'],int(row['root']),int(row['generation']))]=row
    raw=[]
    for history in EXPECTED_HISTORIES:
        block={}
        for kernel in ('candidate','balanced','identity','shuffle'):
            for generation in range(3,8):
                for measure,key in (('active','active_D_share'),('cumulative','cumulative_D_share')):
                    x=by[history][(kernel,0,generation)][key]
                    y=by[history][(kernel,1,generation)][key]
                    block[f'{measure}_root_gap:{kernel}:g{generation}']=x-y
        for kernel,root in (('pure_t',0),('pure_d',1)):
            for generation in range(3,8):
                row=by[history][(kernel,root,generation)]
                for measure,key in (('active','active_D_share'),('cumulative','cumulative_D_share')):
                    block[f'{measure}_reference:{kernel}:root{root}:g{generation}']=row[key]
        for contrast,other in (('candidate-balanced','balanced'),('candidate-identity','identity')):
            for generation in range(3,8):
                for measure,key in (('active','active_D_share'),('cumulative','cumulative_D_share')):
                    values=[by[history][('candidate',root,generation)][key]-by[history][(other,root,generation)][key]
                            for root in (0,1)]
                    block[f'{measure}_paired_difference:{contrast}:g{generation}']=float(np.mean(values))
        for root in (0,1):
            shuffle=by[history][('shuffle',root,7)]['f64_10']
            candidate=by[history][('candidate',root,7)]['f64_10']
            block[f'f64_10:shuffle-minus-candidate:root{root}']=float(shuffle-candidate)
        block['f64_10:shuffle-minus-candidate:both_roots']=float(np.mean(
            [block[f'f64_10:shuffle-minus-candidate:root{root}'] for root in (0,1)]))
        raw.append(block)
    keys=sorted(raw[0])
    if len(keys)!=83 or any(set(row)!=set(keys) for row in raw):
        raise ValueError('fixed complete contrast family is not 83 columns')
    matrix=np.asarray([[row[key] for key in keys] for row in raw],dtype=float)
    estimate=matrix.mean(axis=0)
    rng=np.random.default_rng(SEED)
    index=rng.integers(0,len(EXPECTED_HISTORIES),size=(REPLICATES,len(EXPECTED_HISTORIES)))
    draws=matrix[index].mean(axis=1)
    sd=draws.std(axis=0,ddof=1)
    max_stat=np.max(np.abs((draws-estimate)/np.where(sd>0,sd,1.)),axis=1)
    critical=float(np.quantile(max_stat,.95))
    intervals=report['contrast_means_and_intervals']
    if set(intervals)!=set(keys):raise ValueError('published contrasts do not match independently rebuilt fixed family')
    max_abs_difference=0.
    for j,key in enumerate(keys):
        point=np.quantile(draws[:,j],[.025,.975])
        simultaneous=(estimate[j]-critical*sd[j],estimate[j]+critical*sd[j])
        published=intervals[key]
        expected=(estimate[j],point[0],point[1],simultaneous[0],simultaneous[1],sd[j])
        actual=(published['mean'],*published['pointwise_bootstrap_ci95'],
                *published['simultaneous_max_t_ci95'],published['bootstrap_sd'])
        max_abs_difference=max(max_abs_difference,max(abs(float(a)-float(b)) for a,b in zip(expected,actual)))
    return dict(contrast_count=len(keys),replicates=REPLICATES,seed=SEED,critical_value=critical,
                max_abs_difference_from_published=max_abs_difference)


def verify(project_root=ROOT):
    report_path=project_root/'e1-growth-readout/e1-growth-readout.json'
    report=json.loads(report_path.read_text())
    if report.get('status')!='EXPLORATORY_E1_GROWTH_ONLY':raise ValueError('unexpected readout status')
    counts=source_checks(project_root,report)
    bootstrap=recompute_contrasts(report)
    with (project_root/'e1-growth-readout/e1-growth-raw.csv').open(newline='') as stream:
        raw_csv=list(csv.DictReader(stream))
    with (project_root/'e1-growth-readout/e1-growth-contrasts.csv').open(newline='') as stream:
        contrast_csv=list(csv.DictReader(stream))
    if len(raw_csv)!=400 or len(contrast_csv)!=83:raise ValueError('CSV export row counts mismatch')
    for row,published in zip(report['raw_per_history'],raw_csv):
        for key,value in row.items():
            if key not in published:raise ValueError(f'raw CSV missing {key}')
            if isinstance(value,(int,float)):
                if float(published[key])!=float(value):raise ValueError(f'raw CSV mismatch {key}')
            elif published[key]!=value:raise ValueError(f'raw CSV mismatch {key}')
    for row in contrast_csv:
        if int(row['n_histories'])!=8:raise ValueError('contrast denominator is not eight')
        item=report['contrast_means_and_intervals'][row['contrast']]
        values=(float(row['mean']),float(row['pointwise_lo']),float(row['pointwise_hi']),
                float(row['simultaneous_lo']),float(row['simultaneous_hi']))
        expected=(item['mean'],*item['pointwise_bootstrap_ci95'],*item['simultaneous_max_t_ci95'])
        if values!=tuple(map(float,expected)):raise ValueError(f'contrast CSV mismatch {row["contrast"]}')
    if bootstrap['max_abs_difference_from_published']>1e-14:
        raise ValueError('independent bootstrap reconstruction differs from published result')
    return dict(status='PASS',histories=report['histories'],raw_rows=400,contrast_count=83,
        input_artifacts=counts,source_hashes='all 832 matched',bootstrap=bootstrap,depth_artifacts_read=0)


def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=ROOT)
    args=parser.parse_args(argv)
    print(json.dumps(verify(args.root),indent=2,allow_nan=False))


if __name__=='__main__':main()
