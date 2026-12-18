import json,math,numpy as np
from scipy.optimize import minimize_scalar,minimize
from pathlib import Path
edges=np.linspace(0,3,31); mass0=1864.84;scal=30/38

def integrate(tau,a):
 def e(r):return np.exp(-edges[:-1]*r)*(-np.expm1(-np.diff(edges)*r))/r
 v=e(1/tau)
 if a>0:v-=e(1/tau+1/a)
 return v

def model(tau,a,Y,V,mask):
 f=integrate(tau,a)[mask];y=Y[mask];w=1/V[mask];den=np.dot(w*f,f)
 amp=max(0,np.dot(w*f,y)/den) if den>0 else 0
 return float(np.sum(w*(y-amp*f)**2)),float(amp)

def fits(rows):
 out=[]
 for lo,hi in [(1,10),(10,20),(20,40),(40,np.inf),(1,np.inf)]:
  x=rows[(rows[:,2]>=lo)&(rows[:,2]<hi)&(rows[:,6]<20)&(rows[:,5]>=0)&(rows[:,5]<=3)];m=abs(x[:,0]-mass0)
  H=np.histogram(x[m<=15,5],edges)[0];B=np.histogram(x[(m>=30)&(m<=49),5],edges)[0];Y=H-scal*B;V=H+scal**2*B;mask=V>0
  result=dict(gamma_low=lo,gamma_high=hi if np.isfinite(hi) else None,signal_counts=H.tolist(),side_counts=B.tolist(),net=float(sum(Y)),nonempty_bins=int(sum(mask)))
  if sum(mask)<5 or sum(Y)<25:
   result['status']='insufficient';out.append(result);continue
  q=minimize_scalar(lambda t:model(math.exp(t),0,Y,V,mask)[0],bounds=(math.log(.02),math.log(4)),method='bounded');tau=math.exp(q.x);chi,amp=model(tau,0,Y,V,mask);result['exponential']=dict(tau_ps=tau,amplitude=amp,chi2=chi,ndf=int(sum(mask)-2))
  minima=[]
  for t0 in [.25,.5,.75,1.]:
   for a0 in [.01,.1,.4,1.]:
    z=minimize(lambda v:model(math.exp(v[0]),math.exp(v[1]),Y,V,mask)[0],np.log([t0,a0]),method='L-BFGS-B',bounds=[(math.log(.02),math.log(4)),(math.log(.001),math.log(4))]); minima.append(z)
  z=min(minima,key=lambda z:z.fun);tau,a=np.exp(z.x);chi,amp=model(tau,a,Y,V,mask);result['turnon']=dict(tau_ps=float(tau),a_ps=float(a),amplitude=amp,chi2=chi,ndf=int(sum(mask)-3),optimizer_success=bool(z.success),at_boundary=bool(tau<.0201 or tau>3.99 or a<.00101 or a>3.99))
  profile=[]
  for t in np.linspace(.25,1,16):
   for a in [0,.05,.1,.2,.4,.8]:
    q,amp=model(t,a,Y,V,mask);profile.append(dict(tau_ps=float(t),a_ps=a,chi2=q,amplitude=amp))
  result['profile']=profile;out.append(result)
 return out
result={name:fits(np.load(path)) for name,path in [('R13','lhcb400-first-local.npy'),('R14','lhcb400-holdout-local.npy')] if Path(path).exists()};result['time_edges_ps']=edges.tolist();result['notes']=['Uncalibrated shape diagnostic, sideband subtraction assumes flat background transfer.','Fit turn-on on same selected data: cannot be independent acceptance correction.','Poisson diagonal WLS is an approximation, no empirical anomaly or confidence intervals.'];print(json.dumps(result,indent=2))
