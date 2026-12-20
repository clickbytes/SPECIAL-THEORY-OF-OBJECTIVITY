"""Cross-check A4 archived snapshots by native REC growth and independent spectral and bridge algorithms."""
from pathlib import Path
import json
import sys
import hashlib
import numpy as np

HERE=Path(__file__).resolve().parent
LAB=HERE.parents[4]
sys.path.insert(0,str(LAB))
from recovery01.experiment import Draws, Growth
from deduction.transport.bridges import cut_volumes
sys.path.insert(0,str(LAB/'review04'))
from check04 import adj, gap

NS=1312375092


def probability(net,i):
    x,y=net.edges[i]
    near=(net.incident[x] | net.incident[y])-{i}
    tag=net.tags[i]
    mean=sum(net.tags[j] for j in near)/len(near) if near else tag
    return .5*tag+.125*(1-tag)+.375*mean


def replay(snap,h,r,entry):
    rng=[np.random.Generator(np.random.PCG64([NS,h,s])) for s in (0,1,2,3,7)]
    slots=np.array([rng[0].integers(1+5*t) for t in range(1555)])
    draws=Draws(slots,*(s.random(1555) for s in rng[1:4]))
    control=Growth(r)
    control.grow(draws,3)
    networks={'control':control}
    for band in ('short','middle','far'):
        for mode in ('active','passive','quantile'):
            net=Growth(r)
            net.grow(draws,3)
            for pair in entry[band+'_switches'].split():
                i,j=map(int,pair.split('-'))
                (a,b),(c,d)=net.edges[i],net.edges[j]
                net.edges[i],net.edges[j]=(a,d),(c,b)
            net.reindex(174)
            networks[band+'_'+mode]=net
    for g in (3,4,5):
        prefix=f'h{h}_r{r}_g{g}_'
        log=snap[prefix+'draws']
        target=(6**g-1)//5
        assert np.array_equal(slots[:target],snap[prefix+'slots'])
        assert np.array_equal(log[:,:3],np.column_stack((draws.inherit,draws.innovate,draws.neighbor))[:target])
        for t in range(len(control.births),target):
            assert abs(probability(control,slots[t])-log[t,5])<1e-14
            control.step(draws)
            rank=rng[4].random()
            assert log[t,3]==rank
            p=log[t,5]
            u=rank*p if control.births[-1] else p+rank*(1-p)
            assert u==log[t,4]
            for arm,net in networks.items():
                if arm=='control':
                    continue
                if arm.endswith('active'):
                    net.step(draws)
                elif arm.endswith('passive'):
                    net.step(draws,control.births)
                else:
                    net.step(draws,{t:int(u<probability(net,slots[t]))})
        for arm,net in networks.items():
            key=prefix+arm
            for field in ('edges','tags','births'):
                assert np.array_equal(getattr(net,field),snap[key+'_'+field]),(key,field)


def main():
    rows=list(map(json.loads,(HERE/'training.jsonl').read_text().splitlines()))
    assert len(rows)==len({r['key'] for r in rows})==480
    entries=json.loads((HERE/'eligibility.json').read_text())
    assert len(entries)==16
    errors=[]
    with np.load(HERE/'snapshots.npz',allow_pickle=False) as snap:
        for entry in entries:
            replay(snap,entry['history'],entry['root'],entry)
        for row in rows:
            e=snap[row['key']+'_edges']
            assert hashlib.sha256(e.tobytes()).hexdigest()==row['edges_sha256']
            volumes=cut_volumes(e)
            m=len(e)
            assert len(volumes)==row['B']
            assert sum(x*(2*m-x) for x in volumes)/(2*m**2)==row['U']
            assert sum((x+1)*(2*m+1-x) for x in volumes)==row['Z']
            value,res,_=gap(adj(e,int(e.max())+1))
            errors.append((abs(value/row['gap']-1),res))
    assert max(x for x,y in errors)<1e-7
    print(len(errors),'independent gaps and bridge sums, max relative gap error and max residual',np.max(errors,axis=0))


if __name__=='__main__':
    main()
