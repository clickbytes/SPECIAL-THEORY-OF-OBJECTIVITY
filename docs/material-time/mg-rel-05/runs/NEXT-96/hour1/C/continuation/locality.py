"""Post hoc ARC-C2 same-path return support, no new histories or probes."""
import json
import numpy as np
from scipy import sparse
from verify import HERE,MG,sha,build,replay


def support(graphs):
    n = 37326
    a,b = [(np.sort(g,axis=1).astype(np.int64)@np.array([n,1])) for g in graphs]
    edit = np.setxor1d(a,b)
    assert len(edit)==40
    changed = np.unique(np.r_[edit//n,edit%n])
    common = np.intersect1d(a,b)
    u,v = divmod(common,n)
    s = sparse.csr_matrix((np.ones(len(u)),(u,v)),shape=(n,n))
    s = s+s.T
    near = np.zeros(n,dtype=bool)
    near[changed] = True
    # At iteration j, near marks common-graph distances < j.
    allowed = []
    for j in range(1,9):
        if j in (1,2,4,8):
            allowed.append(~near)
        near |= (s@near)>0
    return np.stack(allowed)


def main():
    rows = []
    with build() as lib,np.load(MG/'recovery05/snapshots.npz',allow_pickle=False) as z:
        for h in range(1,33):
            row = json.loads((HERE/f'records/h{h:02d}.json').read_text())['record']
            streams = [np.random.default_rng([0x4e394346,h,s]) for s in range(4)]
            bounds = np.arange(216,46656,5,dtype=np.int32)
            slots = streams[0].integers(bounds,dtype=np.int32)
            noise = [gen.random(len(slots)) for gen in streams[1:]]
            assert sha(slots)==row['slot_sha256']
            for r,rec in enumerate(row['records']):
                prefix = f'h{h}_r{r}_g3_'
                births = np.empty(len(slots),dtype=np.uint8)
                lib.control(len(slots),z[prefix+'control_edges'],z[prefix+'control_tags'],
                            slots,*noise,births)
                assert sha(births)==rec['births_sha256']
                graphs = []
                for arm in ('local_passive','far_passive'):
                    graph = replay(z[prefix+arm+'_edges'],slots,births)
                    assert sha(graph)==rec['graph_sha256'][arm]
                    graphs.append(graph)
                mask = support(graphs)
                rows.append(dict(h=h,r=r,all_vertices=mask.sum(axis=1).tolist(),
                                 original=mask[:,:174].sum(axis=1).tolist(),
                                 probed=mask[:,row['sources']].sum(axis=1).tolist()))
    fractions = {k:(np.mean([d[k] for d in rows],axis=0)/size).tolist()
                 for k,size in [('all_vertices',37326),('original',174),('probed',8)]}
    print(json.dumps(dict(ticks=[2,4,8,16],fractions=fractions,counts=rows),indent=2))


if __name__=='__main__':
    main()
