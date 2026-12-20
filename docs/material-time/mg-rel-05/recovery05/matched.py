"""Generate REC05 by changing only the REC04 intervention and seed namespace."""
from pathlib import Path
import copy
import sys
from unittest.mock import patch
import numpy as np
from scipy.sparse.csgraph import connected_components, dijkstra

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from recovery04 import generate as parent

NS = 0x52564335


def attempt(edges, pairs, distance, block):
    changed = edges.copy()
    records = []
    for i,j in pairs:
        (a,b),(c,d) = changed[i],changed[j]
        added = [(a,d),(c,b)]
        record = dict(block=block, slots=[i,j], removed=[changed[i],changed[j]], added=added,
                      distances=[int(distance[u,v]) for u,v in added])
        changed[i],changed[j] = added
        if len({tuple(sorted(e)) for e in changed}) != len(changed):
            return None
        adj = parent.matrix(changed,len(distance))
        if connected_components(adj,directed=False,return_labels=False) != 1:
            return None
        records.append(record)
    return changed,records


def shock(base,h):
    old = base.edges
    n = len(base.incident)
    distance = dijkstra(parent.matrix(old,n),directed=False,unweighted=True)
    u,v = np.array(old).T
    span = distance[u[:,None],v]
    ok = (span>=2) & (span<=4)
    eligible = [(int(i),int(j)) for i,j in zip(*np.where(np.triu(ok & ok.T,1)))
                if len({*old[i],*old[j]})==4]
    order = np.random.default_rng([NS,h,5]).permutation(len(eligible))
    pairs = [eligible[i] for i in order]
    used = set()
    edges = {k:old.copy() for k in ('local','far')}
    switches = {k:[] for k in edges}
    rejected = dict(overlap=0,local=0,length=0,far=0)

    def select(block):
        for idx,(a,b) in enumerate(pairs):
            if a in used or b in used:
                continue
            for c,d in pairs[idx+1:]:
                if c in used or d in used or len({*old[a],*old[b],*old[c],*old[d]}) != 8:
                    rejected['overlap'] += 1
                    continue
                local = attempt(edges['local'], [(a,b),(c,d)], distance, block)
                if local is None:
                    rejected['local'] += 1
                    continue
                for cross in ([(a,c),(b,d)],[(a,d),(b,c)]):
                    if any(min(span[i,j],span[j,i])<10 for i,j in cross):
                        rejected['length'] += 1
                        continue
                    far = attempt(edges['far'],cross,distance,block)
                    if far is not None:
                        return (a,b,c,d), local,far
                    rejected['far'] += 1
        raise RuntimeError(f'no feasible block {block}, rejected {rejected}')

    for block in range(5):
        slots,local,far = select(block)
        used.update(slots)
        for k,(new,extra) in [('local',local),('far',far)]:
            edges[k] = new
            switches[k].extend(extra)
    graphs,info = dict(control=base),{}
    for k in edges:
        assert {i for i,e in enumerate(old) if e!=edges[k][i]}==used and len(used)==20
        assert np.array_equal(np.bincount(np.ravel(old)), np.bincount(np.ravel(edges[k])))
        graph = copy.deepcopy(base)
        graph.edges = edges[k]
        graph.reindex(n)
        graphs[k] = graph
        graphs[k+'_passive'] = copy.deepcopy(graph)
        info[k] = dict(switches=switches[k], rejected=rejected, eligible=len(pairs))
    return graphs,info


def main():
    with patch.object(parent,'HERE',HERE), patch.object(parent,'NS',NS), patch.object(parent,'shock',shock):
        parent.main()


if __name__ == '__main__':
    main()
