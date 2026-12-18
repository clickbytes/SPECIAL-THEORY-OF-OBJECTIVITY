import json,math,cmath
import numpy as np
betas=[0,.1,.338,.71,.99];eps=[1e-3,1e-6,1e-10];rows=[]
for b in betas:
 gamma=1/math.sqrt(1-b*b);p=gamma*b
 for e in eps:
  f=(2+e)/(math.hypot(1+e,p)+math.hypot(1,p));rows.append(dict(beta=b,gamma=gamma,internal_energy_ratio=e,exact_splitting_fraction=f,leading_1_over_gamma=1/gamma,relative_correction=f*gamma-1));assert 0<f<=1+1e-14
  if e==1e-10:assert abs(f*gamma-1)<1e-10
  if b==0:assert abs(f-1)<1e-14
modes=[];beta_pair=[.1,.71]
for k in [0,.5,1]:
 f=[(1-b*b)**(k/2) for b in beta_pair];delta=abs(f[0]-f[1]);zero=math.pi/delta if delta else None;records=[]
 for phase in [0,math.pi,2*math.pi,5*math.pi,10*math.pi]+([zero] if zero else []):
  C=sum(cmath.exp(-1j*phase*v) for v in f)/2; avg=cmath.exp(-1j*phase*sum(f)/2)
  assert abs(C)<=1+1e-14
  records.append(dict(rest_phase_rad=phase,coherence_real=C.real,coherence_imag=C.imag,visibility=abs(C),mean_phase_visibility=abs(avg),reduced_purity=(1+abs(C)**2)/2))
 if zero:assert records[-1]['visibility']<1e-12
 modes.append(dict(k=k,phase_factors=f,first_zero_rest_phase_rad=zero,records=records))
print(json.dumps(dict(splitting_table=rows,two_momentum_components=beta_pair,synthetic_coherence=modes,notes=['Free stable composite two-level idealization with shared canonical momentum.','Trace over momentum suppresses internal coherence while total state evolves unitarily; no irreversible aging.','Only k=1 leading order corresponds to standard SR here.','No preferred frame implied by the SR baseline.']),indent=2))
