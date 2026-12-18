"""Finite graph/spin equilibrium and stochastic-matrix Hamiltonian controls."""
import itertools
import json
import math
from collections import defaultdict
import numpy as np
from scipy.special import logsumexp
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.sparse.linalg import eigsh, ArpackNoConvergence

def ensemble(n,m):
    edges=list(itertools.combinations(range(n),2))
    index={e:i for i,e in enumerate(edges)}
    keys=[]; adj=[]; features=[]; occupied=[]
    k=2*m/n
    for inds in itertools.combinations(range(len(edges)),m):
        A=[set() for _ in range(n)]
        for j in inds:
            a,b=edges[j];A[a].add(b);A[b].add(a)
        distances=[]
        for a in range(n):
            seen={a};front={a};d=total=0
            while front:
                front=set().union(*(A[v] for v in front))-seen
                if front:
                    d+=1;total+=d*len(front);seen|=front
            if len(seen)!=n:break
            distances.append(total)
        if len(distances)!=n:continue
        d=np.array([len(x) for x in A])
        W=sum(math.comb(x,2) for x in d)
        common=[len(A[a]&A[b]) for a,b in edges]
        T=sum(common[j] for j in inds)/3
        S=sum(2 if x==2 else -x if x>=3 else 0 for x in common)-6*T
        keys.append(sum(1<<j for j in inds));adj.append(A);occupied.append(inds)
        features.append([S/(math.comb(int(k),2) if k.is_integer() else k*(k-1)/2),S/W,T,float(d.std()/d.mean()),sum(distances)/(n*(n-1))])
    return edges,index,keys,adj,np.array(features),np.array(occupied)

def spin_data(n,edges,occupied):
    nums=np.arange(2**n)
    spins=2*((nums[:,None]>>np.arange(n))&1)-1
    products=np.array([spins[:,a]*spins[:,b] for a,b in edges])
    sums=products[occupied].sum(axis=1)
    return spins,sums

def even_trace(n,edges,inds,K):
    masks=[(1<<edges[j][0])^(1<<edges[j][1]) for j in inds]
    terms=[0]*(len(masks)+1)
    for sub in range(1<<len(masks)):
        parity=count=0
        for j,v in enumerate(masks):
            if (sub>>j)&1:parity^=v;count+=1
        if parity==0:terms[count]+=1
    return 2**n*math.cosh(K)**len(masks)*sum(v*math.tanh(K)**i for i,v in enumerate(terms))

def equilibrium(n,m):
    edges,ix,keys,A,feat,occ=ensemble(n,m)
    spins,S=spin_data(n,edges,occ);F=feat[:,0];M2=spins.mean(axis=1)**2
    checks=[];rows=[]
    for K in [-1,-.5,0,.5,1]:
        for j in [0,len(keys)-1]:
            z=np.exp(K*S[j]).sum();other=even_trace(n,edges,occ[j],K)
            checks.append(abs(z-other)/z)
        for b in [0,.25,1]:
            base=b*F-logsumexp(b*F)
            lw=b*F[:,None]+K*S; p=np.exp(lw-logsumexp(lw))
            pg=p.sum(axis=1);ps=p.sum(axis=0)
            meanF=pg@F;meanS=np.sum(p*S)
            rows.append(dict(K=K,b=b,means=dict(zip(['F','Q','triangles','degree_cv','distance'],map(float,pg@feat))),
                variance_F=float(pg@(F-meanF)**2),M2=float(ps@M2),edge_agreement=float((1+meanS/m)/2),
                cov_F_S=float(np.sum(p*(F[:,None]-meanF)*(S-meanS))),
                kl_graph=float(np.sum(pg*(np.log(pg)-base))),
                spin_flip_error=float(np.max(abs(p-p[:,::-1]))),
                factorization_error=float(np.max(abs(p-np.exp(base[:,None])/len(spins)))) if K==0 else None))
    return dict(n=n,m=m,graphs=len(keys),spin_states=len(spins),max_even_trace_relerror=max(checks),rows=rows)

def graph_moves(n,m,edges,ix,keys,A):
    keyidx={g:i for i,g in enumerate(keys)}
    proposals=[]
    def bit(a,b):return 1<<ix[tuple(sorted((a,b)))]
    for g,B in zip(keys,A):
        q=defaultdict(float)
        for b in range(n):
            for c in sorted(B[b]):
                cand=sorted(B[b]-{c})
                for a in cand:
                    if a not in B[c]:
                        h=g^bit(a,b)^bit(a,c)
                        q[keyidx[h]]+=1/(2*m*len(cand))
        proposals.append(q)
    src=[];dst=[];q=[];rev=[]
    for i,d in enumerate(proposals):
        for j,p in sorted(d.items()):
            src.append(i);dst.append(j);q.append(p);rev.append(proposals[j][i])
    return tuple(np.array(x) for x in (src,dst,q,rev))

