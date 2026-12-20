"""Descriptive parent agreement and active/birth composition from fixed target readouts."""
import json
from pathlib import Path
import numpy as np
HERE=Path(__file__).resolve().parent

def main():
    records=[json.loads(p.read_text()) for p in sorted((HERE/'target').glob('h*.json'))]
    summary={}
    for g in (5,6):
        output={}
        for condition in ('null','parity','persistent'):
            for sh in ('shuffle','age_shuffle'):
                v=[]
                for record in records:
                    idx={(r['root'],r['condition'],r['arm']):r for r in record['rows'] if 'error' not in r}
                    roots=[]
                    for r in (0,1):
                        a=idx.get((r,condition,'identity'))
                        b=idx.get((r,condition,sh))
                        if not a or not b:
                            continue
                        a,b=(x['levels'][str(g)] for x in (a,b))
                        assert a['birth_D']==b['birth_D']
                        roots.append([r,a['parent_agreement'],b['parent_agreement'],a['active_D']/6**g,b['active_D']/6**g,a['birth_D']/((6**g-1)//5)])
                    if len(roots)==2:
                        v.append(roots)
                x=np.array(v,dtype=float)
                delta=x[:,:,4]-x[:,:,3]
                output[f'{condition}/{sh}']=dict(histories=len(x),source_parent_agreement=x[:,:,1].mean(axis=0).tolist(),
                    shuffle_parent_agreement=x[:,:,2].mean(axis=0).tolist(),
                    source_active_D=x[:,:,3].mean(axis=0).tolist(),shuffle_active_D=x[:,:,4].mean(axis=0).tolist(),
                    cumulative_birth_D=x[:,:,5].mean(axis=0).tolist(),mean_abs_active_difference=float(np.abs(delta).mean()),
                    exact_active_pairs=int(np.sum(delta==0)),total_root_pairs=int(delta.size))
        summary[str(g)]=output
    print(json.dumps(summary,indent=2))
if __name__=='__main__':main()
