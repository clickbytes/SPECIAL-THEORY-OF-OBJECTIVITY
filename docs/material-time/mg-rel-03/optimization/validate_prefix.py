from bench import *
from fast_spectrum import spectrum
from exact_prefix import Probe as ExactProbe
import json, hashlib, argparse
parser=argparse.ArgumentParser();parser.add_argument('case',choices=['g6-shuffle','g7-random','g7-lineage','g6-T']);args=parser.parse_args()
g=int(args.case[1]);mode=args.case[3:];p=0 if mode=='T' else 75;branch={'T':'iid','shuffle':'shuffle'}.get(mode,'lineage');folder=extend.DATA/run.label(5,p,101,branch)
variant='random-spectrum' if mode=='random' else 'base'
path=folder/f'g{g}-{variant}.npz';dat=np.load(path)
n=int(dat['n']);A,d=run.core.adjacency(dat['edges'],n)
L=(eye(n)-diags(1/np.sqrt(d))@A@diags(1/np.sqrt(d))).tocsr()
zero_residual=float(np.linalg.norm(L@np.sqrt(d/d.sum())));assert zero_residual<1e-10
archive=folder/(f'g{g}-random-spectrum.json' if mode=='random' else f'g{g}-base-spectrum.json');archived=json.loads(archive.read_text())
model=run.model_number(5,p)+(1000 if mode=='random' else 0)
t=time.monotonic();new=spectrum(L,d,model,101,g,probe_class=ExactProbe);elapsed=time.monotonic()-t
old=archived['spectrum']
report=dict(case=args.case,zero_residual=zero_residual,seconds=elapsed,archive_seconds=archived['seconds'],graph_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),archive_sha256=hashlib.sha256(archive.read_bytes()).hexdigest(),old_plateau=old['plateau'],new_plateau=new['plateau'])
report['stages']=[]
for x,y in zip(old['stages'],new['stages']):
    errors={}
    for mask in ('nominal','robust','nested','split'):
        errors[mask+'_diff']=int(np.count_nonzero(np.array(x[mask])!=np.array(y[mask])))
    for block in ['lower','higher','first','second']:
        for field in ['P','ds','slope','P_se','ds_se','slope_se']:
            errors[block+'_'+field]=float(np.max(np.abs(np.array(x[block][field])-np.array(y[block][field]))))
    report['stages'].append(errors)
report['stage_counts']=[len(old['stages']),len(new['stages'])]
(here/f'prefix-{args.case}.json').write_text(json.dumps(report,indent=2))
print(args.case,elapsed,report['stage_counts'],report['old_plateau'],report['new_plateau'],max(v for s in report['stages'] for v in s.values()),flush=True)
