"""Symmetric constrained swap sampler on a fixed event tree."""
from pathlib import Path
import math
import numpy as np
HERE=Path(__file__).resolve().parent

def design(ages,targets):
    n=len(ages)
    parent=np.r_[0,np.arange(1,n+1)-np.asarray(ages,dtype=int)]
    block=np.full(n+1,-1,dtype=int)
    group=np.full(n+1,-1,dtype=int)
    members=[]
    left=1
    for b,end in enumerate(targets):
        assert left<=end
        block[left:end+1]=b
        by={}
        for i in range(left,end+1):
            by.setdefault(int(ages[i-1]).bit_length()-1,[]).append(i)
        for k,indices in sorted(by.items()):
            group[indices]=len(members)
            members.append(np.array(indices,dtype=np.int64))
        left=end+1
    assert left==n+1 and np.all(parent[1:]>=0) and np.all(parent[1:]<np.arange(1,n+1))
    children=[[] for _ in range(n+1)]
    for i in range(1,n+1):
        children[parent[i]].append(i)
    assert max(map(len,children))<=6
    return parent,block,group,members,children

def constraint(labels,design):
    parent,block,group,members,children=design
    labels=np.asarray(labels,dtype=np.int64)
    group_count=tuple(int(labels[x].sum()) for x in members)
    codes=4*block[1:]+2*labels[parent[1:]]+labels[1:]
    transitions=tuple(np.bincount(codes,minlength=4*(int(block[-1])+1)).tolist())
    return group_count,transitions

def try_swap(labels,design,i,j):
    parent,block,group,members,children=design
    assert i>0 and j>0 and group[i]==group[j]
    if labels[i]==labels[j]:
        return False
    affected={i,j,*children[i],*children[j]}
    old=sorted(4*block[k]+2*labels[parent[k]]+labels[k] for k in affected)
    labels[i],labels[j]=labels[j],labels[i]
    new=sorted(4*block[k]+2*labels[parent[k]]+labels[k] for k in affected)
    if old!=new:
        labels[i],labels[j]=labels[j],labels[i]
        return False
    return True

def chain(labels,design,seed,checkpoints):
    state=list(map(int,labels))
    target=constraint(state,design)
    rng=np.random.default_rng(seed)
    n=len(state)-1
    group=design[2]
    members=design[3]
    accepted=0
    records=[]
    step=0
    for limit in checkpoints:
        while step<limit:
            i=int(rng.integers(1,n+1))
            candidates=members[group[i]]
            j=int(candidates[rng.integers(len(candidates))])
            accepted+=try_swap(state,design,i,j)
            step+=1
        assert constraint(state,design)==target
        records.append(dict(proposals=step,accepted=accepted,labels=np.asarray(state,dtype=np.uint8)))
    return records

def expected_hamming(labels,design):
    values=np.asarray(labels)
    n=len(values)-1
    total=0.
    for indices in design[3]:
        p=values[indices].mean()
        total+=2*len(indices)*p*(1-p)
    return total/n
