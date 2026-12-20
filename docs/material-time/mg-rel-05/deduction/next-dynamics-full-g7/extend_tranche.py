"""Versioned continuation plans from one existing verified single-edge source archive."""
import argparse
from collections import defaultdict
import hashlib
import json
from pathlib import Path
import subprocess

from coverage_mapping import projection
from executor import plan,prior_ids
from routing_audit import routing,source_receipt


def extend(receipt_path,destination,prior,generations,seed,batches,sample_h201):
    receipt=json.loads(Path(receipt_path).read_bytes())
    source=Path(receipt['source_path']);native=Path(receipt['native_root'])
    source_receipt(receipt_path)
    repo=native.parents[2]
    roots={p['native_growth_id'] for p in projection()[0] if p['initial_graph']=='single_edge'
           and (source/'state'/(hashlib.sha256(p['native_growth_id'].encode()).hexdigest()+'.json')).is_file()}
    if len(roots)!=100:
        raise ValueError('unexpected source growth census')
    eligible=[p for p in projection()[0] if p['native_growth_id'] in roots and p['generation'] in generations]
    if len(eligible)!=100*2*len(generations):
        raise ValueError('unexpected generation denominator')
    ids=prior_ids(prior)
    original_states=[];groups=defaultdict(list);coverage=[]
    for row in eligible:
        probe=row['native_probe_id']
        path='state/'+hashlib.sha256(probe.encode()).hexdigest()+'.json'
        if (native/path).exists() or (source/path).exists() or subprocess.run(
             ['git','-C',str(repo),'cat-file','-e',receipt['commit']+':docs/material-time/mg-rel-05/'+path],
             capture_output=True).returncode==0:
            raise ValueError('original probe state present')
        original_states.append(dict(id=probe,path=path))
        status='PRIOR_FULL_RELEASE' if probe in ids else 'DEFERRED_SAMPLE_REVIEW' if sample_h201 and row['task']['history']!=201 else 'SELECTED'
        coverage.append(dict(native_probe_id=probe,native_growth_id=row['native_growth_id'],status=status))
        if status=='SELECTED':
            groups[row['native_growth_id']].append(probe)
    keys=sorted(groups)
    if len(keys)<batches or any(len(groups[key])!=2*len(generations) for key in keys):
        raise ValueError('incomplete paired growth selection')
    root=Path(destination).resolve();root.mkdir(exist_ok=False,parents=True)
    receipt['original_states']=original_states
    new_receipt=root/'source-receipt.json';new_receipt.write_text(json.dumps(receipt,indent=2)+'\n')
    (root/'eligibility.jsonl').write_text(''.join(json.dumps(row,sort_keys=True)+'\n' for row in coverage))
    manifests=list(prior);reports=[]
    for i in range(batches):
        lo=i*len(keys)//batches;hi=(i+1)*len(keys)//batches
        selected=[probe for key in keys[lo:hi] for probe in sorted(groups[key])]
        ws=root/f'batch-{i+1}'
        result=plan(source,ws,selected,False,seed,None,manifests)
        if result['ready']!=len(selected) or result['coverage_counts']!={'READY':len(selected)}:
            raise ValueError('batch incomplete')
        reports.append(dict(workspace=str(ws),ready=len(selected),manifest_sha256=result['manifest_sha256']))
        manifests.append(ws)
    result=dict(generations=generations,eligible=len(eligible),previous=len([r for r in coverage if r['status']=='PRIOR_FULL_RELEASE']),
                deferred=len([r for r in coverage if r['status']=='DEFERRED_SAMPLE_REVIEW']),batches=reports,
                routing=routing(manifests),source=source_receipt(new_receipt))
    (root/'tranche.json').write_text(json.dumps(result,indent=2)+'\n')
    return result


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--source-receipt',required=True)
    p.add_argument('--destination',required=True)
    p.add_argument('--prior-manifest',action='append',default=[])
    p.add_argument('--generation',type=int,choices=(5,6,7),action='append',required=True)
    p.add_argument('--seed',type=int,required=True)
    p.add_argument('--batches',type=int,required=True)
    p.add_argument('--sample-h201',action='store_true')
    a=p.parse_args()
    print(json.dumps(extend(a.source_receipt,a.destination,a.prior_manifest,a.generation,a.seed,a.batches,a.sample_h201),indent=2))
