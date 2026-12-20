"""Exact identity tree labels and conditional shuffled tiny-graph observables."""
from collections import defaultdict,deque
from fractions import Fraction as F
import itertools
import json
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'next-decision-M-active'))
import active
PATHS=([0,5,10,15,20,25,30,35],[0,0,1,2,5,6,9,10])

def genealogy(slots):
    births=[0]
    parent=[]
    ages=[]
    depth=[0]
    for t,i in enumerate(slots,1):
        p=births[i]
        parent.append(p)
        ages.append(t-p)
        depth.append(depth[p]+1)
        births[i]=births[-1]
        births.pop()
        births.extend([t]*6)
    return parent,ages,depth[1:]

def event_labels(flips,parent,root):
    y=[root]
    for p,f in zip(parent,flips):
        y.append(y[p]^f)
    return tuple(y[1:])

def tiny_f64(slots,labels):
    # active fixture uses 1=T, native event bit 1=D, so invert.
    graph=((0,1),)
    tags=(0,)
    for slot,label in zip(slots,labels):
        graph,tags=active.sub(graph,tags,slot,1-label)
    n=1+max(max(e) for e in graph)
    adj=[[] for _ in range(n)]
    for i,(u,v) in enumerate(graph):
        adj[u].append((i,v));adj[v].append((i,u))
    union=set()
    for cut,(u,v) in enumerate(graph):
        reached={u}
        todo=[u]
        for x in todo:
            for i,z in adj[x]:
                if i!=cut and z not in reached:
                    reached.add(z);todo.append(z)
        if v not in reached:
            if len(reached)>n-len(reached):
                reached=set(range(n))-reached
            assert len(reached)!=n-len(reached) or n%2==0
            # Tiny even n can have equal sides. Native tie uses DFS subtree orientation,
            # so use a fixed canonical side containing neither vertex zero when tied.
            if len(reached)==n-len(reached) and 0 in reached:
                reached=set(range(n))-reached
            if len(reached)<=64:
                union.update(reached)
    return F(len(union),n)

def summarize(slots,root):
    parent,ages,depth=genealogy(slots)
    allbits=list(itertools.product((0,1),repeat=len(slots)))
    obs={bits:tiny_f64(slots,bits) for bits in allbits}
    groups={}
    for mode in ('exact','age'):
        def key(bits):
            buckets=defaultdict(int)
            for i,b in enumerate(bits):
                k=(i//4,ages[i].bit_length()-1 if mode=='age' else 0)
                buckets[k]+=b
            return tuple(sorted(buckets.items()))
        partition=defaultdict(list)
        for bits in allbits:
            partition[key(bits)].append(bits)
        groups[mode]={bits:sum((obs[x] for x in partition[key(bits)]),F(0))/len(partition[key(bits)]) for bits in allbits}
    rows=[]
    for f in (F(0),F(1,8),F(1,2),F(1)):
        law=defaultdict(F)
        for flips in allbits:
            prob=f**sum(flips)*(1-f)**(len(flips)-sum(flips))
            labels=event_labels(flips,parent,root)
            law[labels]+=prob
        assert sum(law.values())==1
        if f==F(1,2):
            assert all(p==F(1,2**len(slots)) for p in law.values())
        if f==1:
            assert law[tuple(root^(d%2) for d in depth)]==1
        if f==0:
            assert law[(root,)*len(slots)]==1
        source=sum((p*obs[bits] for bits,p in law.items()),F(0))
        sh={mode:sum((p*table[bits] for bits,p in law.items()),F(0)) for mode,table in groups.items()}
        if f in (F(0),F(1,2)):
            assert all(x==source for x in sh.values())
        rows.append(dict(f=str(f),parent_agreement=str(1-f),source=str(source),
                         exact_benefit=str(sh['exact']-source),age_benefit=str(sh['age']-source)))
    return dict(slots=slots,root=root,parent=parent,ages=ages,depth=depth,rows=rows)
if __name__=='__main__':
    print(json.dumps([summarize(path,r) for path in PATHS for r in (0,1)],indent=2))
