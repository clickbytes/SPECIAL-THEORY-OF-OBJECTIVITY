"""Exact finite local-slide proposal/Metropolis-Hastings balance."""
import itertools, json, math
from collections import defaultdict
import numpy as np
from scipy.special import logsumexp
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

N=6
EDGES=list(itertools.combinations(range(N),2))
INDEX={e:i for i,e in enumerate(EDGES)}
def bit(a,b):return 1<<INDEX[tuple(sorted((a,b)))]
def adj(mask):
    A=[set() for _ in range(N)]
    for j,(a,b) in enumerate(EDGES):
        if mask>>j&1:A[a].add(b);A[b].add(a)
    return A
def get_metrics(A):
    distances=[];deg=np.array(list(map(len,A)))
    for i in range(N):
        seen={i};front={i};d=0;s=0
        while front:
            front=set().union(*(A[v] for v in front))-seen
            if front:d+=1;s+=d*len(front);seen|=front
        if len(seen)!=N:return None
        distances.append(s)
    W=sum(math.comb(len(a),2) for a in A);S=T3=0
    for a,b in EDGES:
        c=len(A[a]&A[b]);S+=2 if c==2 else (-c if c>=3 else 0)
        if b in A[a]:T3+=c
    return dict(num=S-2*T3,q=(S-2*T3)/W,cv=float(deg.std()/deg.mean()),maxdegree=int(deg.max()),triangles=T3//3,mean_distance=sum(distances)/(N*(N-1)))

def analyze(k):
    m=N*k//2; states=[]; metrics=[]
    for comb in itertools.combinations(range(len(EDGES)),m):
        key=sum(1<<j for j in comb);z=get_metrics(adj(key))
        if z is not None:states.append(key);metrics.append(z)
    idx={g:i for i,g in enumerate(states)}
    proposals=[];expected_ratios=[]
    for g in states:
        A=adj(g);q=defaultdict(float);rat={}
        for b in range(N):
            for c in sorted(A[b]):
                cand=sorted(A[b]-{c})
                if not cand:q[g]+=1/(2*m);continue
                for a in cand:
                    p=1/(2*m*len(cand))
                    if a in A[c]:q[g]+=p
                    else:
                        h=g^bit(a,b)^bit(a,c)
                        assert h in idx
                        q[h]+=p;rat[h]=len(cand)/len(A[c])
        proposals.append(q);expected_ratios.append(rat)
    ir=[];jc=[];qs=[];rev=[];max_ratio_error=0.;max_qrow=0.
    for i,q in enumerate(proposals):
        max_qrow=max(max_qrow,abs(sum(q.values())-1))
        for h,p in q.items():
            j=idx[h]
            if j==i:continue
            back=proposals[j][states[i]]
            max_ratio_error=max(max_ratio_error,abs(back/p-expected_ratios[i][h]))
            ir.append(i);jc.append(j);qs.append(p);rev.append(back)
    ir=np.array(ir);jc=np.array(jc);qs=np.array(qs);rev=np.array(rev)
    B=coo_matrix((np.ones(len(ir)),(ir,jc)),shape=(len(states),)*2)
    components=int(connected_components(B,directed=False)[0])
    F=np.array([r['num']/math.comb(k,2) for r in metrics])
    values={s:np.array([r[s] for r in metrics]) for s in ['q','cv','maxdegree','triangles','mean_distance']}
    out=[]
    for beta in [0,.25,1,4,12]:
        pi=np.exp(beta*F-logsumexp(beta*F))
        p=np.minimum(qs,np.exp(beta*(F[jc]-F[ir]))*rev)
        diag=1-np.bincount(ir,weights=p,minlength=len(states))
        P=coo_matrix((np.concatenate([p,diag]),(np.concatenate([ir,np.arange(len(states))]),np.concatenate([jc,np.arange(len(states))]))),shape=(len(states),)*2).tocsr()
        back=np.minimum(rev,np.exp(beta*(F[ir]-F[jc]))*qs)
        out.append(dict(beta=beta,min_diag=float(diag.min()),row_error=float(np.max(abs(np.asarray(P.sum(axis=1)).ravel()-1))),
                        stationarity_error=float(np.max(abs(pi@P-pi))),balance_error=float(np.max(abs(pi[ir]*p-pi[jc]*back))),
                        prob_Fmax=float(pi[F==F.max()].sum()),**{s:float(pi@v) for s,v in values.items()}))
    return dict(k=k,states=len(states),components=components,ratio_error=max_ratio_error,qrow_error=max_qrow,Fmax=float(F.max()),steps=out)

if __name__=="__main__":
    print(json.dumps(dict(schema=1,rows=[analyze(k) for k in [2,3,4]]),sort_keys=True,separators=(',',':'),allow_nan=False))
