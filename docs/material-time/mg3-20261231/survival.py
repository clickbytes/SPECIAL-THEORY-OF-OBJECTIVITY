"""Frisch & Smith, AJP 31 (1963), Table I and p.355. Historical units."""
from statistics import mean
from math import exp, log, hypot
from itertools import product
import json

top=[568,554,582,527,588,559]
bottom=[412,403,436,395,393]
assert sum(top)==3378 and sum(bottom)==2039
X=1907/299.8  # microseconds at c

def result(H,L,BH=13,BL=11,tau=2.211):
    H-=BH
    L-=BL
    R=L/H
    A=X/tau
    S=exp(-A)
    return dict(corrected=[H,L],ratio=R,factor=-A/log(R),
                factor_slow=-A/(.992*log(R)),fast_null=S,
                required_gain=R/S,missing_per_hour=L-H*S,
                missing_fraction=1-S/R)

def omit(x,i):
    return mean(x[:i]+x[i+1:])

r=result(563,408)
y=result(mean(top),mean(bottom))
assert round(r['factor'],1)==8.8 and round(r['ratio'],3)==.722
sd_R=r['ratio']*hypot(9/397,10/550)
sd_gamma=r['factor']*sd_R/(-log(r['ratio'])*r['ratio'])
assert round(sd_gamma,1)==.8
trials=[result(omit(top,i),omit(bottom,j),bh,bl,t)
        for i,j,bh,bl,t in product(range(6),range(5),(11,15),(9,13),(2.208,2.214))]
extreme=result(max(top),min(bottom),11,13,2.214)
assert min(x['required_gain'] for x in trials)>extreme['required_gain']
# Invert the nuisance interval directly. J is a lower-site excess relative to H.
def lower_gamma(max_gain,max_added):
    ratio=(y['ratio']-max_added)/max_gain
    if ratio<=0:
        return 0
    return -(X/2.214)/log(ratio)

transfer=[dict(gain=g,extra=j,lower=lower_gamma(g,j)) for g,j in
          product((1.,1.1,1.2,2.,5.,10.,13.),(0.,.05,.2))]
for z in transfer:
    assert abs(z['gain']*exp(-X/2.214/z['lower'])+z['extra']-y['ratio'])<1e-14
print(json.dumps(dict(printed=r,means=y,sd=[sd_R,sd_gamma],stress_N=len(trials),
                      stress={key:[min(v[key] for v in trials),max(v[key] for v in trials)]
                              for key in ('ratio','factor','required_gain')},
                      extreme=extreme,transfer=transfer),indent=2))
