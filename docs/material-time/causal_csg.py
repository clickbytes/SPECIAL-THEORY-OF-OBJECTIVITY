"""Frozen CSG comparison with exact subset-law checks and bitset metrics."""
from bisect import bisect_left
import hashlib
import itertools
import json
import math
from pathlib import Path
import platform

import numpy as np
import scipy
from scipy.special import gammaln

HERE=Path(__file__).parent
FAMILIES=[('gaussian',[.15,.25,.35,.5,.7,1,1.4,2,3]),('factorial',[.05,.1,.2,.4,.7,1,2,4,8]),
          ('finite',[1,2,3,4,6,8,12,16]),('fixed_p',[.044])]
SIZES=[128,256,512,1024,2048]
SEEDS=dict(train=20261223,heldout=20261224,permutation=20261225,checks=20261226)


def rng_for(seed,family,index,replicate):
    return np.random.default_rng(np.random.SeedSequence([seed,family,index,replicate]))


def log_t(family,value,k):
    if family=='gaussian':
        return -value*k*(k-1)/2
    if family=='factorial':
        return k*math.log(value)-gammaln(k+1)
    if family=='finite':
        return np.where(k<=value,0.,-np.inf)
    if family=='fixed_p':
        return k*math.log(value/(1-value))
    raise ValueError(family)


def distribution(family,value,j):
    k=np.arange(j+1,dtype=float)
    logs=(gammaln(j+1)-gammaln(k+1)-gammaln(j-k+1)+log_t(family,value,k))
    w=np.exp(logs-np.max(logs))
    return w/w.sum()


def tables(family,value,n):
    cumulative=[]
    means=[]
    for j in range(n):
        pmf=distribution(family,value,j)
        cdf=np.cumsum(pmf)
        cdf[-1]=1.
        cumulative.append(cdf)
        means.append(float(pmf@np.arange(j+1)))
    return cumulative,np.array(means)


def subset_birth(rng,cdfs,n):
    direct=[]
    for j in range(n):
        if j==0:
            direct.append(())
            continue
        k=int(np.searchsorted(cdfs[j],rng.random(),side='right'))
        assert 0<=k<=j
        direct.append(tuple(sorted(map(int,rng.choice(j,k,replace=False)))) if k else ())
    return direct


def ancestors(direct):
    masks=[]
    heights=[]
    for j,parents in enumerate(direct):
        bits=0; height=1
        for i in parents:
            assert 0<=i<j
            bits|=masks[i]|(1<<i)
            height=max(height,heights[i]+1)
        masks.append(bits)
        heights.append(height)
    return masks,heights


def measure(direct):
    n=len(direct)
    masks,heights=ancestors(direct)
    desc=[0]*n
    for j in range(n-1,-1,-1):
        combined=desc[j]|(1<<j)
        for i in direct[j]:
            desc[i]|=combined
    a=[x.bit_count() for x in masks]; d=[x.bit_count() for x in desc]
    assert sum(a)==sum(d)
    return np.array([sum(a)/math.comb(n,2),sum(x*y for x,y in zip(a,d))/math.comb(n,3),max(heights)/math.sqrt(n),
                     sum(map(len,direct))/n])


def permutation(rng,n):
    v=rng.permutation(n)
    order=np.triu(v[:,None]<v[None,:],1)
    a=order.sum(axis=0); d=order.sum(axis=1)
    tails=[]
    for x in v:
        i=bisect_left(tails,x)
        if i==len(tails):
            tails.append(x)
        else:
            tails[i]=x
    return np.array([a.sum()/math.comb(n,2),np.dot(a,d)/math.comb(n,3),len(tails)/math.sqrt(n)])


def summary(rows):
    a=np.asarray(rows)
    return dict(mean=a.mean(axis=0).tolist(),se=(a.std(axis=0,ddof=1)/math.sqrt(len(a))).tolist())


def closure(parent,subset):
    result=0
    for i,anc in enumerate(parent):
        if (subset>>i)&1:
            result|=anc|(1<<i)
    return result


def stem_maximal(parent,stem):
    nonmax=0
    for i,anc in enumerate(parent):
        if (stem>>i)&1:
            nonmax|=anc
    return (stem&~nonmax).bit_count()


def weight(t,n):
    return sum(math.comb(n,k)*t[k] for k in range(n+1))


def transition(t,j,size,maxima):
    return sum(math.comb(size-maxima,k-maxima)*t[k] for k in range(maxima,size+1))/weight(t,j)


def enumerate_all_posets(maxn):
    layers=[[()]]
    for j in range(maxn):
        layer=set()
        for parent in layers[-1]:
            for subset in range(1<<j):
                layer.add(parent+(closure(parent,subset),))
        layers.append(sorted(layer))
    return layers


def natural_perms(poset):
    for perm in itertools.permutations(range(len(poset))):
        added=0
        for i in perm:
            if poset[i]&~added:
                break
            added|=1<<i
        else:
            yield perm


