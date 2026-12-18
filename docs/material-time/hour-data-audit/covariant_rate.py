import json,math,numpy as np
c=299792458.;G=lambda b:1/math.sqrt(1-float(b@b));four=lambda b:np.r_[G(b),G(b)*b]
def dot(a,b):return -a[0]*b[0]+a[1:]@b[1:]
def boost(u,b):
 gamma=G(b);r=b@b;bp=b@u[1:];return np.r_[gamma*(u[0]-bp),u[1:]+((gamma-1)*bp/r-gamma*u[0])*b] if r else u.copy()
rng=np.random.default_rng(20261218);maxerr=0
for _ in range(1000):
 v=rng.normal(size=3);v=v/np.linalg.norm(v)*rng.uniform(0,.8);w=rng.normal(size=3);w=w/np.linalg.norm(w)*rng.uniform(0,.8);z=rng.normal(size=3);z=z/np.linalg.norm(z)*rng.uniform(0,.8);u,n=four(v),four(w);old=-dot(u,n);new=-dot(boost(u,z),boost(n,z));maxerr=max(maxerr,abs(old-new));assert abs(old-new)<1e-12
V=370000/c;gv=1/math.sqrt(1-V*V);rows=[]
for v in [30.,300.,3000.,.1*c,.5*c]:
 b=v/c;g=1/math.sqrt(1-b*b);gm1=b*b*g*g/(g+1); # stable gamma-1
 even=gv*gm1;odd=gv*g*b*V;approx_e=.5*b*b;approx_o=b*V
 rows.append(dict(v_m_s=v,beta=b,background_beta=V,delta_chi_parallel_plus=even-odd,delta_chi_parallel_minus=even+odd,delta_chi_perpendicular=even,reversal_odd_magnitude=odd,reversal_even=even,approx_even=approx_e,approx_odd=approx_o,conditional_differential_coupling_limits=[dict(sensitivity=s,even=s/abs(even),odd=s/abs(odd)) for s in [1e-14,1e-16,1e-18]]))
print(json.dumps(dict(max_absolute_scalar_error=maxerr,random_tests=1000,illustrative_background_speed_m_s=370000,designs=rows,notes=['Observer scalar does not imply particle Lorentz symmetry if n is physical.','No physical background field asserted; 370 km/s is an illustrative chosen relative speed, not an absolute-speed measurement.','No conservation law or dynamics for n supplied.','Bounds are conditional arithmetic, not measured.','Reversal odd signal sign depends on convention, axis and background direction.']),indent=2))
