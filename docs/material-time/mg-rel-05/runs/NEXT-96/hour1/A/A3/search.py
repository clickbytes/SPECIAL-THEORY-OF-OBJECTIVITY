"""Distance-only matching, prefix connectivity and exact cut diagnostic for untreated g3."""
from functools import lru_cache
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import shortest_path

BANDS={'short':(2,4),'middle':(5,9),'far':(10,173),'far10':(10,19),'far20':(20,173)}


def distances(edges):
    u,v=np.asarray(edges).T
    a=csr_matrix((np.ones(len(u)),(u,v)),shape=(174,174))
    return shortest_path(a,directed=False,unweighted=True,method='FW').astype(int)


def zvalue(edges):
    """Tarjan bridge test and stationary volumes on 174 vertices."""
    adj=[[] for _ in range(174)]
    for x,y in edges:
        adj[x].append(y)
        adj[y].append(x)
    clock=0
    order=[-1]*174
    cuts=[]
    def visit(x,parent):
        nonlocal clock
        low=order[x]=clock
        clock+=1
        volume=len(adj[x])
        for y in adj[x]:
            if y==parent:
                continue
            if order[y]>=0:
                low=min(low,order[y])
            else:
                level,v=visit(y,x)
                low=min(low,level)
                if level>order[x]:
                    cuts.append(v)
                volume+=v
        return low,volume
    assert visit(0,-1)[1]==432 and clock==174
    return sum((u+1)*(433-u) for u in cuts)


class Context:
    def __init__(self, edges):
        self.edges=[tuple(map(int,e)) for e in edges]
        self.distance=distances(edges)
        self.initial=zvalue(self.edges)
        u,v=np.asarray(edges).T
        span=self.distance[u[:,None],v]
        self.bounds=np.minimum(span,span.T),np.maximum(span,span.T)
        self.simple=np.array([[len(set(x+y))==4 for y in self.edges] for x in self.edges])
        self.eligible={k:(self.simple & (self.bounds[0]>=a) & (self.bounds[1]<=b))
                       for k,(a,b) in BANDS.items()}
        self.adj=[set() for _ in range(174)]
        for x,y in self.edges:
            self.adj[x].add(y)
            self.adj[y].add(x)

    def try_order(self,pairs):
        """Check simple graph, connectivity after every switch and all endpoint roles."""
        adj=[a.copy() for a in self.adj]
        edges=self.edges.copy()
        for i,j in pairs:
            (a,b),(c,d)=edges[i],edges[j]
            assert len({a,b,c,d})==4
            if d in adj[a] or b in adj[c]:
                return None
            adj[a].remove(b)
            adj[b].remove(a)
            adj[c].remove(d)
            adj[d].remove(c)
            adj[a].add(d)
            adj[d].add(a)
            adj[c].add(b)
            adj[b].add(c)
            edges[i],edges[j]=(a,d),(c,b)
            # If a and b are reconnected, c and d must also be reconnected.
            seen={a}
            todo=[a]
            while todo and b not in seen:
                for x in adj[todo.pop()]:
                    if x not in seen:
                        seen.add(x)
                        todo.append(x)
            if b not in seen:
                return None
        assert all(len(a)==len(b) for a,b in zip(adj,self.adj))
        assert [x for x,y in edges]==[x for x,y in self.edges]
        assert sorted(y for x,y in edges)==sorted(y for x,y in self.edges)
        return edges

    def valid(self,pairs):
        for order in (pairs,pairs[::-1]):
            changed=self.try_order(order)
            if changed is not None:
                return zvalue(changed),order
        return None


def matchings(ctx,slots,band,cap=128):
    """Enumerate matchings by branching at minimum residual degree, with exact empty-stratum detection."""
    assert len(set(slots))==len(slots)==20
    mask=ctx.eligible[band]
    partners={i:frozenset(j for j in slots if mask[i,j]) for i in slots}
    def options(left):
        i=min(left,key=lambda k:(len(partners[k]&left),k))
        return i,sorted(partners[i]&left)

    @lru_cache(None)
    def possible(left):
        if not left:
            return True
        i,js=options(left)
        return any(possible(left-{i,j}) for j in js)

    def generate(left):
        if not left:
            yield []
            return
        i,js=options(left)
        for j in js:
            other=left-{i,j}
            if possible(other):
                for rest in generate(other):
                    yield [(i,j)]+rest

    attempts=0
    found={}
    exhausted=True
    for pairs in generate(frozenset(slots)):
        if attempts==cap:
            exhausted=False
            break
        attempts+=1
        result=ctx.valid(pairs)
        if result is not None:
            z,order=result
            found.setdefault(z,order)
    return found,attempts,exhausted


def overlap(matches):
    """Minimum common span in Z, keeping the realized three witnesses."""
    if not all(matches):
        return None
    values=[np.array(sorted(x)) for x in matches]
    targets=np.unique(np.concatenate(values))
    matrix=np.array([v[np.minimum(np.searchsorted(v,targets),len(v)-1)] for v in values])
    j=np.argmin(np.ptp(matrix,axis=0))
    return tuple(map(int,matrix[:,j]))