def tiny_checks():
    layers=enumerate_all_posets(4)
    permodel=[]
    for fi,(family,values) in enumerate(FAMILIES):
        for vi,value in enumerate(values):
            t=np.exp(log_t(family,value,np.arange(16+1,dtype=float)))
            transition_error=0.; norm_error=0.; covariance_error=0.; checked_stems=0; checked_paths=0
            for layer in layers:
                for parent in layer:
                    j=len(parent); grouped={}
                    for subset in range(1<<j):
                        s=closure(parent,subset)
                        grouped[s]=grouped.get(s,0.)+t[subset.bit_count()]/weight(t,j)
                    norm_error=max(norm_error,abs(sum(grouped.values())-1))
                    for s,observed in grouped.items():
                        expected=transition(t,j,s.bit_count(),stem_maximal(parent,s))
                        transition_error=max(transition_error,abs(observed-expected))
                        checked_stems+=1
            for poset in layers[4]:
                probs=[]
                for perm in natural_perms(poset):
                    prob=math.prod(transition(t,j,poset[i].bit_count(),stem_maximal(poset,poset[i]))
                                   for j,i in enumerate(perm))
                    probs.append(prob)
                    checked_paths+=1
                covariance_error=max(covariance_error,max(probs)-min(probs))
            cdfs,_=tables(family,value,256)
            cdfs_short,_=tables(family,value,128)
            short=subset_birth(rng_for(SEEDS['checks'],fi,vi,0),cdfs_short,128)
            long=subset_birth(rng_for(SEEDS['checks'],fi,vi,0),cdfs,256)
            prefix_equal=short==long[:128] and ancestors(short)[0]==ancestors(long)[0][:128]
            assert prefix_equal and max(transition_error,norm_error,covariance_error)<=1e-12
            row=dict(family=family,value=value,prefix_equal=prefix_equal,checked_stems=checked_stems,
                     checked_paths=checked_paths,transition_error=transition_error,norm_error=norm_error,
                     covariance_error=covariance_error)
            if family=='fixed_p':
                binomial_error=max(max(abs(float(d)-math.comb(j,k)*value**k*(1-value)**(j-k))
                                       for k,d in enumerate(distribution(family,value,j))) for j in range(17))
                assert binomial_error<=1e-12
                row['binomial_error']=binomial_error
            permodel.append(row)
    assert np.allclose(measure([tuple(range(i)) for i in range(8)])[:3],[1,1,math.sqrt(8)])
    assert np.allclose(measure([() for _ in range(8)])[:3],[0,0,1/math.sqrt(8)])
    assert np.allclose(measure([(),(0,),(1,),(2,)])[:3],[1,1,2])
    return dict(poset_counts=[len(layer) for layer in layers],models=permodel)


def average_path_bound(means):
    n=len(means); p=np.zeros(n); p[1:]=means[1:]/np.arange(1,n)
    prefix=np.cumsum(np.log1p(p)); total=0.
    for j in range(1,n):
        if p[j]>0:
            total+=float(np.exp(np.minimum(0.,math.log(p[j])+prefix[j-1]-prefix[:j])).sum())
    return total/math.comb(n,2)


def run():
    control=tiny_checks()
    training=[]; winners=[]
    for fi,(family,values) in enumerate(FAMILIES[:3]):
        family_rows=[]
        for vi,value in enumerate(values):
            cdfs,means=tables(family,value,256)
            results=summary([measure(subset_birth(rng_for(SEEDS['train'],fi,vi,rep),cdfs,256))
                             for rep in range(60)])
            family_rows.append(dict(value=value,mean=results['mean'][:3],se=results['se'][:3],
                                    selected_k_sample_mean=results['mean'][3],selected_k_sample_se=results['se'][3],
                                    selected_k_exact_mean=float(means.mean())))
        best=min(family_rows,key=lambda q:abs(q['mean'][0]-.5))['value']
        training.append(dict(family=family,candidates=family_rows,chosen=best))
        winners.append((fi,family,best))
    winners.append((3,'fixed_p',.044))
    references={n:summary([permutation(rng_for(SEEDS['permutation'],4,si,rep),n) for rep in range(100)])
                for si,n in enumerate(SIZES)}
    heldout=[]
    for fi,family,value in winners:
        cdfs,means=tables(family,value,max(SIZES))
        family_rows=[]
        for si,n in enumerate(SIZES):
            candidate=summary([measure(subset_birth(rng_for(SEEDS['heldout'],fi,si,rep),cdfs,n))
                               for rep in range(100)])
            ref=references[n]
            delta=np.array(candidate['mean'][:3])-np.array(ref['mean'])
            pooled=np.hypot(candidate['se'][:3],ref['se'])
            tol=np.maximum([.02,.02,.1],3*pooled)
            bound=average_path_bound(means[:n])
            family_rows.append(dict(n=n,candidate=dict(mean=candidate['mean'][:3],se=candidate['se'][:3]),reference=ref,
                                    difference=delta.tolist(),pooled_se=pooled.tolist(),tolerance=tol.tolist(),passes=(np.abs(delta)<=tol).tolist(),
                                    expected_pair_upper=bound,pair_bound_sampling_check=candidate['mean'][0]<=bound+3*candidate['se'][0],
                                    selected_k_sample_mean=candidate['mean'][3],selected_k_sample_se=candidate['se'][3],
                                    selected_k_exact_mean=float(means[:n].mean())))
        analytic={}
        if family=='gaussian':
            analytic=dict(limsup_expected_r_upper=math.exp(-value),limsup_expected_t_upper=math.exp(-3*value))
        if family=='finite':
            analytic=dict(limsup_expected_r_upper=0.)
        heldout.append(dict(family=family,value=value,records=family_rows,overall_pass=all(all(row['passes']) for row in family_rows),
                            cells_passed=sum(sum(row['passes']) for row in family_rows),analytic=analytic))
    return dict(schema=1,protocol_sha256=hashlib.sha256((HERE/'causal-csg-protocol.md').read_bytes()).hexdigest(),
                versions=dict(python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__),
                metric_order=['pair_fraction','three_chain_fraction','height_over_sqrt_n'],seeds=SEEDS,
                tiny_controls=control,training=training,heldout=heldout)


if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True,separators=(',',':'),allow_nan=False))
