"""Exploratory reversible graph scores; rewrite index is NOT physical time."""
from collections import Counter
import itertools, json, math
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import shortest_path

def f(c):
    return 2 if c==2 else (-c if c>=3 else 0)

def pc(c):
    return c*(c-1)//2

class Graph:
    def __init__(self,n,edges):
        self.n=n; self.edges=[tuple(sorted(e)) for e in edges]
        self.adj=[set() for _ in range(n)]
        self.count={}; self.W=self.S=self.P=self.T=0
        for u,v in self.edges: self.add(u,v)
    def adjust(self,u,v,d):
        key=min(u,v)*self.n+max(u,v); c=self.count.get(key,0); z=c+d
        assert z>=0
        self.W+=d; self.S+=f(z)-f(c); self.P+=pc(z)-pc(c)
        if z:self.count[key]=z
        else:self.count.pop(key,None)
    def add(self,u,v):
        assert u!=v and v not in self.adj[u]
        self.T+=len(self.adj[u]&self.adj[v])
        for z in self.adj[u]:self.adjust(v,z,1)
        for z in self.adj[v]:self.adjust(u,z,1)
        self.adj[u].add(v);self.adj[v].add(u)
    def remove(self,u,v):
        assert v in self.adj[u]
        self.T-=len(self.adj[u]&self.adj[v])
        self.adj[u].remove(v);self.adj[v].remove(u)
        for z in self.adj[u]:self.adjust(v,z,-1)
        for z in self.adj[v]:self.adjust(u,z,-1)
    def score(self,mode):
        return self.n*((self.S-6*self.T) if mode=='Q' else self.P)/self.W
    def connected(self):
        seen={0}; stack=[0]
        while stack:
            for v in self.adj[stack.pop()]:
                if v not in seen:seen.add(v);stack.append(v)
        return len(seen)==self.n
    def verify(self):
        c=Counter(min(u,v)*self.n+max(u,v) for a in self.adj for u,v in itertools.combinations(a,2))
        t=sum(len(self.adj[u]&self.adj[v]) for u,v in self.edges)//3
        assert len(set(self.edges))==len(self.edges)
        assert all(v in self.adj[u] and u in self.adj[v] for u,v in self.edges)
        assert sum(map(len,self.adj))==2*len(self.edges)
        assert c==self.count and sum(c.values())==self.W and sum(f(i) for i in c.values())==self.S and sum(pc(i) for i in c.values())==self.P and t==self.T and self.connected()
    def metrics(self,spectrum=None):
        self.verify()
        n=self.n; deg=np.array(list(map(len,self.adj)))
        A=csr_matrix((np.ones(2*len(self.edges)),([u for u,v in self.edges]+[v for u,v in self.edges],[v for u,v in self.edges]+[u for u,v in self.edges])),shape=(n,n))
        dist=shortest_path(A,directed=False,unweighted=True)
        if spectrum is None:spectrum=np.linalg.eigvalsh(np.diag(deg)-A.toarray())
        spectrum=np.maximum(spectrum,0.)
        ds=[]
        for t in [.1,.3,1,3,10,30]:
            w=np.exp(-t*spectrum);ds.append(float(2*t*(spectrum@w)/w.sum()))
        return dict(n=n,k=float(deg.mean()),degree_cv=float(deg.std()/deg.mean()),q=self.score('Q')/n,p=self.score('P')/n,triangles=self.T,
            f_unique=sum(z for z in self.count.values() if z==2)/self.W,
            f_ambiguous=sum(z for z in self.count.values() if z>=3)/self.W,
            mean_distance=float(dist.sum()/(n*(n-1))),diameter=int(dist.max()),
            mean_ball=[float((dist<=i).sum()/n) for i in [1,2,3,4,5]],
            spectral_dimension=ds,lambda2=float(spectrum[1]))
    def propose(self,rng,relaxed,mode,beta):
        M=len(self.edges); i=int(rng.integers(M)); u,v=self.edges[i]
        if rng.integers(2):u,v=v,u
        if relaxed:
            w=int(rng.integers(self.n))
            if w==u or w==v or w in self.adj[u]:return False
            remove=[(u,v)]; add=[(u,w)]; inds=[i]
        else:
            j=int(rng.integers(M))
            if j==i:return False
            w,z=self.edges[j]
            if rng.integers(2):w,z=z,w
            if len({u,v,w,z})<4 or z in self.adj[u] or v in self.adj[w]:return False
            remove=[(u,v),(w,z)];add=[(u,z),(w,v)];inds=[i,j]
        old=self.score(mode)
        for a,b in remove:self.remove(a,b)
        for a,b in add:self.add(a,b)
        delta=self.score(mode)-old
        accepted=(delta>=0 or rng.random()<math.exp(beta*delta)) and self.connected()
        if accepted:
            for q,e in zip(inds,add):self.edges[q]=tuple(sorted(e))
        else:
            for a,b in add:self.remove(a,b)
            for a,b in remove:self.add(a,b)
        return accepted

