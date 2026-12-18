"""Graph-intrinsic finite Laplacian degeneracy diagnostic, not Lorentz derivation."""
import itertools,json
import numpy as np
from scipy.special import logsumexp
from joint_dynamics import ensemble,spin_data

def analyze(n,m):
    edges,ix,keys,A,features,occ=ensemble(n,m)
    perm=np.array(list(itertools.permutations(range(n))))
    trans=np.array([[1<<ix[tuple(sorted((p[a],p[b])))] for a,b in edges] for p in perm])
    N=len(keys);seen=set();classes=[]
    _,S=spin_data(n,edges,occ)
    for i,mask in enumerate(keys):
        if mask in seen:continue
        orbit=trans[:,occ[i]].sum(axis=1)
        orbitset=set(map(int,orbit));seen|=orbitset
        autos=perm[orbit==mask];assert len(orbitset)*len(autos)==len(perm)
        W=np.zeros((n,n))
        for j in occ[i]:
            a,b=edges[j];W[a,b]=W[b,a]=1.
        L=np.diag(W.sum(axis=1))-W
        ev,V=np.linalg.eigh(L);d=int(sum(abs(ev-ev[1])<1e-8));U=V[:,1:1+d]
        Rs=np.array([U.T@U[p] for p in autos])
        resid=max(float(np.linalg.norm(U[p]-U@R)) for p,R in zip(autos,Rs))
        basis=[]
        for a,b in itertools.combinations_with_replacement(range(d),2):
            B=np.zeros((d,d));B[a,b]=B[b,a]=1
            basis.append(B)
        C=np.column_stack([(Rs.transpose(0,2,1)@B@Rs-B).ravel() for B in basis])
        sv=np.linalg.svd(C,compute_uv=False)
        dim=len(basis)-int(sum(sv>1e-8));protected=d>=2 and dim==1
        rng=np.random.default_rng(102);P=np.zeros_like(W)
        for j in occ[i]:
            a,b=edges[j];P[a,b]=P[b,a]=1.+.001*rng.uniform(-1,1)
        Pbar=np.mean([P[p][:,p] for p in autos],axis=0)
        def spread(X):
            v=np.linalg.eigvalsh(np.diag(X.sum(axis=1))-X)
            return float(np.ptp(v[1:1+d]))
        classes.append(dict(mask=mask,orbit=len(orbitset),automorphisms=len(autos),gap=float(ev[1]),d=d,
            invariant_dimension=dim,protected=bool(protected),representation_residual=resid,
            preserved_spread=spread(Pbar),broken_spread=spread(P),F=float(features[i,0]),
            logZ=[float(logsumexp(K*S[i])) for K in [-1,-.5,0,.5,1]]))
    assert seen==set(keys)
    rows=[]
    for b in [0,.25,1]:
        for j,K in enumerate([-1,-.5,0,.5,1]):
            lw=np.array([np.log(c['orbit'])+b*c['F']+c['logZ'][j] for c in classes])
            p=np.exp(lw-logsumexp(lw))
            def mean(f):return float(p@np.array([f(c) for c in classes]))
            rows.append(dict(b=b,K=K,p_nontrivial=mean(lambda c:c['automorphisms']>1),p_degenerate=mean(lambda c:c['d']>=2),
                p_protected=mean(lambda c:c['protected']),mean_d=mean(lambda c:c['d']),mean_aut=mean(lambda c:c['automorphisms'])))
    return dict(n=n,m=m,labeled=N,classes=classes,rows=rows)
if __name__=='__main__':print(json.dumps(dict(schema=1,data=[analyze(6,m) for m in [6,9,12]]),sort_keys=True,separators=(',',':'),allow_nan=False))
