"""Read-only actual recovered topology and archived failure-closure audit."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import numpy as np
HERE=Path(__file__).resolve().parent
IDENT='grow:f50-h201-r0-q05000-a02500-b02500-TD-sched-uniform_edge-init-path_2-identity'
STATE_SHA='50d75c89d03e9207ba7314c0be0d1ec3fe5712e91ad25f5871d4288c1237d5ad'

def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--live-repo',type=Path,required=True)
    parser.add_argument('--evidence',type=Path,required=True)
    args=parser.parse_args()
    site=args.live_repo.resolve()/'docs/material-time/mg-rel-05'
    review=args.evidence.resolve()
    first=next(r for r in json.loads((review/'first-live-recovery.json').read_text())['records'] if r['id']==IDENT)
    statepath=site/'state'/(hashlib.sha256(IDENT.encode()).hexdigest()+'.json')
    state_hash=sha(statepath)
    state=json.loads(statepath.read_text())
    assert state_hash==first['state_sha256']==STATE_SHA and state['status']=='COMPUTED'
    manifest={x['path']:x for x in state['output_manifest']}
    for k,row in manifest.items():
        p=site/k
        assert p.stat().st_size==row['size'] and sha(p)==row['sha256']
    folder=site/'data'/IDENT.removeprefix('grow:')
    old=json.loads((review/'failure-20261221/receipt.json').read_text())
    item=next(x for x in old['records'] if x['id']==IDENT)
    assert len(manifest)==54 and len(item['partial_artifacts'])==50
    assert all(manifest[x['path']]==x for x in item['partial_artifacts'])
    growth=json.loads((folder/'g6-growth.json').read_text())
    rows={}
    with tempfile.TemporaryDirectory(prefix='mg-variant-review-') as tmp:
        w=Path(tmp)
        subprocess.run(['g++','-O2','-std=c++17',str(HERE/'independent_bridges.cpp'),'-o',str(w/'check')],check=True)
        for tag in ('base','10'):
            row=json.loads((folder/f'g6-{tag}.json').read_text())
            trap=json.loads((folder/f'g6-{tag}-trap.json').read_text())
            raw=folder/f'g6-{tag}.npz'
            assert row['task']==growth['task'] and row['generation']==6 and row['fraction']==(0 if tag=='base' else .1)
            for key in ('family','history','root','branch','D_count','total_substitutions','sequence_sha256','realized_p','n','parent_age_sha256'):
                assert row[key]==growth[key],key
            assert sha(raw)==row['snapshot_sha256']==trap['source_snapshot_sha256']
            with np.load(raw,allow_pickle=False) as z:
                n=int(z['n']);edges=z['edges']
            assert edges.dtype.kind in 'iu' and edges.shape==(2*6**6,2)
            canonical=np.sort(edges.astype('<i8'),axis=1)
            ix=np.lexsort((canonical[:,1],canonical[:,0]))
            assert hashlib.sha256(canonical[ix].tobytes()).hexdigest()==row['graph_sha256']==trap['source_graph_sha256']
            binary=w/f'{tag}.bin'
            with binary.open('wb') as f:
                np.array([n,len(edges)],dtype='<i4').tofile(f)
                edges.astype('<i4').tofile(f)
            lines=subprocess.check_output([str(w/'check'),str(binary)],text=True).splitlines()
            N,M,B,S=map(int,lines[0].split())
            counts={k:int(v) for line in lines[1:] for k,v in [line.split()]}
            assert (N,M,B,S)==(n,len(edges),trap['bridge_count'],trap['max_smaller_side'])
            assert counts=={k:round(v*n) for k,v in trap['F'].items()}
            assert all(abs(counts[k]/n-v)<1e-15 for k,v in trap['F'].items())
            assert trap['independent_csr_bridge_counts']=={k:counts[k] for k in ('16','64')}
            rows[tag]=(edges,row,counts,B)
    base,dist=rows['base'],rows['10']
    assert np.array_equal(np.bincount(base[0].ravel()),np.bincount(dist[0].ravel()))
    a={tuple(x) for x in np.sort(base[0],axis=1).tolist()}
    b={tuple(x) for x in np.sort(dist[0],axis=1).tolist()}
    change=len(a-b)
    assert change==dist[1]['perturbation']['changed'] and abs(change/len(a)-dist[1]['perturbation']['achieved'])<1e-14
    assert dist[1]['perturbation']['reached'] and dist[1]['intermediate_2_percent']['reached']
    assert sha(statepath)==state_hash
    for k,row in manifest.items():assert sha(site/k)==row['sha256']
    topology=dict(id=IDENT,state_sha256=state_hash,manifest_files=len(manifest),unchanged_original_files=len(item['partial_artifacts']),
                  N=n,M=len(base[0]),base=dict(bridges=base[3],counts=base[2]),
                  disturbed=dict(bridges=dist[3],counts=dist[2],changed=change),status='PASS independent C++ all cutoffs')
    expected={f'g{g}-growth.json' for g in range(3,8)}
    for g in range(3,8):
        expected|={f'sequence-g{g}.npy',f'sequence-g{g}.json',f'g{g}-base.meta-v1.npz'}
        for tag in ('base','10'):
            expected|={f'g{g}-{tag}.json',f'g{g}-{tag}.npz',f'g{g}-{tag}.meta-v1.json'}
    assert len(expected)==50
    failure_ids=set()
    blocked=[]
    for x in old['records']:
        p=review/'failure-20261221'/x['file']
        assert sha(p)==x['state_sha256']
        s=json.loads(p.read_bytes())
        assert s['id']==x['id'] and s['status']==x['status']
        if x['status']=='FAILED':
            failure_ids.add(x['id'])
            assert {Path(y['path']).name for y in x['partial_artifacts']}==expected
            assert sha(review/'failure-20261221'/x['log'])==x['log_sha256']
        else:blocked.append((x['id'],s))
    closure=set(failure_ids)
    while True:
        prev=len(closure)
        closure.update(i for i,s in blocked if any(d['id'] in closure for d in s['dependencies']))
        if len(closure)==prev:break
    assert len(closure)==len(old['records'])==649
    closure_result=dict(failure_artifact_scopes=len(failure_ids),each_real_pre_failure_files=len(expected),
                        blocked_closure=len(blocked),archive_hash_checks=649+44,status='PASS')
    print(json.dumps(dict(topology=topology,closure=closure_result),indent=2))
if __name__=='__main__':main()