def random_edges(n,k,rng):
    for outer in range(100):
        edges=set()
        for d in range(k):
            for attempt in range(10000):
                x=rng.permutation(n)
                candidate={tuple(sorted((int(u),int(v)))) for u,v in zip(x[::2],x[1::2])}
                if not edges&candidate:edges|=candidate;break
            else:break
        if len(edges)==n*k//2 and Graph(n,sorted(edges)).connected():return sorted(edges)
    raise RuntimeError("initial matchings failed")

def torus(lens):
    n=math.prod(lens); verts=np.arange(n).reshape(lens);edges=set()
    for i in range(len(lens)):
        for u,v in zip(verts.ravel(),np.roll(verts,1,axis=i).ravel()):
            edges.add(tuple(sorted((int(u),int(v)))))
    spec=np.array([0.])
    for L in lens:spec=(spec[:,None]+4*np.sin(np.pi*np.arange(L)/L)**2).ravel()
    return Graph(n,sorted(edges)),np.sort(spec)

def controls():
    out=[]
    for d in [4,6,8]:
        n=1<<d;edges=[(x,x^(1<<i)) for x in range(n) for i in range(d) if x<(x^(1<<i))]
        out.append(dict(model="hypercube",d=d,**Graph(n,edges).metrics()))
    for lens in [[8,8],[6,6,6],[5,5,5,5],[5,5,5,16]]:
        g,s=torus(lens);out.append(dict(model="torus",lens=lens,**g.metrics(s)))
    for k in [4,6,8]:
        out.append(dict(model="bipartite",d=k,**Graph(2*k,[(a,b) for a in range(k) for b in range(k,2*k)]).metrics()))
    return out

def run_cell(n,k,rep):
    init=random_edges(n,k,np.random.default_rng(np.random.SeedSequence([20261218,n,k,rep])))
    before=Graph(n,init).metrics(); results=[]
    for i,(name,relaxed,mode) in enumerate([('fixed_Q',False,'Q'),('relaxed_Q',True,'Q'),('fixed_P',False,'P'),('null',False,'Q')]):
        g=Graph(n,init);rng=np.random.default_rng(np.random.SeedSequence([20261218,n,k,rep,i+1])); stages=[]
        for beta in [0,.25,1,4,12]:
            acc=0; tries=12*len(g.edges)
            for _ in range(tries):acc+=g.propose(rng,relaxed,mode,0 if name=='null' else beta)
            g.verify()
            stages.append(dict(beta=beta,accept=acc/tries,score=g.score(mode)/n,q=g.score('Q')/n,p=g.score('P')/n))
        results.append(dict(model=name,stages=stages,final=g.metrics()))
    return dict(n=n,k=k,rep=rep,initial=before,models=results)

def gate(cells):
    out=[]
    for name in ['fixed_Q','relaxed_Q','fixed_P','null']:
      for k in [4,6,8]:
        rs={n:[next(m['final'] for m in r['models'] if m['model']==name) for r in cells if r['n']==n and r['k']==k] for n in [128,256]}
        ratio=float(np.median([r['mean_distance'] for r in rs[256]])/np.median([r['mean_distance'] for r in rs[128]]))
        passes=[bool(r['q']>=.65 and 1.5<=r['spectral_dimension'][2]<=4.5 and 1.5<=r['spectral_dimension'][3]<=4.5 and abs(r['spectral_dimension'][2]-r['spectral_dimension'][3])<=1) for n in [128,256] for r in rs[n]]
        out.append(dict(model=name,k=k,distance_ratio=ratio,passes=passes,overall=all(passes) and ratio>=1.10))
    return out

def main():
    c=controls()
    cells=[]
    for n in [64,128,256]:
      for k in [4,6,8]:
        for rep in range(3):
          cells.append(run_cell(n,k,rep))
    return dict(schema=1,control=c,cells=cells,gates=gate(cells))

if __name__=='__main__':
    print(json.dumps(main(),sort_keys=True,indent=2,allow_nan=False))
