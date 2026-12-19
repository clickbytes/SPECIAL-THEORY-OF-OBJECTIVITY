from bench import *
from fast_spectrum import spectrum
import json
folder=extend.DATA/run.label(5,75,101,'lineage')
for g in [7,6]:
    dat=np.load(folder/f'g{g}-base.npz')
    n=int(dat['n']);A,d=run.core.adjacency(dat['edges'],n)
    L=(eye(n)-diags(1/np.sqrt(d))@A@diags(1/np.sqrt(d))).tocsr()
    archived=json.loads((folder/f'g{g}-base-spectrum.json').read_text())
    t=time.monotonic();new=spectrum(L,d,run.model_number(5,75),101,g);elapsed=time.monotonic()-t
    old=archived['spectrum']
    report=dict(g=g,seconds=elapsed,archive_seconds=archived['seconds'],old_plateau=old['plateau'],new_plateau=new['plateau'])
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
    (here/f'validation-g{g}.json').write_text(json.dumps(report,indent=2))
    print(report,flush=True)
