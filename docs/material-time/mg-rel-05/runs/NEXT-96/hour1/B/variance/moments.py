"""Finite conditional signed bridge moments from archived disagreement flags only."""
import csv
from functools import lru_cache
import itertools
import json
from math import comb, prod, sqrt
from pathlib import Path
import sys
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from evidence import B, SNAP, digest, write, receipt
from B1.check import deletion

N = 128
M0,M6,M7 = 216,46656,279936
METRICS = ['var6','cov67','var7']


@lru_cache(None)
def growth(a,end,start=M0):
    return prod(1+a/m for m in range(start,end,5))


@lru_cache(None)
def coefficients(n):
    # x^n expanded in rising factorials. x x^overline k = x^overline(k+1) - k x^overline k
    if n==0:
        return [1]
    prev=coefficients(n-1)+[0]
    return [0]+[prev[k-1]-k*prev[k] for k in range(1,n+1)]


def rising(x,n):
    return prod(range(x,x+n))


def moment(p,q,end,d,h=0,start=M0):
    # E[(P-Q)^d (P+Q)^h]
    result=0.
    for i in range(d+1):
        for j in range(h+1):
            mul=comb(d,i)*comb(h,j)*(-1)**(d-i)
            for a,x in enumerate(coefficients(i+j)):
                for b,y in enumerate(coefficients(d+h-i-j)):
                    if x*y:
                        result+=mul*x*y*rising(p,a)*rising(q,b)*growth(a+b,end,start)
    return result


def law(p,q,early=M6,late=M7,start=M0,n=N):
    def f(end,d,h=0):
        return moment(p,q,end,d,h,start)
    def single(end):
        a,b=growth(1,end,start),growth(2,end,start)
        mu=a*(p-q)
        v=(p-q)**2*(b-a*a)+(p+q)*(b-a)
        if p+q==0:
            return 0.,0.,0.
        assert abs(f(end,2)-mu**2-v)<1e-6
        fourth=sum(comb(4,k)*(-mu)**(4-k)*f(end,k) for k in range(5))
        return mu,v,fourth
    x,vx,fourx=single(early)
    y,vy,foury=single(late)
    a,b=growth(1,late,early),growth(2,late,early)
    cov=a*vx
    def centered(d,h=0):
        return f(early,d+2,h)-2*x*f(early,d+1,h)+x*x*f(early,d,h)
    mu22=b*centered(2)+(b-a)*centered(0,1)-2*y*a*centered(1)+y*y*vx
    matrix=np.array([vx,cov,vy])
    # Exact variance of the unbiased sample covariance for iid repeats.
    sampling=(np.array([fourx,mu22,foury])-(n-2)/(n-1)*matrix**2+
              np.array([vx*vx,vx*vy,vy*vy])/(n-1))/n
    assert min(sampling)>=-1e-8
    return matrix,np.maximum(sampling,0.)


def overlaps(a,b):
    # Bounds for Cov(D_T,D_D). A common first lead always remains. The
    # second lead aligns only if both births agree.
    joint=a*b
    cpos=int((joint==1).sum())
    cneg=int((joint==-1).sum())
    def interval(end):
        r,s=growth(1,end),growth(2,end)
        drift=(s-r*r)*int(a.sum())*int(b.sum())
        fixed=(s-1)/2
        full=s-r
        return np.array([drift+fixed*cpos-full*cneg,drift+full*cpos-fixed*cneg])
    lo=interval(M6)
    return np.array([lo,growth(1,M7,M6)*lo,interval(M7)])


def load():
    assert digest(B/'B3/continuations.csv')=='ee44713de3deca8d5f88c5798d38a983f1ec1175fde573297f525f1b5198eac1'
    assert digest(SNAP)=='f21a5146bcc7d5abe7885703dc7fcbfdd66ea3fb7c4a11fbf042dc7ad3b725be'
    assert digest(HERE/'PROTOCOL.md')=='c30c72cb46fc7e8251ea1f732e64a30c68baa2c034a6ff23bc4991a866eb189b'
    x=np.full((N,32,2,2,2),np.nan)
    with (B/'B3/continuations.csv').open() as stream:
        for row in csv.DictReader(stream):
            k,h,r,g=[int(row[j]) for j in ('repeat','history','root','g')]
            target=x[k,h-1,r,g-6]
            assert np.isnan(target).all()
            target[0]=int(row['B_long'])-int(row['B_short'])
            target[1]=(int(row['S_long'])-int(row['S_short']))/(2*6**(2*g))
    assert np.isfinite(x).all()
    signs=np.zeros((32,2,M0),int)
    with np.load(SNAP) as archive:
        for h,r in itertools.product(range(32),range(2)):
            for name,sign in (('local',-1),('far',1)):
                edges=archive[f'h{h+1}_r{r}_g3_{name}_passive_edges'].tolist()
                masks=deletion(edges)[1]
                signs[h,r,list(masks)]+=sign
    return signs,x


