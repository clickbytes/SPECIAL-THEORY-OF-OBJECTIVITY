"""Finite exact recurrence outputs and independent composition controls."""
from collections import defaultdict
import csv
from fractions import Fraction as F
import hashlib
from itertools import product
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile

import numpy as np
from scipy.special import digamma, gammaln, gammasgn

HERE=Path(__file__).resolve().parent
LAB=HERE.parents[1]
FCRIT=F(5,24)
HISTORICAL=((F(3,4),F(1,10)),(F(3,4),F(1,4)),(F(1,2),F(1,4)),(F(1,4),F(1,2)))
GRID=tuple(product((F(i,10) for i in range(11)),repeat=2))+HISTORICAL
DIAGNOSTIC=tuple(F(x) for x in ("0",".01",".025",".05",".1",".125",".15",".18",".2",".205",".21",".215",".225",".25",".3",".4",".5",".75","1"))+(FCRIT,)
FLIPS=sorted(set((1-q)*e for q,e in GRID)|set(DIAGNOSTIC))


def direct_count(f,steps):
    """Exact finite Markov chain of the number of plus edges."""
    distribution={1:F(1)}
    M=1
    for _ in range(steps):
        next_distribution=defaultdict(F)
        for C,p in distribution.items():
            for parent in (0,1):
                parent_prob=F(C if parent else M-C,M)
                for flip in (0,1):
                    birth=parent^flip
                    increment=-parent+6*birth
                    prob=p*parent_prob*(f if flip else 1-f)
                    if prob:
                        next_distribution[C+increment]+=prob
        distribution=next_distribution
        M+=5
        assert sum(distribution.values())==1
        assert all(0<=c<=M for c in distribution)
    return [sum(p*F(2*C-M,M)**k for C,p in distribution.items()) for k in range(1,5)]


def rational_moments(f,steps):
    mu,nu,rho,tau=(5-12*f,25+24*f,125-468*f,625+1776*f)
    old=[F(1)]*4
    M=1
    for _ in range(steps):
        a,b=F(M,M+5),F(1,M+5)
        x,y,z,w=old
        old=[(a+b*mu)*x,
             (a*a+2*a*b*mu)*y+b*b*nu,
             (a**3+3*a*a*b*mu)*z+(3*a*b*b*nu+b**3*rho)*x,
             (a**4+4*a**3*b*mu)*w+(6*a*a*b*b*nu+4*a*b**3*rho)*y+b**4*tau]
        M+=5
    return old


def product_gamma(alpha,shift,t):
    """Product (1+shift/(j+alpha)), including exact early zeros and signs."""
    shifted=alpha+shift
    if shifted.denominator==1 and shifted<=0:
        if t>int(-shifted):
            return 0.
        # Before the first exact zero the finite rational product is well
        # defined, whereas the separate gamma factors have poles.
        return float(math.prod((alpha+j+shift)/(alpha+j) for j in range(t)))
    a,s=float(alpha),float(shifted)
    lg=gammaln(t+s)-gammaln(t+a)+gammaln(a)-gammaln(s)
    sign=gammasgn(t+s)*gammasgn(s)
    return float(sign*np.exp(lg))


def analytic(f,M):
    t=(M-1)//5
    alpha=F(6,5)
    mu=5-12*f
    nu=25+24*f
    b=2*mu-5
    mean=product_gamma(alpha,-F(12,5)*f,t)
    if b==0:
        D=1+float(nu/5)*(digamma(t+float(alpha))-digamma(float(alpha)))
    else:
        stationary=float(-nu/b)
        D=stationary+(1-stationary)*product_gamma(alpha,b/5,t)
    return mean,D/M


def graph_conditional_controls():
    """Exhaust parent, neighbor, inheritance and innovation on small graph states."""
    sys.path.insert(0,str(LAB))
    from mechanisms import offdiag
    graphs=(
        [(0,1),(1,2),(2,3)],
        [(0,1),(0,2),(0,3),(3,4)],
        [(0,1),(1,2),(2,0),(2,3),(3,4)],
        [(0,1)],
    )
    count=0
    q,e=F(1,2),F(1,4)
    f,r=(1-q)*e,(1-q)*(1-e)
    max_native=0.
    for edges in graphs:
        M=len(edges)
        adjacency=[[j for j,other in enumerate(edges) if i!=j and set(edge)&set(other)]
                   for i,edge in enumerate(edges)]
        for tags in product((-1,1),repeat=M):
            m=F(sum(tags),M)
            for kernel in ("identity","balanced","candidate"):
                K=[]
                for i,neighbors in enumerate(adjacency):
                    row=[F(0)]*M
                    for j in neighbors:
                        k_i,k_j=len(neighbors),len(adjacency[j])
                        value=(F(0) if kernel=="identity" else F(1,k_i) if kernel=="candidate"
                               else F(1,max(k_i,k_j)))
                        row[j]=value
                        max_native=max(max_native,abs(float(value)-offdiag(kernel,k_i,k_j)))
                    row[i]=1-sum(row)
                    assert all(p>=0 for p in row) and sum(row)==1
                    K.append(row)
                if kernel in ("identity","balanced"):
                    assert all(K[i][j]==K[j][i] for i in range(M) for j in range(M))
                neighbor=sum(F(1,M)*K[i][j]*tags[j] for i in range(M) for j in range(M))
                delta=neighbor-m
                mismatch=sum(F(1,M)*K[i][j] for i in range(M) for j in range(M) if tags[i]!=tags[j])
                expectation=square=F(0)
                for i,A in enumerate(tags):
                    for mode,p in (("inherit",q),("flip",f),("copy",r)):
                        choices=[(A,F(1))] if mode=="inherit" else [(-A,F(1))] if mode=="flip" else list(zip(tags,K[i]))
                        for Y,prob in choices:
                            new=F(M*m-A+6*Y,M+5)
                            expectation+=F(1,M)*p*prob*new
                            square+=F(1,M)*p*prob*new*new
                mean_formula=((M+5-12*f)*m+6*r*delta)/(M+5)
                second_formula=((M*M+2*M*(5-12*f))*m*m+12*M*r*m*delta+25+24*f+24*r*mismatch)/(M+5)**2
                assert expectation==mean_formula
                assert square==second_formula
                if kernel in ("identity","balanced"):
                    assert delta==0
                count+=1
    assert max_native<1e-14
    return dict(graph_state_kernel_checks=count,maximum_native_offdiag_difference=max_native)