def lift(logw,src,dst,q,rev,F,M=None):
    N=len(logw);pi=np.exp(logw-logsumexp(logw));root=np.sqrt(pi)
    p=np.minimum(q,np.exp(logw[dst]-logw[src])*rev)
    back=np.minimum(rev,np.exp(logw[src]-logw[dst])*q)
    off=-np.sqrt(p*back);diag=np.bincount(src,weights=p,minlength=N)
    H=coo_matrix((np.r_[off,diag],(np.r_[src,np.arange(N)],np.r_[dst,np.arange(N)])),shape=(N,N)).tocsr()
    asym=H-H.T
    result=dict(states=N,components=int(connected_components(H,directed=False)[0]),
        balance_error=float(np.max(abs(pi[src]*p-pi[dst]*back))),
        ground_residual=float(np.linalg.norm(H@root)),symmetry_error=float(max(abs(asym.data),default=0)),
        max_exit=float(diag.max()),mean_F=float(pi@F))
    if M is not None:result['M2']=float(pi@(M*M))
    try:
        ev,V=eigsh(H,k=4,which='SA',v0=np.random.default_rng(42).normal(size=N),tol=1e-10,maxiter=30000)
        order=np.argsort(ev);ev=ev[order];V=V[:,order]
        residual=np.linalg.norm(H@V-V*ev,axis=0)
        def weights(obs):
            f=root*(obs-pi@obs); norm=f@f
            return list(map(float,(V.T@f)**2/norm)) if norm>1e-20 else None
        result.update(eigenvalues=list(map(float,ev)),gap=float(ev[1]),max_eigen_residual=float(residual.max()),
                      graph_weights=weights(F),spin_weights=weights(M) if M is not None else None,
                      passed=bool(result['components']==1 and result['ground_residual']<=1e-10 and result['symmetry_error']<=1e-12 and max(residual)<=1e-8 and ev[1]>0))
    except ArpackNoConvergence as exc:
        result.update(passed=False,error=str(exc))
    return result

def graph_lift(n,m):
    E,I,G,A,feat,O=ensemble(n,m);F=feat[:,0]
    src,dst,q,rev=graph_moves(n,m,E,I,G,A)
    return dict(n=n,m=m,rows=[dict(b=b,**lift(b*F,src,dst,q,rev,F)) for b in [0,.25,1,2]])

def joint_lift(n=5,m=6):
    E,I,G,A,feat,O=ensemble(n,m);ng=len(G);sp,S=spin_data(n,E,O);ns=len(sp)
    F=np.repeat(feat[:,0],ns);M=np.tile(sp.mean(axis=1),ng)
    gi,gj,gq,gb=graph_moves(n,m,E,I,G,A)
    a=np.arange(ns)
    gs=(gi[:,None]*ns+a).ravel();gd=(gj[:,None]*ns+a).ravel()
    gq=np.repeat(gq,ns);gb=np.repeat(gb,ns)
    ss=np.repeat(np.arange(ng*ns),n);sd=(ss//ns)*ns+((ss%ns)^np.tile(1<<np.arange(n),ng*ns))
    src=np.r_[gs,ss];dst=np.r_[gd,sd]
    rows=[]
    for K in [-.5,0,.5]:
        lw=.25*F+K*S.ravel()
        for r in [.25,.5,.75]:
            q=np.r_[r*gq,np.full(len(ss),(1-r)/n)]
            back=np.r_[r*gb,np.full(len(ss),(1-r)/n)]
            rows.append(dict(K=K,r=r,**lift(lw,src,dst,q,back,F,M)))
    return dict(n=n,m=m,graphs=ng,spin_states=ns,rows=rows)

def scaling():
    K=np.array([.5,1,1.5,2,2.5,3]);xi=-1/np.log(np.tanh(K));gap=1-np.tanh(2*K)
    L=np.array([32,64,128,256,512,1024]);e=4*np.sin(np.pi/L)
    return dict(glauber=[dict(K=float(a),xi=float(b),gap=float(c)) for a,b,c in zip(K,xi,gap)],
        glauber_z=float(-np.polyfit(np.log(xi[-3:]),np.log(gap[-3:]),1)[0]),
        tfim=[dict(L=int(a),energy=float(b)) for a,b in zip(L,e)],
        tfim_z=float(-np.polyfit(np.log(L[-3:]),np.log(e[-3:]),1)[0]))

def locking():
    ans=[]
    for c1,c2 in [(1,1),(1,2),(.5,3)]:
        a=(c1*c1+c2*c2)/2;d=(c1*c1-c2*c2)/2
        for M in [0,.25,1,4]:
            rows=[]
            for k in [1e-4,1e-3,.01,.1,1]:
                # Stable expression for the lower eigenvalue; sqrt subtraction loses digits.
                rad=math.hypot(M*M,d*k*k)
                lo=a*k*k-(d*k*k)**2/(rad+M*M) if rad+M*M else a*k*k
                hi=a*k*k+M*M+rad
                rows.append(dict(k=k,lo=lo,hi=hi,low_slope=lo/k**2,high_slope=(hi-2*M*M)/k**2,
                    low_relerr=abs(lo-a*k*k)/(a*k*k),matrix_eigen_error=float(np.max(abs(np.linalg.eigvalsh(np.diag([c1*c1*k*k,c2*c2*k*k])+M*M*np.array([[1,-1],[-1,1]]))-[lo,hi])))))
            ans.append(dict(c1=c1,c2=c2,M=M,mean_speed_squared=a,k4_coefficient=-d*d/(2*M*M) if M else None,rows=rows))
    return ans

if __name__=='__main__':
    import sys
    mode=sys.argv[1]
    result={'equilibrium':lambda:[equilibrium(6,m) for m in [6,9,12]],
            'graph':lambda:[graph_lift(6,m) for m in [6,9,12]],'joint':joint_lift,'controls':lambda:dict(scaling=scaling(),locking=locking())}[mode]()
    print(json.dumps(dict(schema=1,mode=mode,data=result),sort_keys=True,separators=(',',':'),allow_nan=False))
