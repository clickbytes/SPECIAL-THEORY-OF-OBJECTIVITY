"""Independent target identity sequence/strata and native bridge replay audit."""
import argparse
import importlib.util
import json
from pathlib import Path
import tempfile
import subprocess
import sys
import numpy as np
from scipy.stats import t
from target import HERE,IdentityTask,FAMILY,CONDITIONS,ARMS,parent_indices,digest,arrayhash,m
LAB=HERE.parent/'next-decision-M-shuffle'
spec=importlib.util.spec_from_file_location('shuffle_audit',LAB/'audit.py')
native=importlib.util.module_from_spec(spec)
spec.loader.exec_module(native)
spec2=importlib.util.spec_from_file_location('shuffle_seed_audit',LAB/'seed_audit.py')
seeds=importlib.util.module_from_spec(spec2)
spec2.loader.exec_module(seeds)

def audit(folder):
    records=[json.loads(p.read_text()) for p in sorted(folder.glob('h*.json'))]
    checks=0
    strata=0
    endpoints=0
    vectors=[]
    for record in records:
        h=record['history']
        path=folder/f'h{h:03d}.npz'
        assert record['family']==FAMILY and record['data_sha256']==digest(path.read_bytes())
        assert record['freeze']==digest((HERE/'TARGET.sha256').read_bytes())
        idx={(r['root'],r['condition'],r['arm']):r for r in record['rows']}
        nvalid=0
        with np.load(path,allow_pickle=False) as data:
            for root in (0,1):
                slots=data[f'r{root}_slots']
                ages=data[f'r{root}_ages']
                assert np.array_equal(native.age_check(slots),ages)
                parent=parent_indices(ages)
                dummy=IdentityTask(FAMILY,h,root,'identity')
                rng=m.rng(dummy,0)
                assert np.array_equal(slots,np.array([rng.integers(1+5*i) for i in range(len(slots))],dtype=np.int32))
                branch=m.rng(dummy,1).random((len(slots),2))
                for condition,q,eps in CONDITIONS:
                    source=data.get(f'r{root}_{condition}_identity_events')
                    if source is None:
                        continue
                    regenerated=[root]
                    for p,(inherit,innovate) in zip(parent,branch):
                        regenerated.append(regenerated[p]^int(inherit>=q/100 and innovate<eps/100))
                    assert np.array_equal(source,regenerated[1:])
                    for arm in ARMS:
                        row=idx[root,condition,arm]
                        if 'error' in row:
                            continue
                        seq=data[f'r{root}_{condition}_{arm}_events']
                        assert np.all((seq==0)|(seq==1)) and arrayhash(seq)==row['sequence_sha256']
                        task=IdentityTask(FAMILY,h,root,arm,None if arm=='identity' else 'identity',q=q,a=eps,b=eps)
                        assert np.array_equal(seq,source if arm=='identity' else seeds.shuffle(task,source,ages,6))
                        graph_hashes=seeds.hashes(task,slots,seq)
                        for g,level in row['levels'].items():
                            assert all(level[k]==v for k,v in graph_hashes[6**int(g)].items())
                        if root==1:
                            assert np.array_equal(seq,1-data[f'r0_{condition}_{arm}_events'])
                        labels=np.r_[root,seq].astype(np.int64)
                        counts=root+np.cumsum(6*seq.astype(np.int64)-labels[parent])
                        if condition=='parity' and arm=='identity':
                            assert np.all(seq!=labels[parent])
                        start=0
                        found=[]
                        for g in range(3,7):
                            stop=(6**g-1)//5
                            d=row['levels'][str(g)]
                            assert counts[stop-1]==d['active_D'] and seq[:stop].sum()==d['birth_D']
                            assert seq[start:stop].sum()==source[start:stop].sum()
                            endpoints+=1
                            if arm!='identity':
                                group=np.zeros(stop-start,dtype=int) if arm=='shuffle' else np.array([int(a).bit_length()-1 for a in ages[start:stop]])
                                for age in sorted(set(group)):
                                    mask=group==age
                                    ss,tt=seq[start:stop][mask],source[start:stop][mask]
                                    assert ss.sum()==tt.sum()
                                    found.append(dict(start=start,stop=stop,age_bin='all' if arm=='shuffle' else str(age),count=int(mask.sum()),D_count=int(ss.sum()),changed=int(np.count_nonzero(ss!=tt))))
                                    strata+=1
                            start=stop
                        if arm!='identity':
                            assert row['strata']==found
                        if h in (1,len(records)):
                            native.replay_graphs(task,row,slots,seq)
                        checks+=1
                        nvalid+=1
        if nvalid==18:
            v=[]
            for condition,_,_ in CONDITIONS:
                for sh in ARMS[1:]:
                    for r in (0,1):
                        a,b=(idx[r,condition,arm]['levels']['6']['diagnostics']['10'] for arm in ('identity',sh))
                        if a['status']!='COMPUTED' or b['status']!='COMPUTED':
                            break
                        v.append(b['F64']-a['F64'])
            if len(v)==12:
                vectors.append(v)
    summary=json.loads((folder/'summary.json').read_text())['g6/10']
    x=np.asarray(vectors)
    assert len(x)==summary['complete']
    for i,k in enumerate(summary['cells']):
        mean=x[:,i].mean()
        width=t.ppf(1-.025/12,len(x)-1)*x[:,i].std(ddof=1)/np.sqrt(len(x))
        np.testing.assert_allclose(summary['cells'][k]['simultaneous_ci'],[mean-width,mean+width],rtol=3e-12,atol=2e-12)
    print(json.dumps(dict(histories=len(records),complete=len(x),sequences=checks,strata=strata,endpoint_count_checks=endpoints,
                          independent_graph_replays=[1,len(records)],intervals=12),indent=2))

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--folder',type=Path,required=True)
    parser.add_argument('--replay',action='store_true')
    args=parser.parse_args()
    audit(args.folder)
    if args.replay:
        with tempfile.TemporaryDirectory() as output:
            subprocess.run([sys.executable,str(HERE/'target.py'),'--output',output],check=True)
            out=Path(output)
            files=list(args.folder.glob('h*'))+[args.folder/'summary.json']
            for p in files:
                assert p.read_bytes()==(out/p.name).read_bytes(),p
            print('Replayed',len(files),'artifacts byte-for-byte')
