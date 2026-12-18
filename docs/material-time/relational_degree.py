"""Path-local edge relocation with MH correction; no global veto."""
import json, math, concurrent.futures
import numpy as np
from relational_organization import Graph, random_edges
from relational_local_rewrite import gates

class SlideGraph(Graph):
    def __init__(self,n,edges,k):
        super().__init__(n,edges);self.index={e:i for i,e in enumerate(self.edges)};self.norm=math.comb(k,2)
    def slide(self,rng,beta):
        b,c=self.edges[int(rng.integers(len(self.edges)))]
        if rng.integers(2):b,c=c,b
        A=sorted(self.adj[b]-{c})
        if not A:return False
        a=A[int(rng.integers(len(A)))]
        if a in self.adj[c]:return False
        ratio=len(A)/len(self.adj[c])
        rem=tuple(sorted((a,b)));add=tuple(sorted((a,c)))
        old=(self.S-6*self.T)/self.norm
        self.remove(*rem);self.add(*add)
        logaccept=beta*((self.S-6*self.T)/self.norm-old)+math.log(ratio)
        accept=(logaccept>=0 or rng.random()<math.exp(logaccept))
        if accept:
            i=self.index.pop(rem);self.edges[i]=add;self.index[add]=i
        else:self.remove(*add);self.add(*rem)
        return accept

def cell(args):
    n,k,rep=args
    init=random_edges(n,k,np.random.default_rng(np.random.SeedSequence([20261218,n,k,rep])))
    before=Graph(n,init).metrics();models=[]
    for i,name in enumerate(['local_Q','local_null']):
        g=SlideGraph(n,init,k);rng=np.random.default_rng(np.random.SeedSequence([20261222,n,k,rep,i]))
        stages=[]
        for beta in [0,.25,1,4,12]:
            tries=12*len(g.edges);acc=sum(g.slide(rng,beta if i==0 else 0) for _ in range(tries))
            g.verify();assert len(g.edges)==n*k//2
            assert all(g.edges[j]==e for e,j in g.index.items())
            stages.append(dict(beta=beta,accept=acc/tries,q=g.score('Q')/n,p=g.score('P')/n,score=(g.S-6*g.T)/(g.norm*n)))
        models.append(dict(model=name,stages=stages,final={**g.metrics(),"max_degree":max(map(len,g.adj))}))
    return dict(n=n,k=k,rep=rep,initial=before,models=models)

if __name__=="__main__":
    grid=[(n,k,r) for n in [64,128,256] for k in [4,6,8] for r in range(2)]
    with concurrent.futures.ProcessPoolExecutor(max_workers=4) as pool:cells=list(pool.map(cell,grid))
    print(json.dumps(dict(schema=1,cells=cells,gates=gates(cells)),sort_keys=True,separators=(',',':'),allow_nan=False))
