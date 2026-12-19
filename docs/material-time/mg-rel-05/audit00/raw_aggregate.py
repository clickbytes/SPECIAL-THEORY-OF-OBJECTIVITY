"""Independent arithmetic aggregation of six archived paired histories."""
from pathlib import Path
import json
import numpy as np
HIST=Path('/home/ppotepa/git/labs/physics/STO-MGREL05-history/docs/material-time/mg-rel-04')
OUT=Path(__file__).resolve().parent

def load(path):return json.loads(path.read_text())
def interval(values,word):
    arr=np.asarray(values,float)
    indices=np.random.default_rng(np.random.SeedSequence([20261221,8,0,800,word])).integers(0,len(arr),(10000,len(arr)))
    return dict(n=len(arr),mean=float(arr.mean()),min=float(arr.min()),max=float(arr.max()),ci95=np.quantile(arr[indices].mean(axis=1),[.025,.975]).tolist())
def row(root,rep,branch,name):return load(HIST/'data'/f'q050-e025-r{root}-h{rep}-{branch}'/name)
summary=load(HIST/'cheap-results.json');pair=next(x for x in summary['pairs'] if x['parameters']==[50,25]);comparison=load(HIST/'depth-comparison.json')
rows=[]
for root in (0,1):
    F=[];trap=[];PR=[]
    for rep in range(121,127):
        c,s=[row(root,rep,b,'g7-10.json') for b in ('candidate','shuffle')]
        assert c['D_count']==s['D_count'];F.append(s['bridges']['F64']-c['bridges']['F64'])
        c,s=[row(root,rep,b,'g7-10-modes.json')['modes']['16'] for b in ('candidate','shuffle')]
        assert c['status']==s['status']=='COMPUTED';trap.append(s['trap_share']['64']-c['trap_share']['64']);PR.append(c['PR']-s['PR'])
    # Model word = 100000+2*(100*50+25)+root; shuffle index 3.
    cheapword=(100000+2*(100*50+25)+root)*1000+700+30+1
    depthword=900000+root*1000+70+1
    result=dict(root=root,F64=interval(F,cheapword),rank16_trap_share=interval(trap,depthword),PR=interval(PR,depthword))
    native=next(g for g in comparison['groups'] if (g['root'],g['generation'],g['tag'])==(root,7,'10'))
    assert result['F64']==pair['comparisons'][str(root)]['7']['10']['shuffle']['F64']
    assert result['rank16_trap_share']==native['trap_share_benefit'] and result['PR']==native['PR_benefit']
    rows.append(result)
# Root equivalence independently reconstruct from both candidate roots using six paired histories.
active=[];cumulative=[]
for rep in range(121,127):
    d,t=[row(r,rep,'candidate','g7-base.json') for r in (1,0)]
    active.append(d['local']['active_D_share']-t['local']['active_D_share'])
    cumulative.append(d['realized_p']-t['realized_p'])
word=(100000+2*(100*50+25))*1000+70
roots=dict(active=interval(active,word),cumulative=interval(cumulative,word))
assert all(roots[k]==pair['branches']['candidate']['roots']['7'][k] for k in roots)
result=dict(pair=[50,25],groups=rows,root_differences=roots,exact=True)
(OUT/'raw-aggregate.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result),flush=True)
