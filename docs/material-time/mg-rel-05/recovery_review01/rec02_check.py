"""Reconstruct REC02 from its published seed schedule and the two literal motifs."""
from audit import balls, adj
import numpy as np
from pathlib import Path
import json
import hashlib
import itertools
from fractions import Fraction
from copy import deepcopy

BASE=Path(__file__).resolve().parents[1]/'recovery02'


class Network:
    def __init__(self,x):
        self.edges=[(0,1)]
        self.value={(0,1):x}
        self.links=[{(0,1)},{(0,1)}]
        self.bits=bytearray()

    def branch(self,i,a,b,z):
        e=self.edges[i]
        u,v=e
        x=self.value[e]
        near=sorted((self.links[u]|self.links[v])-{e}) or [e]
        # Integer representation for the D probability.
        p=((1+3*x)*len(near)+3*sum(self.value[f] for f in near))/(8*len(near))
        birth=x if a<.5 else (1-x if b<.25 else self.value[near[int(z*len(near))]])
        return p,birth

    def change(self,i,bit):
        self.bits.append(bit)
        e=self.edges[i]
        self.edges[i]=self.edges[-1]
        self.edges.pop()
        self.value.pop(e)
        u,v=e
        self.links[u].remove(e)
        self.links[v].remove(e)
        a,b,c,d=range(len(self.links),len(self.links)+4)
        self.links.extend(set() for _ in range(4))
        for edge in ([(u,a),(a,b),(b,d),(a,c),(c,d),(d,v)] if bit else
                     [(u,a),(a,v),(a,b),(b,c),(c,d),(d,b)]):
            self.edges.append(edge)
            self.value[edge]=bit
            for vertex in edge:
                self.links[vertex].add(edge)

    def tags(self):
        return [self.value[e] for e in self.edges]

    def volumes(self):
        return balls(adj(np.array(self.edges),len(self.links)),np.arange(174))


def check(h,r,rows):
    streams=[np.random.Generator(np.random.PCG64([0x52564332,h,s])) for s in range(8)]
    base=Network(r)
    for t in range(1555):
        i=streams[0].integers(5*t+1)
        draws=[stream.random() for stream in streams[1:4]]
        rank=streams[7].random()
        p,bit=base.branch(i,*draws)
        base.change(i,bit)
        if t==42:
            modified=deepcopy(base)
            modified.value.update(zip(base.edges,streams[4].permutation(base.tags()).tolist()))
            arms={k:deepcopy(modified) for k in ('passive','shared','quantile')}
        elif t>42:
            q=arms['quantile'].branch(i,*draws)[0]
            # Test rank directly against a conditional overlap fraction.
            alt=(rank < q/p) if bit else (rank < (q-p)/(1-p))
            arms['quantile'].change(i,int(alt))
            arms['shared'].change(i,arms['shared'].branch(i,*draws)[1])
            arms['passive'].change(i,bit)
        if t in (42,258,1554):
            g={42:3,258:4,1554:5}[t]
            v=base.volumes()
            for k,network in arms.items():
                target=rows[h,r,g,k]
                assert hashlib.sha256(base.bits).hexdigest()==target['control_sha256']
                assert hashlib.sha256(network.bits).hexdigest()==target['births_sha256']
                assert np.mean(np.not_equal(base.tags(),network.tags()))==target['T']
                d=np.sqrt(np.sum((v-network.volumes())**2)/np.sum(v*v))
                assert abs(d-target['D'])<1e-13


def verify():
    data=json.loads((BASE/'observations.json').read_text())
    rows={(x['h'],x['root'],x['g'],x['arm']):x for x in data}
    assert len(rows)==len(data)==576
    for h,r in itertools.product(range(1,33),(0,1)):
        check(h,r,rows)
    delta=np.array([[[rows[h,r,5,'quantile'][m]-rows[h,r,5,'shared'][m] for m in ['T','D']]
                     for r in range(2)] for h in range(1,33)])
    x=delta.mean(axis=1)
    samples=np.random.default_rng(202612202).choice(32,(20000,32))
    weights=np.stack([(samples==k).sum(1) for k in range(32)],axis=1)
    ci=np.percentile(weights@x/32,[1.25,98.75],axis=0).T
    signs=np.random.default_rng(202612203).choice([-1,1],(100000,32))
    p=(1+np.sum(abs(signs@x)>=abs(x.sum(0)),axis=0))/100001
    holm=np.minimum(1,np.maximum(p,2*min(p)))
    ref=json.loads((BASE/'analysis.json').read_text())
    out=dict(mean=x.mean(0),by_root=delta.mean(0),intervals=ci,p=p,holm=holm)
    for k,v in out.items():
        np.testing.assert_allclose(v,ref[k],atol=1e-13,rtol=0)
    return dict(rows=len(rows),**{k:v.tolist() for k,v in out.items()})


if __name__=='__main__':
    print(json.dumps(verify(),indent=2))
