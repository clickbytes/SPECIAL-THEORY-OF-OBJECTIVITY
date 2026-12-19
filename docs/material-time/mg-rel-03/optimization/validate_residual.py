"""Validate original zero projection and direct P/K extraction on archived cells."""
from bench import *
from exact_prefix import Probe as ExactProbe
import json
from pathlib import Path

rows=[]
for g,p,branch,tag in [(6,75,'shuffle','base'),(7,75,'lineage','random-spectrum'),(7,75,'lineage','base'),(6,0,'iid','base')]:
    graph=extend.DATA/run.label(5,p,101,branch)/f'g{g}-{tag}.npz'
    data=np.load(graph);n=int(data['n']);A,d=run.core.adjacency(data['edges'],n)
    L=(eye(n)-diags(1/np.sqrt(d))@A@diags(1/np.sqrt(d))).tocsr()
    u=np.sqrt(d/d.sum());zero_residual=float(np.linalg.norm(L@u));assert zero_residual<1e-10
    row=dict(g=g,p=p,branch=branch,tag=tag,zero_residual=zero_residual)
    if g==6:
        model=run.model_number(5,p)
        z=2*run.core.rng(model,101,200+g).integers(0,2,size=n,dtype=np.int8).astype(float)-1
        probe=ExactProbe(L,u,z);row['stages']=[]
        for orders in [(256,512),(512,1024)]:
            gs.ORDERS=orders
            old,min_ritz,steps=gs.quadrature(L,u,z,n)
            probe.advance(orders[-1]);new=np.array([probe.extract(o) for o in orders])
            error=np.max(np.abs(np.asarray(old)-new),axis=(0,2))
            row['stages'].append(dict(orders=orders,old_min_ritz=min_ritz,steps=steps,P_error=float(error[0]),K_error=float(error[1]),zero_overlap=float(abs(np.dot(u,probe.q))),q_norm_error=float(abs(np.linalg.norm(probe.q)-1))))
            assert np.all(error<1e-7)
    rows.append(row)
(here/'residual-controls.json').write_text(json.dumps(rows,indent=2))
