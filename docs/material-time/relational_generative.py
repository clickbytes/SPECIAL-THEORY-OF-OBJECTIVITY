"""Frozen generative-control experiment. Fixed p; no metric input for candidate."""
import json, math
import numpy as np

def measure(edges):
    n=len(edges); anc=[0]*n; desc=[0]*n; height=[1]*n
    for j in range(n):
        bits=0; h=1
        for i in np.flatnonzero(edges[:j,j]):
            i=int(i)
            bits|=anc[i]|(1<<i)
            h=max(h,height[i]+1)
        anc[j]=bits; height[j]=h
    for i in range(n-1,-1,-1):
        bits=0
        for j in np.flatnonzero(edges[i,i+1:])+i+1:
            j=int(j)
            bits|=desc[j]|(1<<j)
        desc[i]=bits
    a=[x.bit_count() for x in anc]; d=[x.bit_count() for x in desc]
    assert sum(a)==sum(d)
    return np.array([sum(a)/math.comb(n,2),sum(i*j for i,j in zip(a,d))/math.comb(n,3),max(height)/math.sqrt(n)])

def percolation(rng,n,p):
    return measure(np.triu(rng.random((n,n))<p,1))

def permutation(rng,n):
    v=rng.permutation(n)
    # This relation is already transitively closed. Vector counting avoids O(n²) Python loops.
    order=np.triu(v[:,None]<v[None,:],1)
    a=order.sum(axis=0); d=order.sum(axis=1)
    tails=[]
    from bisect import bisect_left
    for x in v:
        i=bisect_left(tails,x)
        if i==len(tails):tails.append(x)
        else:tails[i]=x
    return np.array([a.sum()/math.comb(n,2),np.dot(a,d)/math.comb(n,3),len(tails)/math.sqrt(n)])

def summary(rows):
    a=np.asarray(rows)
    return {'mean':a.mean(axis=0).tolist(),'se':(a.std(axis=0,ddof=1)/math.sqrt(len(a))).tolist()}

def run(refinement=False):
    seed=20261221 if refinement else 20261220
    rng=np.random.default_rng(seed)
    # Exact negative & positive controls independent of random results.
    assert np.allclose(measure(np.triu(np.ones((8,8),dtype=bool),1)),[1,1,math.sqrt(8)])
    assert np.allclose(measure(np.zeros((8,8),dtype=bool)),[0,0,1/math.sqrt(8)])
    edges=np.zeros((4,4),dtype=bool); edges[0,1]=edges[1,2]=edges[2,3]=True
    assert np.allclose(measure(edges),[1,1,2])
    grid=[.001,.002,.003,.004,.005,.006,.008,.01,.012,.015,.02,.025,.03,.04,.05,.07,.1]
    if refinement: grid=[.041,.042,.043,.044,.045,.046,.047,.048,.049]
    training=[]
    for p in grid:
        s=summary([percolation(rng,256,p) for _ in range(100 if refinement else 60)])
        training.append(dict(p=p,**s))
    best=min(training,key=lambda q:abs(q['mean'][0]-.5))['p']
    heldout=[]
    for n in [128,256,512,1024]:
        cand=summary([percolation(rng,n,best) for _ in range(100)])
        ref=summary([permutation(rng,n) for _ in range(100)])
        delta=np.array(cand['mean'])-np.array(ref['mean'])
        pooled=np.hypot(cand['se'],ref['se'])
        tol=np.maximum([.02,.02,.10],3*pooled)
        heldout.append(dict(n=n,candidate=cand,reference=ref,difference=delta.tolist(),pooled_se=pooled.tolist(),tolerance=tol.tolist(),passes=(np.abs(delta)<=tol).tolist()))
    return dict(seed=seed,metric_order=['pair_fraction','three_chain_fraction','height_over_sqrt_n'],training=training,chosen_p=best,heldout=heldout,overall_pass=all(all(x['passes']) for x in heldout))

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('--refinement',action='store_true')
    print(json.dumps(run(parser.parse_args().refinement),indent=2,allow_nan=False))
