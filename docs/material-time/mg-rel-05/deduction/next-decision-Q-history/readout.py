"""Read the fully audited MG4 archive without changing production files."""
from pathlib import Path
import argparse
import hashlib
import json
import sys
import numpy as np


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo',type=Path,required=True)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    site=args.repo.resolve()/'docs/material-time/mg-rel-04'
    audit=json.loads((site/'depth-historical-audit.json').read_text())
    native=json.loads((site/'depth-results.json').read_text())
    assert audit['full_tasks']==1984 and audit['historical_tasks']==1660
    assert audit['counts']['recorded_graph_checks']==1660 and not audit['counts'].get('pending')
    assert all(r['status']=='CHECKED' for r in audit['records'])
    assert len(native['tasks'])==1984 and all(r['status']=='COMPUTED' for r in native['tasks'])
    sys.path.insert(0,str(site))
    import depth
    import successor as s
    import summarize as cheap
    assert len(s.HISTORIES)==6 and len(s.PAIRS)==4
    rows=[]
    for h in s.HISTORIES:
        block={}
        for pair in s.PAIRS:
            for root in s.ROOTS:
                def get(branch):
                    row=cheap.row(pair,root,h,branch,7,'10')
                    mode=depth.get(pair,root,h,branch,7,'10','modes')
                    spec=depth.get(pair,root,h,branch,7,'10','spectrum')
                    assert cheap.measured(row)
                    if cheap.measured(mode):
                        modes=mode['modes']['16']
                        assert modes['status']=='COMPUTED'
                        share,pr=modes['trap_share']['64'],modes['PR']
                    else:
                        share,pr=np.nan,np.nan
                    octaves=spec['spectrum']['plateau']['octaves'] if cheap.measured(spec) else np.nan
                    if branch=='shuffle':
                        assert row['D_count']==cheap.row(pair,root,h,'candidate',7,'10')['D_count']
                    return np.array([row['bridges']['F64'],share,pr,octaves])
                base=get('candidate')
                for branch in ('shuffle','balanced','identity'):
                    for name,v in zip(('F64','trap_rank16','PR16','octaves'),get(branch)-base):
                        block[f'{pair[0]}/{pair[1]}/r{root}/{branch}-candidate/{name}']=float(v) if np.isfinite(v) else None
        rows.append(dict(history=h,contrasts=block))
    names=list(rows[0]['contrasts'])
    x=np.array([[r['contrasts'][n] for n in names] for r in rows],dtype=float)
    assert x.shape==(6,96)
    complete=np.isfinite(x).all(axis=0)
    y=x[:,complete]
    boot=y[np.random.default_rng(2026122072).integers(6,size=(10000,6))].mean(axis=1)
    estimate=y.mean(axis=0)
    se=boot.std(axis=0,ddof=1)
    critical=np.quantile(np.max(abs(boot-estimate)/np.where(se>0,se,1),axis=1),.95,method='higher')
    contrasts={name:dict(mean=float(np.nanmean(x[:,i])),lower=None,upper=None,
                        observed=int(np.isfinite(x[:,i]).sum()),positive=int((x[:,i]>0).sum()))
               for i,name in enumerate(names)}
    for name,m,d in zip(np.array(names)[complete],estimate,se):
        contrasts[name].update(lower=float(m-critical*d),upper=float(m+critical*d))
    output=dict(coverage=audit['counts'],native_screens=native['screens'],pairs=list(s.PAIRS),histories=list(s.HISTORIES),
                full_family_columns=len(names),full_family_status='COMPUTED' if complete.all() else 'UNAVAILABLE',exploratory_complete_columns=int(complete.sum()),bootstrap_replicates=10000,rows=rows,contrasts=contrasts,
                source_sha256={f:hashlib.sha256((site/f).read_bytes()).hexdigest() for f in ('depth-historical-audit.json','depth-results.json','PROTOCOL.md','depth.py','summarize.py')})
    args.output.write_text(json.dumps(output,indent=2,allow_nan=False)+'\n')

if __name__=='__main__':
    main()
