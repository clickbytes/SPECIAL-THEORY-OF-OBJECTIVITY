"""Audit A3 by odd-component obstructions and certified constructive switches."""
import csv
import json
from itertools import combinations
from pathlib import Path
import sys
import numpy as np
HERE=Path(__file__).resolve().parent
B=HERE.parent
sys.path[:0]=[str(B),str(B/'B3')]
from evidence import SNAP,digest,receipt,write
from independent import solve
A3=B.parent/'A/A3'
BANDS={'short':(2,4),'middle':(5,9),'far':(10,173),'far10':(10,19),'far20':(20,173)}


def adjacency(edges):
    out=[set() for _ in range(174)]
    for u,v in edges:
        assert u!=v and v not in out[u]
        out[u].add(v)
        out[v].add(u)
    return out


def bfs(adj,s):
    distance=[-1]*174
    distance[s]=0
    queue=[s]
    for v in queue:
        for i in adj[v]:
            if distance[i]<0:
                distance[i]=distance[v]+1
                queue.append(i)
    assert len(queue)==174
    return distance


def legal(edges,lengths,i,j,band):
    a,b=edges[i]
    c,d=edges[j]
    lo,hi=BANDS[band]
    return len({a,b,c,d})==4 and lo<=lengths[a][d]<=hi and lo<=lengths[c][b]<=hi


def obstruct(edges,lengths,slots,band):
    adj={i:{j for j in slots if legal(edges,lengths,i,j,band)} for i in slots}
    # A perfect matching would need a distinct removed partner for every
    # odd component of the remaining compatibility graph.
    for size in range(10):
        for removed in combinations(slots,size):
            unseen=set(slots).difference(removed)
            odd=[]
            while unseen:
                component=[unseen.pop()]
                for i in component:
                    new=adj[i].intersection(unseen)
                    component.extend(new)
                    unseen.difference_update(new)
                if len(component)%2:
                    odd.append(sorted(component))
            if len(odd)>size:
                return dict(removed=list(removed),odd_components=sorted(odd))
    raise AssertionError('No matching obstruction found')


def cuts(edges):
    b,s=solve(edges,174)
    return b,s+433*b


def verify(edges,lengths,slots,band,witness,z):
    pairs=[tuple(map(int,item.split('-'))) for item in witness.split()]
    assert sorted(j for pair in pairs for j in pair)==slots
    current=edges.copy()
    for i,j in pairs:
        assert legal(edges,lengths,i,j,band)
        a,b=current[i]
        c,d=current[j]
        current[i],current[j]=(a,d),(c,b)
        bfs(adjacency(current),0)
    count,computed=cuts(current)
    assert computed==int(z)
    return count


def main():
    fixed=A3/'eligibility.csv'
    redesigned=A3/'revision/revised.csv'
    inputs=[SNAP,HERE/'PROTOCOL.md',B/'B3/independent.py']
    for path in (fixed,redesigned):
        source=path.parent/'receipt.json'
        assert digest(path)==json.loads(source.read_text())['output_sha256']
        inputs.extend((path,source))
    assert digest(SNAP)=='f21a5146bcc7d5abe7885703dc7fcbfdd66ea3fb7c4a11fbf042dc7ad3b725be'
    with fixed.open() as stream:
        original={(int(row['history']),int(row['root']),row['band']):row for row in csv.DictReader(stream)}
    with redesigned.open() as stream:
        revised={(int(row['history']),int(row['root'])):row for row in csv.DictReader(stream)}
    hits={b:0 for b in BANDS}
    certificates=[]
    exact=[]
    changed=[]
    spans=np.zeros((32,2))
    flexible=np.zeros((32,2,3),bool)
    fixed_valid=np.zeros((32,2),bool)
    originals=[]
    with np.load(SNAP) as archive:
        for h in range(1,33):
            for r in (0,1):
                key=f'h{h}_r{r}_g3_'
                edges=[tuple(e) for e in archive[key+'control_edges'].tolist()]
                adj=adjacency(edges)
                distances=[bfs(adj,u) for u in range(174)]
                z0=cuts(edges)[1]
                for arm in ('local','far'):
                    archived=archive[key+arm+'_edges'].tolist()
                    changed_slots=[i for i,(before,after) in enumerate(zip(edges,archived)) if before!=tuple(after)]
                    if arm=='local': fixed_slots=changed_slots
                    else: assert fixed_slots==changed_slots
                assert len(fixed_slots)==20
                for band in BANDS:
                    row=original.pop((h,r,band))
                    assert int(row['Z0'])==z0 and list(map(int,row['slots'].split()))==fixed_slots
                    if row['status']=='no_matching':
                        certificate=obstruct(edges,distances,fixed_slots,band)
                        certificates.append(dict(history=h,root=r,band=band,**certificate))
                    else:
                        assert row['status']=='witness'
                        verify(edges,distances,fixed_slots,band,row['witness'],row['witness_Z'])
                        hits[band]+=1
                        if band=='middle':
                            fixed_valid[h-1,r]=True
                            originals.append(float(row['triple_span_Z0']))
                alt=revised.pop((h,r))
                slots=list(map(int,alt['slots'].split()))
                assert len(set(slots))==len(slots)==20 and int(alt['Z0'])==z0
                counts=[]
                zs=[]
                for j,band in enumerate(('short','middle','far')):
                    counts.append(verify(edges,distances,slots,band,alt[band+'_switches'],alt[band+'_Z']))
                    verify(edges,distances,slots,band,alt[band+'_alt_switches'],alt[band+'_alt_Z'])
                    zs.append(int(alt[band+'_Z']))
                    flexible[h-1,r,j]=alt[band+'_Z']!=alt[band+'_alt_Z']
                    assert flexible[h-1,r,j]==(int(alt[band+'_distinct_Z'])>1)
                span=max(zs)-min(zs)
                assert span==int(alt['span']) and abs(span/z0-float(alt['span_Z0']))<1e-14
                spans[h-1,r]=span/z0
                if not span:
                    exact.append(dict(history=h,root=r,B=counts,Z=zs[0]))
                    if len(set(counts))>1:
                        changed.append([h,r])
    assert not original and not revised
    thresholds={str(t):dict(graphs=int((spans<=t).sum()),paired_histories=int((spans<=t).all(axis=1).sum()))
                for t in (0,.01,.05,.10)}
    result=dict(original_successes=hits,original_paired_histories=(np.where(fixed_valid.all(axis=1))[0]+1).tolist(),
                smallest_reported_original_span=min(originals),revised_thresholds=thresholds,
                alternatives_per_band=flexible.sum(axis=(0,1)).tolist(),
                all_three_vary=int(flexible.all(axis=2).sum()),
                all_three_vary_paired=int(flexible.all(axis=(1,2)).sum()),
                equal_Z_but_unequal_B=changed,equal_Z_cases=exact,
                obstruction_count=len(certificates),obstructions=certificates)
    output=HERE/'audit.json'
    write(output,result)
    receipt('a3-review',output,'check.py',inputs,
        dict(original_witnesses=sum(hits.values()),odd_component_obstructions=len(certificates),
             revised_witnesses=384,prefix_checks=10*(sum(hits.values())+384)),
        'BFS for lengths and every switch prefix. Iterative low-link cut totals. Explicit odd-component certificates.',
        'Exact for listed witnesses and original matching obstructions. Bounded optimization not rerun.',
        'Revised controls used for search. No prospective yield or causal claim.',
        'Check joint support on independent inputs before any transfer release.')
    print({k:v for k,v in result.items() if k not in ('obstructions','equal_Z_cases')})


if __name__=='__main__':
    main()