def empirical(x):
    y=x-x.mean(axis=0)
    return np.stack(((y[...,0]**2).sum(axis=0),(y[...,0]*y[...,1]).sum(axis=0),
                     (y[...,1]**2).sum(axis=0)),axis=-1)/(len(x)-1)


def fmt(v):
    return dict(zip(METRICS,np.asarray(v).tolist()))


def main():
    signs,data=load()
    observed=empirical(data[...,0])
    weighted=empirical(data[...,1])
    truth=np.empty_like(observed)
    variance=np.empty_like(observed)
    bounds=np.empty((32,3,2))
    table=[]
    plan=json.loads((B/'B2/targets.json').read_text())
    for h in range(32):
        bounds[h]=overlaps(*signs[h])
        for r in range(2):
            a=signs[h,r]
            p,q=int((a==1).sum()),int((a==-1).sum())
            truth[h,r],variance[h,r]=law(p,q)
            for g,end in enumerate((M6,M7)):
                predicted=plan['history_predictions'][h]['forecasts'][4*r+2*g]
                assert abs(growth(1,end)*(p-q)/end-predicted)<1e-12
            se=np.sqrt(variance[h,r])
            z=[float(err/s) if s else None for err,s in zip(observed[h,r]-truth[h,r],se)]
            table.append(dict(history=h+1,root='TD'[r],P=p,Q=q,
                theoretical=fmt(truth[h,r]),empirical=fmt(observed[h,r]),se=fmt(se),
                standardized_difference=fmt(z),empirical_U=fmt(weighted[h,r])))
    summary={}
    for r,key in enumerate(('T','D','pooled')):
        values=data[:,:,r] if r<2 else data.mean(axis=2)
        within=empirical(values[...,0]).mean(axis=0)
        details=dict(empirical=fmt(within),
                     empirical_full_repeat=fmt(empirical(values[...,0].mean(axis=1))),
                     empirical_U=fmt(empirical(values[...,1]).mean(axis=0)),
                     empirical_U_full_repeat=fmt(empirical(values[...,1].mean(axis=1))))
        if r<2:
            expected=truth[:,r].mean(axis=0)
            se=np.sqrt(variance[:,r].sum(axis=0))/32
            details.update(analytic=fmt(expected),analytic_full_repeat=fmt(expected/32),
                           se=fmt(se),standardized_difference=fmt((within-expected)/se))
        else:
            cross_bounds=bounds.mean(axis=0)
            pooled_bounds=(truth.mean(axis=0).sum(axis=0)[:,None]+2*cross_bounds)/4
            details.update(analytic_bounds=fmt(pooled_bounds),
                           analytic_full_repeat_bounds=fmt(pooled_bounds/32),
                           cross_root_bounds=fmt(cross_bounds),
                           empirical_cross_root_symmetrized=fmt(2*within-observed.mean(axis=(0,1))))
        summary[key]=details
    result=dict(description='D is the signed count before dividing by M. Entries are mean within-start moments unless marked full_repeat.',
                generations=[6,7],replicates=N,independent_starts=32,summary=summary,per_start=table)
    out=HERE/'moments.json'
    write(out,result)
    receipt('variance',out,'moments.py',[SNAP,B/'B1/check.py',B/'B2/targets.json',
            B/'B3/continuations.csv',B/'B3/receipt.json',HERE/'PROTOCOL.md'],
            dict(repeats=N,paired_histories=32,root_starts=64,source_rows=16384),
            'Conditional urn moments through order four, independent B2 mean checks, per-start records.',
            'Exact finite sample standard errors of each average within-root variance and covariance.',
            'Dependent diagnostic on B3. Cross-root overlap only bounded. No asymptotic U variance.',
            'Review directional disagreement law and empirical U variation.')
    print(json.dumps(summary,indent=2))


if __name__=='__main__':
    main()
