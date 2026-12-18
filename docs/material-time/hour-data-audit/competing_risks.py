import json,math,numpy as np
c=299792458.;beta=np.array([.5,.7]);g=1/np.sqrt(1-beta**2);dg=float(np.log(g[1]/g[0]));t0=221/1.302;loss=1/270.;d=1/(t0*g);N=1000;reps=1000
# Exact information under independent event/censoring model. For cause-labelled log rate var = 1/E[nD]. For exit-only estimate difference of two hazards.
analytic=[]
for H in [100,300,1000]:
 p_up=1-np.exp(-(d+loss)*H);p_gr=1-np.exp(-loss*H);p_D=d/(d+loss)*p_up;varA=1/p_D;varB=((d+loss)**2/p_up+loss**2/p_gr)/d**2
 for frac in [1,.1,.01]:
  analytic.append(dict(horizon_us=H,difference_k=frac,expected_decay_prob=p_D.tolist(),counts_per_speed_per_cohort_labelled=math.ceil(float(sum(varA))*(5/(frac*dg))**2),counts_per_speed_per_cohort_exit_only=math.ceil(float(sum(varB))*(5/(frac*dg))**2)))
rng=np.random.default_rng(20261218);sim=[];H=300.
for mismatch in [-.05,-.01,0,.01,.05]:
 for flip in [0,.01,.05]:
  kA=[];kB=[];seA=[];seB=[];invalidA=invalidB=0
  for _ in range(reps):
   decay=rng.exponential(1/d,(N,2));exit=rng.exponential(1/(loss*(1+mismatch)),(N,2));exp=np.minimum(np.minimum(decay,exit),H);evt=exp<H;true_decay=(decay<exit)&evt;flipmask=(rng.random((N,2))<flip)&evt;lab=true_decay^flipmask;nD=lab.sum(axis=0);nU=evt.sum(axis=0);up_exp=exp.sum(axis=0);gr=rng.exponential(1/loss,(N,2));nG=(gr<H).sum(axis=0);gr_exp=np.minimum(gr,H).sum(axis=0)
   lamA=nD/up_exp;lamU=nU/up_exp;lamG=nG/gr_exp;lamB=lamU-lamG
   if np.all(lamA>0):kA.append(float(np.log(lamA[0]/lamA[1])/dg));seA.append(float(np.sqrt(np.sum(1/nD))/dg))
   else:invalidA+=1
   if np.all(lamB>0):kB.append(float(np.log(lamB[0]/lamB[1])/dg));seB.append(float(np.sqrt(np.sum((lamU**2/nU+lamG**2/nG)/lamB**2))/dg))
   else:invalidB+=1
  for mode,k,se,inv in [('labelled',kA,seA,invalidA),('exit_only',kB,seB,invalidB)]:
   k=np.array(k);se=np.array(se);sim.append(dict(mode=mode,loss_mismatch=mismatch,label_flip=flip,invalid=inv,k_q10_median_q90=np.quantile(k,[.1,.5,.9]).tolist(),median_naive_se=float(np.median(se)),nominal95_coverage=float(np.mean(abs(k-1)<=1.96*se))))
print(json.dumps(dict(beta=beta.tolist(),gamma=g.tolist(),real_k=1,rest_tau_us=t0,loss_mean_us=270,analytic=analytic,simulation_injections_per_cohort_per_speed=N,simulation_trials_per_condition=reps,simulation=sim,notes=['Synthetic independent exponential hazards; observed time is min(decay,loss,censor).','Cause labelled estimator ignores wrong event labels, exit-only estimator assumes identical ground/upper losses.','Count targets assume ideal independent observations and known trajectory, no systematics; not practical facility yield.','Proof of equal-loss assumption needs independent measurements; data alone cannot identify mismatch.']),indent=2))
