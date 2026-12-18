import json,math,numpy as np
c=299792458.;g=9.81;R=6371000.;Omega=7.292115e-5;rot=Omega*R*math.cos(math.radians(52));t=3600.
coef=1800/2.0204e15;sr2=4.6e-14;th_day=5e-13
rows=[]
for v in [0,-30,30,-100,100,-300,300,-1000,1000]:
 for h in [0,1000,10000]:
  kin=-(v*v+2*v*rot)/(2*c*c); grav=g*h/c**2
  rows.append(dict(v_east_m_s=v,h_m=h,kinematic_fraction=kin,gravitational_fraction=grav,total_ns_1hr=(kin+grav)*t*1e9))
ideal=.5*(300/c)**2; budgets=[]
for frac in [.01,.1,1]:
 q=frac*ideal; budgets.append(dict(target_fraction=frac,max_fractional_nuisance=q,Th_temperature_K=q/coef,height_error_m=q*c*c/g,speed_error_m_s_balanced=q*c*c/300,Th_day_repeatability_over_target=th_day/q,Sr2_systematic_over_target=sr2/q))
# Differential ratio of co-moving species: y = eta * q + nuisance constant + temperature coefficient + direction bias + drift.
# q normalized by ideal to keep rank scale interpretable; temperature normalized by independent design step.
rng=np.random.default_rng(20261218); configs=[]
for mode in ['single_direction','balanced_temperature_aliased','balanced_independent_temperature','balanced_randomized']:
 n=120; tt=np.linspace(-1,1,n)
 if mode=='single_direction': v=np.full(n,300.)
 else: v=np.tile([0,300,0,-300,100,-100],20)
 if mode=='balanced_randomized': v=rng.permutation(v)
 q=(v*v+2*v*rot)/(2*c*c)/ideal
 temperature=q.copy() if mode in ['single_direction','balanced_temperature_aliased'] else np.tile([-1,1,0,1,-1,0],20) if mode=='balanced_independent_temperature' else rng.choice([-1,0,1],size=n)
 direction=np.sign(v); X=np.column_stack([np.ones(n),q,temperature,direction,tt]); _,s,vh=np.linalg.svd(X,full_matrices=False);rank=np.linalg.matrix_rank(X);null=vh[rank:]; ident=bool(np.all(abs(null[:,1])<1e-10))
 noise=2e-14; cov=np.linalg.pinv(X.T@X)*noise**2; se=float(np.sqrt(cov[1,1])/ideal) if ident else None
 configs.append(dict(mode=mode,n=n,rank=int(rank),n_parameters=5,eta_identifiable=ident,eta_standard_error=se,singular_values=s.tolist(),condition_number=float(s[0]/s[-1]) if rank==5 else None))
print(json.dumps(dict(c_m_s=c,latitude_deg=52,reference_rotation_m_s=rot,th_temperature_fraction_per_K=coef,SR_300m_s_fraction=ideal,Sr2_stationary_systematic=sr2,Th_between_day_repeatability=th_day,trajectory_examples=rows,nuisance_budgets=budgets,synthetic_design=configs,notes=['Weak-field arithmetic; not user-specific location or flight path.','Co-moving ratio cancels common proper time under universal SR. It measures differential response; reference comparison required for common-mode.','No flight platform capability asserted.','Stationary clock uncertainty values are not in-motion performance.','Linear covariance assumes independent Gaussian noise and exact design; actual correlations, calibration uncertainties, acceleration and drift require validation.']),indent=2))