def load_moments(path):
    with path.open() as stream:
        return {(F(int(row["numerator"]),int(row["denominator"])),int(row["g"])):{k:float(v) for k,v in row.items() if k not in ("numerator","denominator","g")} for row in csv.DictReader(stream)}


def run(directory):
    directory=Path(directory)
    with tempfile.TemporaryDirectory() as temp:
        binary=Path(temp)/"moments"
        subprocess.run(["g++","-O3","-std=c++17",str(HERE/"moments.cpp"),"-o",str(binary)],check=True)
        args="".join(f"{p.numerator} {p.denominator}\n" for p in FLIPS)
        with (directory/"moments.csv").open("w") as stream:
            subprocess.run([str(binary)],input=args,text=True,stdout=stream,check=True)
    data=load_moments(directory/"moments.csv")
    assert len(data)==len(FLIPS)*9
    rational_count=0
    for f in (F(0),F(1,10),F(1,8),FCRIT,F(1,2),F(11,12),F(1)):
        for t in range(1,11):
            assert direct_count(f,t)==rational_moments(f,t)
            rational_count+=1
        if f in FLIPS:
            ref=rational_moments(f,1)
            assert all(abs(data[f,1][f"m{k}"]-float(ref[k-1]))<1e-15 for k in range(1,5))
    max_scalar=max_analytic_mean=max_analytic_second=0.
    max_probability_violation=0.
    for (f,g),r in data.items():
        M=int(r["M"])
        mean,second=analytic(f,M)
        max_scalar=max(max_scalar,abs(r["m2"]-r["second_scalar"]))
        max_analytic_mean=max(max_analytic_mean,abs(mean-r["m1"]))
        max_analytic_second=max(max_analytic_second,abs(second-r["m2"]))
        max_probability_violation=max(max_probability_violation,-r["variance"],r["m4"]-r["m2"],r["m2"]-1)
        assert abs(r["m2"]-r["second_scalar"])<1e-12
        assert abs(mean-r["m1"])<1e-7 and abs(second-r["m2"])<1e-7
        assert r["variance"]>=-1e-14 and r["m4"]<=r["m2"]+1e-14
    with (directory/"phase-grid.csv").open("w",newline="") as stream:
        fields=["q","epsilon","f","g","M","root_magnetization","root_D_share_gap","variance_m","binder"]
        writer=csv.DictWriter(stream,fieldnames=fields,lineterminator="\n")
        writer.writeheader()
        for q,e in GRID:
            f=(1-q)*e
            for g in range(3,10):
                r=data[f,g]
                # Single-root f=0 is exactly absorbing. Keep the raw floating
                # recurrence in moments.csv and impose the analytic boundary
                # in the E4-facing projection to avoid fictitious variation.
                mean,variance,binder=((1.,0.,2/3) if f==0 else
                                     (r["m1"],r["variance"],r["binder"]))
                writer.writerow(dict(q=str(q),epsilon=str(e),f=str(f),g=g,M=int(r["M"]),
                                     root_magnetization=mean,root_D_share_gap=mean,
                                     variance_m=variance,binder=binder))
    examples=[]
    for f in (F(0),F(1,40),F(1,8),F(1,5),FCRIT,F(1,4),F(3,10),F(1,2),F(1)):
        r=data[f,9]
        r8=data[f,8]
        slope=-math.log(r["m2"]/r8["m2"])/math.log(6)
        M=int(r["M"])
        row=dict(f=str(f),g9_m1=r["m1"],g9_m2=r["m2"],g9_variance=r["variance"],
                 g9_binder=r["binder"],effective_g8_g9_second_exponent=slope,
                 asymptotic_exponent=min(float(24*f/5),1.))
        if f>FCRIT:
            row.update(g9_M_m2=M*r["m2"],asymptotic_M_m2=float((25+24*f)/(24*f-5)))
        elif f==FCRIT:
            row.update(g9_M_m2_over_logM=M*r["m2"]/math.log(M),asymptotic_M_m2_over_logM=float((25+24*f)/5))
        examples.append(row)
    summary=dict(unique_f=len(FLIPS),grid_pairs=len(GRID),moment_rows=len(data),rational_count_checks=rational_count,
                 max_scalar_second_difference=max_scalar,max_analytic_mean_abs_difference=max_analytic_mean,
                 max_analytic_second_abs_difference=max_analytic_second,max_probability_violation=max_probability_violation,
                 graph_controls=graph_conditional_controls(),examples=examples,
                 variance_maxima=[dict(g=g,f=str(max(FLIPS,key=lambda f:data[f,g]["variance"])),
                                      variance=max(data[f,g]["variance"] for f in FLIPS)) for g in range(3,10)])
    (directory/"summary.json").write_text(json.dumps(summary,indent=2,allow_nan=False)+"\n")
    print(json.dumps(summary,indent=2))

if __name__=="__main__":
    run(Path(sys.argv[1]) if len(sys.argv)>1 else HERE)
