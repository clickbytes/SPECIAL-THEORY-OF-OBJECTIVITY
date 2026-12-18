import json,math,numpy as np
from pathlib import Path
rows=[];theory=[]
for name,fn in [('R13','lhcb400-first-local.npy'),('R14','lhcb400-holdout-local.npy')]:
 if not Path(fn).exists():continue
 x=np.load(fn)
 for ip in [5,10,20]:
  a=x[(x[:,6]<ip)&(abs(x[:,0]-1864.84)<=15)]
  for l in [10,20,30]:
   n=int(np.sum(a[:,3]>=l));rows.append(dict(sample=name,ipchi2_max=ip,threshold_mm=l,eligible_records=len(a),long_records=n,conditional_nonprompt_or_other_fraction_if_no_true_long=n/len(a) if len(a) else None,max_mm=float(a[:,3].max()) if len(a) else None))
for tau in [.4103,.45,.5]:
 for l in [10,20,30]:
  logp=-l/(.299792458*tau*math.log(10));theory.append(dict(tau_ps=tau,threshold_mm=l,log10_survival_upper=logp,log10_N_for_one_expected=-logp,log10_union_bound={str(k):min(0,k+logp) for k in [9,15,21,30]}))
print(json.dumps(dict(records=rows,diagnostic_hypothesis=theory,notes=['Not observed calibrated prompt D0 counts; selected display candidates and geometry only.','No-dilation comparison conditional on genuine prompt population, actual geometry, fixed exponential lifetime and beta<=1.','Opportunity counts arbitrary stress tests, not measured collider exposure.','Any apparent long-tail contradiction could be contaminated by wrong PV, secondary origin, misidentification or incorrect unit/calibration; independent verification required.']),indent=2))
