"""No transport code imported. Delete edges literally, counting original volumes."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from evidence import B, MG, Q, SNAP, TRANS, digest, receipt, write
from decimal import Decimal as D, localcontext, ROUND_FLOOR, ROUND_CEILING
import csv
import json
import numpy as np


def deletion(edges):
    adjacency = [[] for _ in range(max(max(x) for x in edges)+1)]
    for i,(u,v) in enumerate(edges):
        adjacency[u].append((i,v))
        adjacency[v].append((i,u))
    cuts = {}
    m = len(edges)
    for i,(u,v) in enumerate(edges):
        reached = {u}
        queue = [u]
        vol = 0
        for w in queue:
            vol += len(adjacency[w])
            for j,y in adjacency[w]:
                if i!=j and y not in reached:
                    reached.add(y)
                    queue.append(y)
            if v in reached:
                break
        if v not in reached:
            cuts[i] = (vol,2*m-vol,sorted(reached))
    s = sum(u*v for u,v,_ in cuts.values())
    z = sum((u+1)*(v+1) for u,v,_ in cuts.values())
    assert z == s + (2*m+1)*len(cuts)
    return dict(B=len(cuts),S=s,Z=z,U=s/(2*m*m)),cuts


def exhaustive():
    states = [[(0,1)]]
    checked = []
    for _ in range(3):
        next_states = []
        for edges in states:
            m = len(edges)
            n = 1+max(max(e) for e in edges)
            summary,_ = deletion(edges)
            b,s,z = summary['B'], summary['S'], summary['Z']
            for T in (0,1):
                totals = dict(B=0,S=0,Z=0)
                for j,(u,v) in enumerate(edges):
                    patch = ([(u,n),(n,v),(n,n+1),(n+1,n+2),(n+2,n+3),(n+3,n+1)] if T else
                             [(u,n),(n,n+1),(n,n+2),(n+1,n+3),(n+2,n+3),(n+3,v)])
                    child = edges[:j]+edges[j+1:]+patch
                    next_states.append(child)
                    row,_ = deletion(child)
                    for key in totals:
                        totals[key] += row[key]
                assert totals==dict(B=(m+1)*b+m*T,S=(m+11)*s+10*m*b+7*m*(2*m+3)*T,
                                    Z=(m+11)*z+m*(16*m+32)*T)
        checked.append(len(next_states))
        states = next_states
    return checked


def composition():
    with (TRANS/'cumulative.csv').open() as stream:
        published = {int(r[0]):r[1:] for r in list(csv.reader(stream))[1:]}
    with localcontext() as ctx:
        ctx.prec = 48
        p,w,z,f = D(1),D(0),D(0),D(0)
        sums = [D(0),D(0)]
        for m in range(1,6**7,5):
            for i,sign in enumerate((-1,1)):
                sums[i] += p+sign*2*f
            m = D(m)
            p *= 1-D('1.5')/(m+5)
            f += (D('2.25')*z/m-D('1.5')*f)/(m+5)
            z += (13*w/32-13*z/8)/m
            w += 1+(D(2)/3-w)/m
            if m+5 in published:
                active = [p-2*f,p+2*f]
                cumulative = [((m+5)*x-1+y)*5/(6*(m+4)) for x,y in zip(active,sums)]
                rounded = [str(x.quantize(D('0.00000001'),rounding=mode))
                           for x,mode in zip(active+cumulative,[ROUND_FLOOR,ROUND_CEILING]*2)]
                assert rounded==published[m+5]
    return published


def main():
    q = Q/'Q0/receipt.json'
    q0 = json.loads(q.read_text())
    assert q0['status']=='ACCEPTED' and q0['output_sha256']==digest(q.parent/'intake.json')
    assert digest(SNAP)=='f21a5146bcc7d5abe7885703dc7fcbfdd66ea3fb7c4a11fbf042dc7ad3b725be'
    levels = TRANS/'rec05-levels.csv'
    inputs = [q,SNAP,levels,TRANS/'cumulative.csv',TRANS/'laws.json',TRANS/'PROOFS.md']
    manifest = (TRANS/'SHA256SUMS').read_text()
    for path in inputs[2:5]:
        assert digest(path)+'  '+path.name in manifest
    with levels.open() as stream:
        published = {(int(r['history']),int(r['root']),r['arm']):r for r in csv.DictReader(stream)
                     if r['g']=='3' and r['arm'] in ('local','far')}
    pairs = []
    with np.load(SNAP) as archive:
        for h in range(1,33):
            for r in range(2):
                k = f'h{h}_r{r}_g3_'
                current = {}
                for arm in ('local','far'):
                    edges = archive[k+arm+'_edges']
                    assert np.array_equal(edges,archive[k+arm+'_passive_edges'])
                    assert np.array_equal(archive[k+arm+'_tags'],archive[k+'control_tags'])
                    record,_ = deletion(edges.tolist())
                    old = published.pop((h,r,arm))
                    assert abs(record['B']/216-float(old['bridge_fraction']))<1e-14
                    assert abs(record['U']-float(old['unavoidable']))<1e-14
                    current[arm] = record
                delta = {v:current['far'][v]-current['local'][v] for v in current['far']}
                pairs.append(dict(history=h,root=r,delta=delta,**current))
    assert not published
    laws = json.loads((TRANS/'laws.json').read_text())['passive']['REC05']
    for v in ('B','Z'):
        assert sum(p['delta'][v] for p in pairs)/64==laws['mean_delta_'+v]
    checks = exhaustive()
    envelope = composition()
    record = dict(sign='far minus local (long minus short)',g=3,M=216,
                  checks_per_depth=checks,composition_outward= envelope,pairs=pairs)
    path = B/'B1/law-check.json'
    write(path,record)
    receipt('B1',path,'check.py',inputs,dict(graphs=128,paired_histories=32,
            transitions=sum(checks),envelope_rows=len(envelope)),
            'Integer recurrence totals by direct deletion, original degree volumes. Decimal replay of composition.',
            'Deterministic. Archived B/M and U tolerance 1e-14. Eight-decimal outward envelopes.',
            'One-step exhaustion through depth three. Conditioning is at g3 only.','Review for A3 and B2.')


if __name__=='__main__':
    main()
