import json,math
c=299792458.;out=[]
for g in [1.0162,1.041,1.302,1.3959,1.41855,2,7,10,27,40,100,185]:
 b=math.sqrt(1-1/g**2);fac=g*g-1;rows=[]
 for L in [.003,18,100]:
  t=L/(b*c);targets=[];measured=[]
  for eps in [.01,.001,.0001]:
   rv=eps/fac;targets.append(dict(target_gamma_rel=eps,relative_speed_max=rv,speed_max_m_s=rv*b*c,TOF_offset_max_fs=t*rv*1e15,path_length_error_max_um=L*rv*1e6,momentum_error_rel_if_SR_dispersion=eps/(b*b)))
  for dt in [1e-11,1e-12,1e-13]:
   ge=fac*dt/t;measured.append(dict(timing_error_fs=dt*1e15,gamma_rel_linear=ge,linear_valid=ge<.1))
  rows.append(dict(path_m=L,flight_time_ps=t*1e12,targets=targets,example_timing=measured))
 out.append(dict(gamma=g,beta=b,amplification=fac,rows=rows))
print(json.dumps(dict(results=out,notes=['Linear error budget at SR baseline, not actual facility capability.','Each contribution assigned full target; combined uncertainty tighter.','TOF of collider daughter tracks is not direct TOF of short-lived neutral parent.','Beam sqrt(s) is not candidate velocity.']),indent=2))
