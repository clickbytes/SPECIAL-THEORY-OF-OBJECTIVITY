"""Reconstruct local and far exchanges independently from the recorded four-slot groups."""
from collections import Counter
import hashlib
from itertools import product
import json
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
BASE = HERE.parent/'recovery05'
sys.path.insert(0,str(HERE.parent/'review04'))
from check04 import Network, shock, distances, gap, adj, traps
from selection import first_feasible


def validate_graph(edges, original):
    links = [set() for _ in range(174)]
    for u,v in edges:
        assert 0<=u<174 and 0<=v<174 and u!=v and v not in links[u]
        links[u].add(v)
        links[v].add(u)
    assert list(map(len,links)) == np.bincount(np.ravel(original)).tolist()
    queue, seen = [0], {0}
    for v in queue:
        for w in links[v]:
            if w not in seen:
                queue.append(w)
                seen.add(w)
    assert len(seen)==174


def reconstruct(original, groups):
    local, far = original.copy(), original.copy()
    initial = set(map(frozenset,original))
    dist = distances(np.asarray(original))
    changed = set()
    lengths = {'local':[], 'far':[]}
    assert len(groups)==5
    for slots, far_partners in groups:
        a,b,c,d = slots
        assert all(type(i) is int and 0<=i<len(original) for i in slots)
        assert len(set(slots))==4 and set(slots).isdisjoint(changed)
        assert len({v for i in slots for v in original[i]}) == 8
        assert tuple(far_partners) in ((c,d,a,b),(d,c,b,a))
        changed.update(slots)
        for arm, graph, partners in [('local',local,(b,a,d,c)), ('far',far,far_partners)]:
            for i,j in zip(slots, partners):
                x,y = original[i]
                z,w = original[j]
                assert len({x,y,z,w})==4
                graph[i]=(x,w)
                assert frozenset((x,w)) not in initial
                length=int(dist[x,w])
                assert (2<=length<=4 if arm=='local' else length>=10)
                lengths[arm].append(length)
                if slots.index(i)<slots.index(j):
                    graph[j]=(z,y)
                    validate_graph(graph,original)
    for graph in (local,far):
        assert {i for i,e in enumerate(graph) if e!=original[i]}==changed
        assert [x for x,y in graph]==[x for x,y in original]
        assert Counter(y for x,y in graph)==Counter(y for x,y in original)
    assert len(changed)==20
    return {'local':local,'far':far}, lengths


def draw(h,s):
    return np.random.Generator(np.random.PCG64([0x52564335,h,s]))


def verify():
    arms = ('control','local','far','local_passive','far_passive')
    data = json.loads((BASE/'observations.json').read_text())
    records = {(r['history'],r['root'],r['g'],r['arm']):r for r in data}
    assert len(records)==len(data)==960
    lengths = {'far':Counter(),'local':Counter()}
    errors=[]
    gaps={}
    with np.load(BASE/'snapshots.npz',allow_pickle=False) as archive:
        for h,root in product(range(1,33), (0,1)):
            streams = [draw(h,i) for i in range(4)]
            base = Network(root)
            nets = {'control':base}
            slots = []
            info = {name:records[h,root,3,name]['switch_info'] for name in arms}
            for g in (3,4,5):
                while len(slots) < (6**g-1)//5:
                    slot = int(streams[0].integers(1+5*len(slots)))
                    slots.append(slot)
                    choices = [stream.random() for stream in streams[1:]]
                    for name, net in nets.items():
                        birth = base.bits[-1] if name.endswith('_passive') else net.branch(slot,*choices)[1]
                        net.change(slot, birth)
                if g==3:
                    groups = parse(info)
                    predicted, counts, eligible = first_feasible(base.edges,distances(np.asarray(base.edges)),draw(h,5))
                    assert groups==predicted
                    for kind in ("local","far"):
                        assert counts==info[kind]["rejected"] and eligible==info[kind]["eligible"]
                    changed, hist = reconstruct(base.edges,groups)
                    for kind in ('local','far'):
                        lengths[kind].update(hist[kind])
                        switches = info[kind]['switches']
                        assert [x for item in switches for x in item['distances']] == distances_for_switches(base.edges,changed[kind],switches)
                        for label in (kind,kind+'_passive'):
                            assert info[label]==info[kind]
                            nets[label]=shock(base,changed[kind])
                for name, net in nets.items():
                    key = f'h{h}_r{root}_g{g}_{name}'
                    row = records[h,root,g,name]
                    assert row['switch_info']==info[name]
                    for field,values in [('edges',net.edges),('tags',net.tags()),
                                         ('births',list(net.bits)),('slots',slots)]:
                        raw = archive[key+'_'+field]
                        assert np.array_equal(raw,values), (key,field)
                        if field in ('edges','tags'):
                            assert hashlib.sha256(raw.tobytes()).hexdigest()==row[field+'_sha256']
                    a = adj(np.asarray(net.edges),len(net.links))
                    assert row['n']==len(net.links) and row['m']==len(net.edges)
                    if g==5:
                        assert abs(row['f64']-traps(a))<1e-14
                        value, residual, steps = gap(a)
                        error = abs(value/row['gap']-1)
                        assert error < 1e-7
                        gaps[key]=value
                        errors.append((error,residual,steps))
    return dict(graphs=len(records), lengths=lengths, max_relative_g5_gap=max(x[0] for x in errors),
                max_residual=max(x[1] for x in errors), max_iterations=max(x[2] for x in errors),g5=gaps)


def distances_for_switches(original,final,switches):
    dist = distances(np.asarray(original))
    values=[]
    for item in switches:
        i,j = item['slots']
        assert item['removed']==[list(original[i]),list(original[j])]
        assert item['added']==[list(final[i]),list(final[j])]
        values.extend(int(dist[x,y]) for x,y in item['added'])
    return values


def parse(info):
    local = info['local']['switches']
    far = info['far']['switches']
    assert len(local)==len(far)==10
    groups=[]
    for i in range(0,10,2):
        chunk = local[i:i+2]+far[i:i+2]
        assert {x['block'] for x in chunk} == {i//2}
        slots = [j for item in local[i:i+2] for j in item['slots']]
        pairing = {}
        for item in far[i:i+2]:
            u,v=item['slots']
            pairing[u],pairing[v]=v,u
        groups.append((slots,[pairing[j] for j in slots]))
    return groups


if __name__ == '__main__':
    result = verify()
    print({k:v for k,v in result.items() if k!='g5'})
    (HERE/'verified.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
