"""Rebuild selected REC05 blocks via independent review modules."""
from evidence import BASE, LAB, Path, dump, finish, inputs, json, np, sha, sys, verify
from scipy.sparse.csgraph import connected_components

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(LAB/'review05'))
from check05 import Network, draw, parse, first_feasible, distances, reconstruct, shock, adj


def main():
    source=inputs(*verify('Q0','intake.json'),BASE/'observations.json',
                  *(LAB/name for name in ('review05/check05.py','review05/selection.py',
                    'review04/check04.py','recovery_review01/rec02_check.py','recovery_review01/audit.py')))
    records={(r['history'],r['root'],r['g'],r['arm']):r for r in json.loads((BASE/'observations.json').read_text())}
    rows=[]
    with np.load(BASE/'snapshots.npz',allow_pickle=False) as archive:
        for h in (12,20):
            for r in range(2):
                streams=[draw(h,i) for i in range(4)]
                base=Network(r)
                nets={'control':base}
                slots=[]
                for g in (3,4,5):
                    while len(base.edges)<6**g:
                        i=int(streams[0].integers(len(base.edges)))
                        slots.append(i)
                        draws=[s.random() for s in streams[1:]]
                        for arm,net in nets.items():
                            birth=base.bits[-1] if arm.endswith('passive') else net.branch(i,*draws)[1]
                            net.change(i,birth)
                    if g==3:
                        info={k:records[h,r,3,k]['switch_info'] for k in ('local','far')}
                        groups,counts,n=first_feasible(base.edges,distances(np.asarray(base.edges)),draw(h,5))
                        assert groups==parse(info)
                        changed,lengths=reconstruct(base.edges,groups)
                        removed=' '.join(map(str,sorted(i for group,_ in groups for i in group)))
                        for kind in ('local','far'):
                            assert counts==info[kind]['rejected'] and n==info[kind]['eligible']
                            for suffix in ('','_passive'):
                                nets[kind+suffix]=shock(base,changed[kind])
                    for arm,net in nets.items():
                        key=f'h{h}_r{r}_g{g}_{arm}'
                        rec=records[h,r,g,arm]
                        hashes={}
                        for field,values in [('edges',net.edges),('tags',net.tags()),('slots',slots),('births',list(net.bits))]:
                            raw=archive[key+'_'+field]
                            assert np.array_equal(raw,values)
                            hashes[field+'_sha256']=sha(raw.tobytes())
                        assert all(rec[k]==hashes[k] for k in ('edges_sha256','tags_sha256'))
                        a=adj(np.asarray(net.edges),len(net.links))
                        assert connected_components(a,directed=False,return_labels=False)==1
                        assert a.nnz==2*6**g and a.diagonal().sum()==0
                        if arm.endswith('passive'):
                            assert net.tags()==base.tags() if isinstance(net.tags(),list) else np.array_equal(net.tags(),base.tags())
                            assert np.array_equal(np.bincount(np.ravel(net.edges)),np.bincount(np.ravel(base.edges)))
                            assert sum(e!=f for e,f in zip(net.edges,base.edges))==20
                        rows.append(dict(graph=key,history=h,root=r,g=g,arm=arm,n=a.shape[0],m=6**g,
                             g3_deleted_slots=removed if arm!='control' else '',**hashes))
    assert len(rows)==60
    dump(HERE/'pairs.csv',rows)
    finish(__file__,source,['pairs.csv'],dict(graphs=len(rows),pairs=24,intermediate_switch_checks=80),
           'First feasible groups, both endpoint roles, original distances, connectivity, births, tags, degrees and slot identity.',
           'Selected archival histories only. Active tags and degrees may diverge after g3.',
           'Q verifies A1 before A2.', 'REC05 0x52564335 histories 12 and 20, streams 0..3,5')


if __name__=='__main__':
    main()
