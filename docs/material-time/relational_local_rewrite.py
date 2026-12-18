"""Path-local connected graph switches and connectivity veto counterexample."""
import json, math, concurrent.futures
import numpy as np
from relational_organization import Graph, random_edges, gate

def counterexample():
    edges=[(0,2),(2,1),(1,3),(3,0),(4,6),(6,5),(5,7),(7,4)]+[(i,i+4) for i in range(4)]
    moves=[([(0,4),(1,5)],[(0,1),(4,5)]), ([(2,6),(3,7)],[(2,3),(6,7)])]
    base={tuple(sorted(e)) for e in edges}
    def rewrite(E,i):
        rem,add=moves[i];return (E-set(rem))|set(add)
    a=rewrite(base,0);b=rewrite(base,1);both=rewrite(a,1)
    return dict(base_connected=Graph(8,sorted(base)).connected(),individual=[Graph(8,sorted(a)).connected(),Graph(8,sorted(b)).connected()],
                combined_connected=Graph(8,sorted(both)).connected(),different_veto_outcome=a!=b,
                degree_lists=[list(map(len,Graph(8,sorted(e)).adj)) for e in [base,a,b,both]])

class LocalGraph(Graph):
    def __init__(self,n,edges):
        super().__init__(n,edges)
        self.index={e:i for i,e in enumerate(self.edges)}
    def local(self,rng,beta):
        b,c=self.edges[int(rng.integers(len(self.edges)))]
        if rng.integers(2):b,c=c,b
        A=sorted(self.adj[b]-{c}); D=sorted(self.adj[c]-{b})
        if not A or not D:return False
        a=A[int(rng.integers(len(A)))];d=D[int(rng.integers(len(D)))]
        if a==d or a in self.adj[c] or d in self.adj[b]:return False
        rem=[tuple(sorted(e)) for e in [(a,b),(c,d)]]
        add=[tuple(sorted(e)) for e in [(a,c),(b,d)]]
        old=self.score('Q')
        for u,v in rem:self.remove(u,v)
        for u,v in add:self.add(u,v)
        delta=self.score('Q')-old
        accepted=(delta>=0 or rng.random()<math.exp(beta*delta))
        if accepted:
            for e,h in zip(rem,add):
                i=self.index.pop(e);self.edges[i]=h;self.index[h]=i
        else:
            for u,v in add:self.remove(u,v)
            for u,v in rem:self.add(u,v)
        return accepted

def cell(args):
    n,k,rep=args
    init=random_edges(n,k,np.random.default_rng(np.random.SeedSequence([20261218,n,k,rep])))
    before=Graph(n,init).metrics();models=[]
    for i,name in enumerate(['local_Q','local_null']):
        g=LocalGraph(n,init);rng=np.random.default_rng(np.random.SeedSequence([20261221,n,k,rep,i]))
        stages=[]
        for beta in [0,.25,1,4,12]:
            tries=12*len(g.edges);acc=sum(g.local(rng,beta if i==0 else 0) for _ in range(tries))
            g.verify();assert all(len(a)==k for a in g.adj)
            assert all(g.edges[j]==e for e,j in g.index.items())
            stages.append(dict(beta=beta,accept=acc/tries,q=g.score('Q')/n,p=g.score('P')/n))
        models.append(dict(model=name,stages=stages,final=g.metrics()))
    return dict(n=n,k=k,rep=rep,initial=before,models=models)

def gates(cells):
    out=[]
    for name in ['local_Q','local_null']:
      for k in [4,6,8]:
        rs={n:[next(m['final'] for m in r['models'] if m['model']==name) for r in cells if r['n']==n and r['k']==k] for n in [128,256]}
        ratio=float(np.median([r['mean_distance'] for r in rs[256]])/np.median([r['mean_distance'] for r in rs[128]]))
        passes=[bool(r['q']>=.65 and 1.5<=r['spectral_dimension'][2]<=4.5 and 1.5<=r['spectral_dimension'][3]<=4.5 and abs(r['spectral_dimension'][2]-r['spectral_dimension'][3])<=1) for n in [128,256] for r in rs[n]]
        out.append(dict(model=name,k=k,distance_ratio=ratio,passes=passes,overall=all(passes) and ratio>=1.10))
    return out

if __name__=="__main__":
    grid=[(n,k,r) for n in [64,128,256] for k in [4,6,8] for r in range(2)]
    with concurrent.futures.ProcessPoolExecutor(max_workers=4) as pool:cells=list(pool.map(cell,grid))
    print(json.dumps(dict(schema=1,counterexample=counterexample(),cells=cells,gates=gates(cells)),sort_keys=True,separators=(',',':'),allow_nan=False))
