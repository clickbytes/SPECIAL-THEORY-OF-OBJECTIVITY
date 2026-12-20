"""Generate real audited bridge trap artifacts for explicitly blocked legacy variant metrics."""
import hashlib
from pathlib import Path
import numpy as np


def audit_row(path, task, runner):
    row=runner.load_row(path)
    if row is None or row.get('status')!='COMPUTED':
        raise ValueError(f'not a computed graph snapshot: {path}')
    if row.get('legacy_metrics_status')!='BLOCKED' or task.initial_graph=='single_edge':
        raise ValueError('variant legacy metric scope required')
    if row['task'] != task.as_dict():
        raise ValueError('task mismatch')
    m=runner.m
    raw=path.with_suffix('.npz')
    snapshot=m.mg4.run.hash_file(raw)
    if snapshot!=row['snapshot_sha256']:
        raise ValueError('snapshot checksum mismatch')
    with np.load(raw,allow_pickle=False) as data:
        n=int(data['n']);edges=np.asarray(data['edges'],dtype=np.int64)
    g=row['generation']
    expected= dict(runner.targets_for_initial(g,task.initial_graph))[g]
    initial_m={'path_2':2,'triangle':3}[task.initial_graph]
    if n!=expected or n!=row['n'] or len(edges)!=initial_m*6**g:
        raise ValueError('variant size mismatch')
    graph=m.mg4.run.hash_edges(edges)
    if graph!=row['graph_sha256']:
        raise ValueError('graph checksum mismatch')
    native=m.mg4.trap_audit
    neighbors=native.adjacency(edges,n)
    cuts=native.cut_intervals(neighbors)
    cutoffs=[16,64,256,1024,int(.01*n),int(.05*n),n//2]
    counts=native.union_counts(cuts,n,cutoffs)
    degree=np.array([len(x) for x in neighbors])
    assert np.min(degree)>0 and degree.sum()==2*len(edges)
    adj,csr_degree=m.mg4.run.core.adjacency(edges,n)
    independent,masks=m.mg4.run.core.bridges(adj,csr_degree)
    assert np.array_equal(degree,csr_degree) and independent['count']==len(cuts)
    for k in (16,64):assert int(np.count_nonzero(masks[k]))==counts[str(k)]
    if row['fraction']:
        base=path.with_name(path.name.replace('-10','-base'))
        source=runner.load_row(base)
        assert m.mg4.run.hash_file(base.with_suffix('.npz'))==source['snapshot_sha256']
        with np.load(base.with_suffix('.npz'),allow_pickle=False) as data:
            base_edges=np.asarray(data['edges'],dtype=np.int64)
        assert m.mg4.run.hash_edges(base_edges)==source['graph_sha256']
        assert np.array_equal(degree,np.bincount(base_edges.ravel(),minlength=n))
        a={tuple(sorted(e)) for e in base_edges.tolist()}
        b={tuple(sorted(e)) for e in edges.tolist()}
        assert len(a)==len(b)==len(edges)
        assert len(a-b)==row['perturbation']['changed']
        assert abs(len(a-b)/len(a)-row['perturbation']['achieved'])<1e-14
    return dict(path=str(path.relative_to(runner.HERE)),p=row['p'],history=row['history'],family=row['family'],
                branch=row['branch'],generation=g,fraction=row['fraction'],n=n,
                actual_p=row['realized_p'],D_count=row['D_count'],bridge_count=len(cuts),
                max_smaller_side=max((min(s,n-s) for _,s,_,_ in cuts),default=0),
                F={key:value/n for key,value in counts.items()},degree_sum=int(degree.sum()),
                schema='mgrel05.variant-trap-audit-v1',legacy_metrics_status='BLOCKED',
                source_graph_sha256=graph,source_snapshot_sha256=snapshot,
                method_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                independent_csr_bridge_counts={str(k):int(np.count_nonzero(masks[k])) for k in (16,64)})


def augment(task,gmax,metrics,runner):
    if task.initial_graph=='single_edge' or metrics!='cheap':return []
    paths=[]
    for g in (6,7):
        if g>gmax:continue
        for tag in ('base','10'):
            path=runner.cheap_path(task,g,tag)
            row=runner.load_row(path)
            if row is None:raise ValueError(f'missing native graph {path}')
            if row.get('status')=='BLOCKED':continue
            audit_path=path.with_name(path.stem+'-trap.json')
            result=audit_row(path,task,runner)
            if audit_path.exists():
                if runner.load_row(audit_path)!=result:
                    raise ValueError(f'existing variant trap evidence differs: {audit_path}')
            else:
                runner.m.mg4.run.atomic_json(audit_path,result)
            paths.append(audit_path)
    return paths
