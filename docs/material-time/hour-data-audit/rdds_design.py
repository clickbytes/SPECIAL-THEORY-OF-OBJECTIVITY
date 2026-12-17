import json, math
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.stats import norm
b=np.array([.178,.278]); g=1/np.sqrt(1-b*b); delta=float(np.log(g[1]/g[0]))
opt=minimize_scalar(lambda x:-x*x/np.expm1(x),bounds=(.01,8),method='bounded'); x=opt.x; I=-opt.fun
# Length scaling baseline beta. If comparing to gamma predicted by measured speeds, derivatives differ under alternative;
# for planned SR residual derivative d log(beta gamma)/d beta = 1/(beta*(1-beta**2)).
scenarios=[]
for sb in [0,1e-5,1e-4,1e-3]:
 for sh in [0,.001,.003,.01]:
  vs=float(np.sum((sb/(b*(1-b*b)))**2)+2*sh*sh)
  for z in [3,5]:
   denom=(delta/z)**2-vs
   scenarios.append(dict(beta_sigma=sb,slope_sigma=sh,z=z,systematic_sigma=math.sqrt(vs),ideal_counts_per_speed=math.ceil(2/I/denom) if denom>0 else None))
rng=np.random.default_rng(20261218); ntr=20000; sims=[]
for n in [20000,100000,250000,1000000]:
 for sh in [0,.001,.003,.01]:
  for k in [0,1]:
   # True lengths referenced to SR nominal; h independently drawn; perfect separate calibration except its error.
   theta=(k-1)*np.log(g); h=rng.normal(0,sh,(ntr,2)); hhat=h+rng.normal(0,sh,(ntr,2)); p0=np.exp(-x*np.exp(-theta+h)); p=rng.binomial(n,p0)/n
   est=-np.log(-np.log(p)/x)+hhat
   contrast=est[:,1]-est[:,0]+delta
   se=np.sqrt(np.sum((1-p)/(n*p*np.log(p)**2),axis=1)+2*sh*sh)
   true=k*delta; sr=(contrast-delta)/se; no=contrast/se
   sims.append(dict(n=n,slope_sigma=sh,k=k,mean_contrast=float(np.mean(contrast)),coverage95=float(np.mean(np.abs(contrast-true)<=1.96*se)),reject_sr_5sigma=float(np.mean(np.abs(sr)>5)),reject_k0_5sigma=float(np.mean(np.abs(no)>5))))
result=dict(beta=b.tolist(),gamma=g.tolist(),log_gamma_ratio=delta,optimal_gap_over_D=x,fisher_per_candidate=I,calibration_and_counts=scenarios,simulations=sims,simulation_trials=ntr,notes=['Counts are independently classified survival trials per speed, not collected gamma events or acquisition time.','Calibration sigma is for log attenuation length, not generic intensity precision.','No beta error included in Monte Carlo; analytic planning includes beta metrology.','Systematic bias, efficiency, correlated noise and losses can invalidate nominal coverage.'])
print(json.dumps(result,indent=2))
