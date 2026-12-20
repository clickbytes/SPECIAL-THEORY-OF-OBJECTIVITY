"""Exhaustive constraint-class swap graph and detailed balance."""
from collections import defaultdict,deque
from fractions import Fraction as F
import itertools
import json
import numpy as np
from sampler import design,constraint,try_swap
PATHS=([0,5,10,15,20,25,30,35],[0,0,1,2,5,6,9,10])

def ages(slots):
    birth=[0]
    out=[]
    for t,i in enumerate(slots,1):
        out.append(t-birth[i])
        birth[i]=birth[-1]
        birth.pop()
        birth.extend([t]*6)
    return out

def assess(path,root):
    d=design(ages(path),(4,8))
    groups=defaultdict(list)
    for bits in itertools.product((0,1),repeat=len(path)):
        label=(root,*bits)
        groups[constraint(label,d)].append(label)
    disconnected=0
    largest=0
    min_fraction=F(1)
    edges_seen=0
    examples=[]
    for key,states in groups.items():
        state_set=set(states)
        adjacency={}
        for state in states:
            links=defaultdict(F)
            for i in range(1,len(path)+1):
                group=d[3][d[2][i]]
                for j0 in group:
                    j=int(j0)
                    x=list(state)
                    accepted=try_swap(x,d,i,j)
                    trial=list(state)
                    trial[i],trial[j]=trial[j],trial[i]
                    exact=trial!=list(state) and constraint(trial,d)==key
                    assert accepted==exact
                    nxt=tuple(x)
                    assert nxt in state_set
                    links[nxt]+=F(1,len(path)*len(group))
            assert sum(links.values())==1
            adjacency[state]=links
            edges_seen+=len(links)
        for a,links in adjacency.items():
            for b,p in links.items():
                assert adjacency[b][a]==p
        unseen=set(states)
        sizes=[]
        while unseen:
            first=min(unseen)
            queue=[first]
            unseen.remove(first)
            for x in queue:
                for nxt in adjacency[x]:
                    if nxt in unseen:
                        unseen.remove(nxt)
                        queue.append(nxt)
            sizes.append(len(queue))
        largest=max(largest,len(states))
        if len(sizes)>1:
            disconnected+=1
            min_fraction=min(min_fraction,F(min(sizes),len(states)))
            if len(examples)<3:examples.append(dict(class_size=len(states),components=sizes,key=key))
    return dict(root=root,path=path,ages=ages(path),classes=len(groups),disconnected_classes=disconnected,
                largest_class=largest,min_component_fraction=str(min_fraction),transition_edges=edges_seen,examples=examples)

if __name__=='__main__':
    print(json.dumps([assess(path,root) for path in PATHS for root in (0,1)],indent=2))
