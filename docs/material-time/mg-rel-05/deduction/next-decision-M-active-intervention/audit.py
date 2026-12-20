"""Independently verify all matched edit signatures, source increments and intervals."""
import argparse
import collections
import json
from pathlib import Path
import sys
import numpy as np
from scipy.stats import t
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'next-decision-M-active-transfer'))
import importlib.util
spec=importlib.util.spec_from_file_location('active_transfer_audit',HERE.parent/'next-decision-M-active-transfer'/'audit.py')
common=importlib.util.module_from_spec(spec)
spec.loader.exec_module(common)

PAIRINGS=([1,0,3,2],[2,3,0,1],[3,2,1,0])

def adjacency(edges,n):
    out=[set() for _ in range(n)]
    for u,v in edges:
        assert u!=v and v not in out[u]
        out[u].add(v)
        out[v].add(u)
    return out

def distances(adj,start):
    d={start:0}
    todo=[start]
    for v in todo:
        for w in adj[v]:
            if w not in d:
                d[w]=d[v]+1
                todo.append(w)
    assert len(d)==len(adj)
    return d

def neighbor12(edges,tags,n):
    stars=[[] for _ in range(n)]
    for i,(u,v) in enumerate(edges):
        stars[u].append(i)
        stars[v].append(i)
    total=0
    for i,(u,v) in enumerate(edges):
        star=set(stars[u]+stars[v])-{i}
        total+=12*sum(1-tags[j] for j in star)//len(star)
        assert 12%len(star)==0
    return total

def verify_selection(rows):
    checked=0
    for record in rows:
        for row in record['rows']:
            if 'starts' not in row:
                continue
            untreated=row['starts']['untreated']
            edges=list(map(tuple,untreated['edges']))
            tags=untreated['tags']
            n=1+max(max(e) for e in edges)
            adj=adjacency(edges,n)
            degree=list(map(len,adj))
            current={k:edges.copy() for k in ('local','far')}
            used=set()
            span=0
            for stage in row['selection']['stages']:
                block=stage['slots']
                assert len(set(block))==4 and not used.intersection(block)
                assert len({v for i in block for v in edges[i]})==8
                before={k:neighbor12(e,tags,n) for k,e in current.items()}
                signatures={}
                for name,p in [('local',stage['low_pair']),('far',stage['high_pair'])]:
                    e=current[name]
                    for i,j in enumerate(PAIRINGS[p]):
                        if i<j:
                            a,b=block[i],block[j]
                            u,v=e[a]
                            x,y=e[b]
                            e[a],e[b]=(u,y),(x,v)
                            new=adjacency(e,n)
                            distances(new,0)
                            assert list(map(len,new))==degree
                    signatures[name]=sorted((tags[i],distances(adj,edges[i][0])[e[i][1]],
                                              degree[e[i][0]]+degree[e[i][1]]-2) for i in block)
                    assert signatures[name]==list(map(tuple,stage['signature']))
                low=neighbor12(current['local'],tags,n)-before['local']
                high=neighbor12(current['far'],tags,n)-before['far']
                assert (low,high)==(stage['low_delta'],stage['high_delta'])
                assert high-low==stage['increment']>0
                span+=high-low
                used.update(block)
            assert len(used)==20 and sorted(used)==row['selection']['slots']
            assert span==row['selection']['span']==neighbor12(current['far'],tags,n)-neighbor12(current['local'],tags,n)
            for name,e in current.items():
                assert {i for i in range(len(edges)) if e[i]!=edges[i]}==used
                assert e==list(map(tuple,row['starts'][name]['edges']))
                assert tags==row['starts'][name]['tags']
            checked+=1
    print('Independent edit audit passed',checked,'root selections',flush=True)

def primary(rows,summary):
    y=np.array([np.mean([r['kernels']['candidate']['results']['1296']['direct'] for r in x['rows']],axis=0) for x in rows])
    assert len(rows)==summary['complete']
    for j,key in enumerate(('B_over_M','U')):
        mu=y[:,j].mean()
        width=t.ppf(1-.025/2,len(rows)-1)*y[:,j].std(ddof=1)/np.sqrt(len(rows))
        cell=summary['primary'][key]
        np.testing.assert_allclose(cell['simultaneous_ci'],[mu-width,mu+width],rtol=3e-12,atol=2e-12)
    print('Independent primary intervals reproduced',flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--replay',action='store_true')
    args=parser.parse_args()
    pairs=common.inspect(HERE,64,lambda h:7776,'Controlled intervention')
    verify_selection([json.loads(p.read_text()) for p in sorted((HERE/'history').glob('*.json'))])
    primary(pairs,json.loads((HERE/'summary.json').read_text()))
    if args.replay:
        common.replay(HERE,'intervention.py')
