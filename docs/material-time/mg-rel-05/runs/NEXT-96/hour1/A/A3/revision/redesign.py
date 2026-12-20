"""Exploratory redesign on archived untreated controls. No gap files or new histories."""
import random
from pathlib import Path
import sys
import numpy as np
from collections import Counter

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from search import Context, zvalue, matchings, overlap
from fixed import stringify
from evidence import BASE, LAB, dump, finish, inputs, sha, verify

BANDS=('short','middle','far')


def sorted_options(ctx):
    """Sort short exchanges by standalone Z. Gather possible middle cross-pairings."""
    priority=[]
    for i,j in zip(*np.where(np.triu(ctx.eligible['short'],1))):
        pair=int(i),int(j)
        graph=ctx.try_order([pair])
        if graph:
            priority.append((zvalue(graph),pair))
    short=[p for z,p in sorted(priority)]
    u,v=np.asarray(short).T
    mask=ctx.eligible['middle']
    blocks=[]
    for a,b in short:
        direct=mask[a,u]&mask[b,v]
        reverse=mask[b,u]&mask[a,v]
        opts=[]
        for k in np.flatnonzero(direct|reverse):
            c,d=short[k]
            if len({a,b,c,d})<4:
                continue
            if direct[k]:
                opts.append((a,b,c,d))
            if reverse[k]:
                opts.append((a,b,d,c))
        if opts:
            blocks.append(opts)
    return blocks


def propose(ctx,options,rng,exponent,initial):
    """Use five compatible 4-slot groups, with any global matching in the far arm."""
    groups=initial.copy()
    used={i for group in groups for i in group}
    for _ in range(60):
        if len(groups)==5:
            break
        opts=options[int(len(options)*rng.random()**exponent)]
        a,b,c,d=opts[int(len(opts)*rng.random()**exponent)]
        if used.intersection((a,b,c,d)):
            continue
        if not ctx.try_order([(a,c),(b,d)]):
            continue
        groups.append((a,b,c,d))
        used.update((a,b,c,d))
    if len(used)<20:
        return None,'incomplete_group'
    slots=sorted(used)
    if not ctx.eligible['far'][np.ix_(slots,slots)].any(axis=1).all():
        return None,'isolated_far'
    short=[]
    middle=[]
    for a,b,c,d in groups:
        short.extend([(a,b),(c,d)])
        middle.extend([(a,c),(b,d)])
    s=ctx.valid(short)
    if not s:
        return None,'short_disconnected'
    m=ctx.valid(middle)
    if not m:
        return None,'middle_disconnected'
    f,n,_=matchings(ctx,slots,'far',3)
    if not f:
        return None,'no_far_witness' if n else 'no_far_matching'
    z=min(f,key=lambda x:max(s[0],m[0],x)-min(s[0],m[0],x))
    span=max(s[0],m[0],z)-min(s[0],m[0],z)
    return (span,groups,[s,m,(z,f[z])]),'feasible'


def solve(ctx):
    options=sorted_options(ctx)
    rng=random.Random(5)
    counts=Counter()
    best=None
    for step in range(512):
        initial=[]
        if step>=96 and best and step%4:
            initial=rng.sample(best[1],rng.choice((2,3,4,4)))
        exponent=(1,3,4,6)[step%4]
        result,status=propose(ctx,options,rng,exponent,initial)
        counts[status]+=1
        if result and (not best or result[0]<best[0]):
            best=result
            if best[0]==0:
                break
    return best,counts


def assess(archive,h,r):
    key=f'h{h}_r{r}_g3_control_'
    original=archive[key+'edges']
    tags=archive[key+'tags']
    ctx=Context(original)
    best,counts=solve(ctx)
    row=dict(history=h,root=r,edges_sha256=sha(original.tobytes()),tags_sha256=sha(tags.tobytes()),
             Z0=ctx.initial,attempts=sum(counts.values()))
    for reason in ('incomplete_group','isolated_far','short_disconnected','middle_disconnected',
                   'no_far_matching','no_far_witness','feasible'):
        row[reason]=counts[reason]
    if not best:
        return row
    span,groups,witnesses=best
    slots=sorted(i for group in groups for i in group)
    chosen=[]
    for band,(z,pairs) in zip(BANDS,witnesses):
        found,n,_=matchings(ctx,slots,band,cap=32)
        found[z]=pairs
        chosen.append(found)
    triple=overlap(chosen)
    row.update(slots=' '.join(map(str,slots)),initial_span=span,span=max(triple)-min(triple),
               span_Z0=(max(triple)-min(triple))/ctx.initial)
    for name,z,found in zip(BANDS,triple,chosen):
        row[name+'_Z']=z
        row[name+'_switches']=stringify(found[z])
        row[name+'_min_Z']=min(found)
        row[name+'_max_Z']=max(found)
        row[name+'_distinct_Z']=len(found)
        row[name+'_range_Z0']=(max(found)-min(found))/ctx.initial
        alt=max(found,key=lambda v:abs(v-z))
        row[name+'_alt_Z']=alt
        row[name+'_alt_switches']=stringify(found[alt])
    return row


def main():
    source=inputs(*verify('A3','eligibility.csv'),HERE.parent/'search.py',HERE.parent/'fixed.py',
                  LAB/'review05/selection.py')
    rows=[]
    with np.load(BASE/'snapshots.npz',allow_pickle=False) as archive:
        for h in range(1,33):
            for r in range(2):
                row=assess(archive,h,r)
                rows.append(row)
                print(h,r,row.get('span_Z0'),row['attempts'],flush=True)
    stats=dict(controls=len(rows),triples=sum(bool(x['feasible']) for x in rows))
    for epsilon in (0,.01,.05,.1):
        ids=[x['history'] for x in rows if x.get('span_Z0',2)<=epsilon]
        stats[str(epsilon)]=dict(roots=len(ids),histories=sum(n==2 for n in Counter(ids).values()))
    dump(HERE/'revised.csv',rows)
    finish(__file__,source,['revised.csv'],stats,
           'Every accepted prefix connected and simple, both endpoint roles, tags fixed by untouched slots. Alternate Z witnesses recorded.',
           'Archival redesign only. Different 20 slots from REC05. Bounded geometry-only search does not certify optimum or prospective yield.',
           'Review before a prospective release. Hold Q1 if joint support or within-band variation is inadequate.',
           'Deterministic Python random.Random(5) reset per control, optimization only.')


if __name__=='__main__':
    main()
