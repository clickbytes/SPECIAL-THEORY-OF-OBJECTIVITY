"""Recompute all recorded geometry witnesses independently, including direct bridge deletions."""
import csv
from collections import Counter
from functools import lru_cache
from pathlib import Path
import sys
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import shortest_path

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]/'A1'))
from evidence import BASE, dump, finish, inputs, sha, verify

RANGES={'short':(2,4),'middle':(5,9),'far':(10,173),'far10':(10,19),'far20':(20,173)}


def adjacency(edges):
    links=[set() for _ in range(174)]
    for x,y in edges:
        assert x!=y and y not in links[x]
        links[x].add(y)
        links[y].add(x)
    return links


def side(links,a,b=None):
    seen={a}
    stack=[a]
    while stack:
        x=stack.pop()
        for y in links[x]:
            if y not in seen and (x!=a or y!=b):
                if y==b:
                    return None
                seen.add(y)
                stack.append(y)
    return seen


def direct(edges):
    links=adjacency(edges)
    total=0
    for a,b in edges:
        component=side(links,a,b)
        if component is not None:
            v=sum(len(links[x]) for x in component)
            total+=(v+1)*(433-v)
    return total


def check(archive,row,is_revision):
    key=f"h{row['history']}_r{row['root']}_g3_control_"
    raw=archive[key+'edges']
    old=list(map(tuple,raw.tolist()))
    tags=archive[key+'tags']
    assert sha(tags.tobytes())==row['tags_sha256']
    if is_revision:
        assert sha(raw.tobytes())==row['edges_sha256']
    slots=tuple(map(int,row['slots'].split()))
    assert len(set(slots))==len(slots)==20
    u,v=raw.T
    distances=shortest_path(csr_matrix((np.ones(len(u)),(u,v)),shape=(174,174)),
                            directed=False,unweighted=True,method='D')
    deg=list(map(len,adjacency(old)))
    assert direct(old)==int(row['Z0'])
    counts=Counter()
    for band in (('short','middle','far') if is_revision else (row['band'],)):
        lo,hi=RANGES[band]
        def ok(i,j):
            (a,b),(c,d)=old[i],old[j]
            return len({a,b,c,d})==4 and lo<=distances[a,d]<=hi and lo<=distances[c,b]<=hi
        if not is_revision and row['status']=='no_matching':
            @lru_cache(None)
            def possible(left):
                if not left:
                    return True
                i=left[0]
                return any(ok(i,j) and possible(tuple(x for x in left[1:] if x!=j)) for j in left[1:])
            assert not possible(slots)
            counts['exact_empty']+=1
            continue
        records=[(row[band+p+'switches'],row[band+p+'Z']) for p in ('_','_alt_')] if is_revision else [(row['witness'],row['witness_Z'])]
        for switches,z in records:
            edges=old.copy()
            pairs=[tuple(map(int,p.split('-'))) for p in switches.split()]
            assert sorted(i for pair in pairs for i in pair)==list(slots)
            for i,j in pairs:
                assert ok(i,j)
                (a,b),(c,d)=edges[i],edges[j]
                edges[i],edges[j]=(a,d),(c,b)
                links=adjacency(edges)
                assert list(map(len,links))==deg and len(side(links,0))==174
                counts['prefixes']+=1
            assert direct(edges)==int(z)
            counts['witnesses']+=1
    return counts


def main():
    source=inputs(*verify('A3','eligibility.csv'),HERE/'revised.csv',HERE/'redesign.py',
                  HERE/'receipt.json')
    counts={}
    with np.load(BASE/'snapshots.npz',allow_pickle=False) as archive:
        for path,revision in ((HERE.parent/'eligibility.csv',False),(HERE/'revised.csv',True)):
            rows=list(csv.DictReader(path.read_text().splitlines()))
            summary=Counter()
            for row in rows:
                summary.update(check(archive,row,revision))
            counts[path.name]=dict(summary)
    dump(HERE/'checks.json',dict(counts=counts,input_hashes=source,
         command='python runs/NEXT-96/hour1/A/A3/revision/recheck.py',
         code_sha256=sha(Path(__file__).read_bytes())))
    print(counts)


if __name__=='__main__':
    main()
