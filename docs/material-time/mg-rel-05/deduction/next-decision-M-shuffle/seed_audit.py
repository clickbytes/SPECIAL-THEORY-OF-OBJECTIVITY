"""Independently regenerate every stochastic source and matched sequence from frozen seeds."""
import argparse
import json
from pathlib import Path
import numpy as np
from experiment import FreshTask,m,KERNELS,SHUFFLES,arrayhash,HERE
from analysis import records

def source(task,slots,branch,proposal,accept):
    edges=[(0,1)]
    tags={(0,1):task.root}
    stars=[{(0,1)},{(0,1)}]
    labels=np.empty(len(slots),dtype=np.uint8)
    for i,slot in enumerate(slots):
        e=edges[slot]
        u,v=e
        birth=tags[e]
        inherit,innovate=branch[i]
        if inherit>=.5:
            if innovate<.25:
                birth=1-birth
            elif task.kernel!='identity':
                near=sorted((stars[u]|stars[v])-{e})
                if near:
                    other=near[int(proposal[i]*len(near))]
                    k=len(stars[other[0]])+len(stars[other[1]])-2
                    bound=1 if task.kernel=='candidate' else min(1,len(near)/k)
                    if accept[i]<bound:
                        birth=tags[other]
        labels[i]=birth
        for w in e:stars[w].remove(e)
        del tags[e]
        edges[slot]=edges[-1]
        edges.pop()
        patch,n=m.mg4.run.insert(e,m.TD.patch(birth),len(stars))
        stars.extend(set() for _ in range(n-len(stars)))
        edges.extend(patch)
        for child in patch:
            tags[child]=birth
            for w in child:stars[w].add(child)
    return labels

def shuffle(task,events,ages,gmax):
    rng=m.rng(task,4 if task.kernel=='shuffle' else 5)
    y=events.copy()
    start=0
    for g in range(3,gmax+1):
        stop=(6**g-1)//5
        group=np.zeros(stop-start,dtype=int) if task.kernel=='shuffle' else np.array([int(a).bit_length()-1 for a in ages[start:stop]])
        for label in sorted(set(group)):
            idx=start+np.flatnonzero(group==label)
            y[idx]=rng.permutation(events[idx])
        start=stop
    return y

def hashes(task,slots,events):
    edges=[(0,1)]
    tags=[task.root]
    n=2
    out={}
    for i,(slot,birth) in enumerate(zip(slots,events),1):
        e=edges[slot]
        edges[slot]=edges[-1]
        tags[slot]=tags[-1]
        edges.pop();tags.pop()
        patch,n=m.mg4.run.insert(e,m.TD.patch(int(birth)),n)
        edges.extend(patch)
        tags.extend([int(birth)]*6)
        M=len(edges)
        if M in (216,1296,7776,46656,279936):
            out[M]=dict(ordered_edges_sha256=arrayhash(np.asarray(edges,dtype='<i4')),
                        tags_sha256=arrayhash(np.asarray(tags,dtype=np.uint8)),
                        active_D=sum(tags),birth_D=int(events[:i].sum()))
    return out

def audit(folder,family):
    histories=records(folder,family)
    ns=nh=0
    for record in histories:
        h=record['history']
        gmax=record['gmax']
        count=(6**gmax-1)//5
        idx={(r['root'],r['rule'],r['arm']):r for r in record['rows']}
        with np.load(folder/f'h{h:03d}.npz',allow_pickle=False) as data:
            for r in (0,1):
                task=FreshTask(family,h,r,'candidate')
                rng=m.rng(task,0)
                slots=np.array([rng.integers(1+5*i) for i in range(count)],dtype=np.int32)
                assert np.array_equal(slots,data[f'r{r}_slots'])
                branch=m.rng(task,1).random((count,2))
                prop=m.rng(task,2).random(count)
                accept=m.rng(task,3).random(count)
                births=[0]
                ages=[]
                for t,i in enumerate(slots,1):
                    ages.append(t-births[i])
                    births[i]=births[-1]
                    births.pop()
                    births.extend([t]*6)
                assert np.array_equal(ages,data[f'r{r}_ages'])
                for rule in KERNELS:
                    task=FreshTask(family,h,r,rule)
                    events=source(task,slots,branch,prop,accept)
                    for arm in (rule,*SHUFFLES):
                        row=idx[r,rule,arm]
                        if 'error' in row:
                            continue
                        task=FreshTask(family,h,r,rule if arm==rule else arm,None if arm==rule else rule)
                        y=events if arm==rule else shuffle(task,events,ages,gmax)
                        assert np.array_equal(y,data[f'r{r}_{rule}_{arm}_events'])
                        ns+=1
                        check=hashes(task,slots,y)
                        for g,level in row['levels'].items():
                            for k,v in check[6**int(g)].items():
                                assert level[k]==v
                                nh+=1
    print(json.dumps(dict(histories=len(histories),independent_seed_sequences=ns,exact_checkpoint_fields=nh),indent=2))
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--folder',type=Path,required=True)
    parser.add_argument('--family',type=lambda x:int(x,0),required=True)
    args=parser.parse_args()
    audit(args.folder,args.family)
