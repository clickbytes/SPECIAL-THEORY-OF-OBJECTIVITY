import json,math,os
os.environ['OPENBLAS_NUM_THREADS']='1';os.environ['OMP_NUM_THREADS']='1'
import numpy as np
import joint_mass_time as j
from concurrent.futures import ProcessPoolExecutor
truth=.4103;F=j.massshape(1866.85,7.14);N=1650.;B=1550.; reps=128
bgtime=.8*j.tshape('exp',[math.log(.13)])+.2*j.tshape('exp',[math.log(.9)]);ratio=np.linspace(.25,.75,j.n_t);bg=B*bgtime[:,None]*(ratio[:,None]*j.left+(1-ratio[:,None])*j.right)
shapes={'none':j.tshape('exp',[math.log(truth)]),'soft':j.tshape('soft',[math.log(truth),.18,math.log(.03)]),'hard':j.tshape('hard',[math.log(truth),.17]),'mixture':.6*j.tshape('soft',[math.log(truth),.12,math.log(.02)])+.4*j.tshape('soft',[math.log(truth),.3,math.log(.05)])}
def trial(arg):
 name,seed=arg;rng=np.random.default_rng(seed);Y=rng.poisson(N*shapes[name][:,None]*F[None,:]+bg);res=[]
 for mo in ['exp','soft']:
  try:
   best,v=j.fit_model(Y,F,mo);fixed,_=j.fit_model(Y,F,mo,fix_tau=truth,init=v);res.append(dict(model=mo,tau=best['tau_ps'],lr=max(0,2*(fixed['nll']-best['nll'])),free_success=best['success'],fixed_success=fixed['success']))
  except Exception as e:res.append(dict(model=mo,error=str(e)))
 return name,res
if __name__=='__main__':
 seeds=np.random.SeedSequence(20261218).spawn(reps*len(shapes));args=[(name,seeds[i*reps+k]) for i,name in enumerate(shapes) for k in range(reps)]
 with ProcessPoolExecutor(max_workers=4) as pool: all_results=list(pool.map(trial,args,chunksize=2))
 out=[]
 for name in shapes:
  for mo in ['exp','soft']:
   r=[x for n,rs in all_results if n==name for x in rs if x['model']==mo];valid=[x for x in r if x.get('free_success') and x.get('fixed_success') and np.isfinite(x['tau']) and np.isfinite(x['lr'])];a=np.array([v['tau'] for v in valid]); b=np.array([v['lr'] for v in valid]);out.append(dict(generator=name,fit=mo,n=len(r),successful=len(valid),tau_q10_median_q90=np.quantile(a,[.1,.5,.9]).tolist() if len(a) else None,nominal_lr_rej_3p841=float(np.mean(b>3.841459)) if len(b) else None,nominal_lr_rej_9=float(np.mean(b>9)) if len(b) else None,lr_q10_median_q90=np.quantile(b,[.1,.5,.9]).tolist() if len(b) else None))
 print(json.dumps(dict(trials_per_shape=reps,truth_tau_ps=truth,seed=20261218,generator_signal_acceptance=list(shapes),summaries=out,trial_results=all_results,notes=['Synthetic counts only; selected counts equalized across generators.','Likelihood-ratio thresholds nominal; model boundaries, nuisance parameters and mismatch can invalidate reference distribution.','No claim about measured detector acceptance or physical false-alert rate.']),indent=2))
