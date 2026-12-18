"""Frozen protocol: relational-clock-protocol.md. Seed 20261218; c=1."""
import json
from bisect import bisect_left
import math
import numpy as np

def se(a):
    return float(np.std(a, ddof=1)/math.sqrt(len(a)))

def draws(rng, mu, reps):
    n = rng.poisson(mu,size=reps)
    lengths=[]
    for count in n:
        # Sorted independent null coordinates: random ordering of the second.
        tail=[]
        for x in rng.random(count):
            i=bisect_left(tail,x)
            if i==len(tail):
                tail.append(x)
            else:
                tail[i]=x
        lengths.append(len(tail))
    return n,np.array(lengths)

def ratio(a,b,power=1):
    a0,b0=float(np.mean(a)),float(np.mean(b))
    r=(a0/b0)**power
    return r,r*power*math.hypot(se(a)/a0,se(b)/b0)

def stats(a):
    return dict(mean=float(np.mean(a)),se=se(a))

def run():
    rng=np.random.default_rng(20261218)
    reps=200
    flat=[]
    for rho in [1000,10000,100000]:
        rest_n,rest_l=draws(rng,rho/2,reps)
        for beta in [0,.5,.9,.99]:
            exact=math.sqrt(1-beta**2)
            n,l=(rest_n,rest_l) if beta==0 else draws(rng,rho*exact**2/2,reps)
            r,e=ratio(l,rest_l) if beta else (1.,0.)
            count=math.sqrt(2*np.mean(n)/rho)
            count_se=count*se(n)/(2*np.mean(n))
            flat.append(dict(rho=rho,beta=beta,reference=exact,N=stats(n),L=stats(l),chain_ratio=r,chain_ratio_se=e,count_tau=count,count_tau_se=count_se))
    conformal=[]
    a=.4; rho=40000; reps2=10000
    for T in [1,.5,.25,.125]:
        f=math.sinh(a*T/2)/(a*T/2)
        means=[rho*T*T/2*math.exp(2*a*x)*f*f for x in (0,1)]
        n0,n1=[rng.poisson(m,reps2) for m in means]
        m0,m1=[rng.poisson(rho*T*T/2,reps2) for _ in range(2)]
        r,e=ratio(n1,n0,.5); r2,e2=ratio(m1,m0,.5)
        conformal.append(dict(T=T,a=a,rho=rho,expected_ratio=math.exp(a),N0=stats(n0),N1=stats(n1),expected_N0=means[0],expected_N1=means[1],calibrated_ratio=r,calibrated_ratio_se=e,compensated_N0=stats(m0),compensated_N1=stats(m1),compensated_ratio=r2,compensated_ratio_se=e2,geodesic_over_stationary=f))
    paths=[]
    for rho in [1000,10000,100000]:
        rest_n,rest_l=draws(rng,rho/2,reps)
        for pieces in [2,4,8]:
            ns=[];ls=[]
            for _ in range(pieces):
                n,l=draws(rng,rho*(.6/pieces)**2/2,reps)
                ns.append(n);ls.append(l)
            total=np.sum(ls,axis=0)
            r,e=ratio(total,rest_l)
            local=np.array([math.sqrt(2*np.mean(n)/rho) for n in ns])
            errors=[t*se(n)/(2*np.mean(n)) for t,n in zip(local,ns)]
            paths.append(dict(rho=rho,pieces=pieces,reference=.6,chain_ratio=r,chain_ratio_se=e,count_tau=float(np.sum(local)),count_tau_se=math.sqrt(sum(e*e for e in errors))))
    base=np.array([[1,.5,1,.5],[1,-.5,1,-.5]])
    c=np.array([0,0,1,0]); g=np.array([0,0,0,1])
    designs={'two_rates':base,'common_calibration':np.vstack([base,c]),'differential_calibration':np.vstack([base,g]),'both_calibrations':np.vstack([base,c,g])}
    nulls=[[1,0,-1,0],[0,1,0,-1]]
    assert all(np.allclose(base@v,0) for v in nulls)
    ranks={key:int(np.linalg.matrix_rank(mat)) for key,mat in designs.items()}
    assert ranks=={'two_rates':2,'common_calibration':3,'differential_calibration':3,'both_calibrations':4}
    return dict(seed=20261218,flat_trials=200,conformal_trials=10000,flat=flat,conformal=conformal,paths=paths,design_ranks=ranks,two_rate_null_vectors=nulls)

if __name__=='__main__':
    print(json.dumps(run(),indent=2,allow_nan=False))
