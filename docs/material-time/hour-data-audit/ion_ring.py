import json,math,numpy as np
ge=[('SD410',51.,3.5,47.7,1.3),('SD245',48.1,4.1,44.5,2.8)];g1=1.3954;g2=1.3959;delta=math.log(g2/g1);ge_out=[]
for name,t1,s1,t2,s2 in ge:
 d=math.log(t2/t1);se=math.hypot(s1/t1,s2/t2);ge_out.append(dict(detector=name,lab_tau_ms=[t1,t2],log_ratio=d,nominal_se=se,SR_log_ratio=delta,k_estimate=d/delta,k_se=se/delta,SR_residual_sigma=(d-delta)/se,k0_residual_sigma=d/se))
tg,sg,ti,si=270.,9.,121.,4.;haz=1/ti-1/tg;t=1/haz;err=t*t*math.hypot(si/ti**2,sg/tg**2);ru=[]
for f in [-.1,-.05,-.01,0,.01,.05,.1]:
 # lambda_observed = lambda_true + delta_loss; increasing actual extra loss => longer intrinsic lifetime.
 true=1/(haz-f/tg);ru.append(dict(differential_loss_fraction_ground=f,lab_tau_us=true,relative_to_equal_loss=true/t-1,rest_half_us=true*math.log(2)/1.302))
c=299792458.; L=18.;pairs=[('Ge actual',math.sqrt(1-1/g1**2),math.sqrt(1-1/g2**2)),('prospective wide',.5,.7),('prospective narrow',.64,.65),('Xe scan',.178,.278)];design=[]
for label,b1,b2 in pairs:
 b=np.array([b1,b2]);gam=1/np.sqrt(1-b*b);d=float(np.log(gam[1]/gam[0]));tof=L/(c*b); gamma_frac_per_rel_beta=b*b*gam*gam;prec=gamma_frac_per_rel_beta*1e-5;abs_scen=gamma_frac_per_rel_beta*np.sqrt((26e-12/tof)**2+(4e-12/(L/c))**2)
 scenarios=[]
 for s in [0,.001,.003,.01]:
  for kdiff in [1,.01]:
   var=(kdiff*d/5)**2-2*s*s-float(np.sum(prec**2));scenarios.append(dict(fractional_k_offset=kdiff,log_lifetime_systematic_per_speed=s,counts_per_speed_at_5SE=math.ceil(2/var) if var>0 else None))
 design.append(dict(pair=label,beta=b.tolist(),gamma=gam.tolist(),log_gamma_ratio=d,tof_ns=(tof*1e9).tolist(),gamma_frac_precision_if_speed_rel_1e5=prec.tolist(),gamma_frac_uncertainty_illustrative_laser_calibration=abs_scen.tolist(),scenarios=scenarios))
print(json.dumps(dict(Ge=ge_out,Ge_gamma_ratio=g2/g1,Ru_equal_loss_lab_tau_us=t,Ru_nominal_se_us=err,ru_loss_sensitivity=ru,TOF_design=design,notes=['Ge marginal errors and rounded means, two detectors observe shared ions, not independent evidence.','Ru nominal error independent survival estimates, loss equality is an assumption, reanalysis not independent new experiment.','Counting ideal uncensored decay times; practical loss/censoring reduces information and systematic effects may dominate.','2021 relative precision not absolute accuracy; illustrative calibration numbers not measured at proposed velocities.']),indent=2))
