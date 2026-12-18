import json,math,numpy as np
from scipy.special import ndtr,expit
from scipy.optimize import minimize
from numpy.polynomial.legendre import leggauss
m_edges=np.linspace(1815,1915,51);t_edges=np.linspace(0,3,31);n_m=50;n_t=30
mc=(m_edges[:-1]+m_edges[1:])/2;x=(mc-m_edges[0])/(m_edges[-1]-m_edges[0]);left=(1-x);left/=left.sum();right=x/x.sum();bounds_mass=[(1850,1880),(2,20),(0,1e6),(0,1e6),(0,1e6)]

def massshape(mu,sig):
 f=np.diff(ndtr((m_edges-mu)/sig));return f/f.sum()

def poisson(y,lam):
 lam=np.maximum(lam,1e-12);return float(np.sum(lam-y*np.log(lam)))
def dev(y,lam):
 lam=np.maximum(lam,1e-12);s=lam-y;mask=y>0;s[mask]+=y[mask]*np.log(y[mask]/lam[mask]);return 2*float(s.sum())
def choose(a,lo=1,hi=np.inf):return a[(a[:,2]>=lo)&(a[:,2]<hi)&(a[:,6]<20)&(a[:,5]>=0)&(a[:,5]<=3)&(a[:,0]>=1815)&(a[:,0]<=1915)]
# exact exponential bin integrals, analytic for hard threshold and exponential turn-on; fixed quadrature logistic
nodes,w=leggauss(16);ts=(t_edges[:-1,None]+t_edges[1:,None])/2+np.diff(t_edges)[:,None]*nodes/2;ws=np.diff(t_edges)[:,None]*w/2

def expbin(rate,lo=t_edges[:-1],hi=t_edges[1:]):return np.exp(-lo*rate)*(-np.expm1(-(hi-lo)*rate))/rate

def tshape(model,z):
 tau=math.exp(z[0]);r=1/tau
 if model=='exp':y=expbin(r)
 elif model=='turnon':y=expbin(r)-expbin(r+1/math.exp(z[1]))
 elif model=='hard':y=expbin(r,np.minimum(t_edges[1:],np.maximum(t_edges[:-1],z[1])),t_edges[1:])
 else:y=np.sum(ws*np.exp(-ts*r)*expit((ts-z[1])/math.exp(z[2])),axis=1)
 return y/y.sum()

def fit_model(Y,F,model,fix_tau=None,init=None):
 n=Y.sum(); num={'exp':1,'turnon':2,'hard':2,'soft':3}[model];pb=[(math.log(.05),math.log(3))]+({'exp':[],'turnon':[(math.log(.001),math.log(4))],'hard':[(0,.5)],'soft':[(0,.5),(math.log(.005),math.log(.2))]}[model]);
 if fix_tau is not None:pb[0]=(math.log(fix_tau),math.log(fix_tau))
 # amplitudes expressed as fractions of observed N, scale bg bins independently by row counts.
 bgscale=np.maximum(Y.sum(axis=1),1);sigscale=max(n,1)
 def predict(v):
  f=tshape(model,v[:num]);A=v[num]*sigscale;u=v[num+1:num+1+n_t]*bgscale;w=v[num+1+n_t:]*bgscale;return A*f[:,None]*F[None,:]+u[:,None]*left+w[:,None]*right
 def fun(v):
  lm=np.maximum(predict(v),1e-12);res=1-Y/lm;f=tshape(model,v[:num]);A=v[num]*sigscale;grad=[]
  for j in range(num):
   step=1e-5;up=v[:num].copy();dn=up.copy();up[j]+=step;dn[j]-=step;df=(tshape(model,up)-tshape(model,dn))/(2*step);grad.append(A*np.sum(res*df[:,None]*F))
  grad.append(sigscale*np.sum(res*f[:,None]*F));grad.extend(bgscale*np.sum(res*left,axis=1));grad.extend(bgscale*np.sum(res*right,axis=1));return poisson(Y,lm),np.array(grad)
 starts=[]
 if init is not None:starts=[init.copy()]
 else:
  for t0 in [.3,.5,.9]:
   for a in ([0] if model=='exp' else [.06,.2,.4]):
    z=[math.log(t0)]+({'exp':[],'turnon':[math.log(max(a,.001))],'hard':[a],'soft':[a,math.log(.03)]}[model]);starts.append(np.r_[z,.5,np.full(n_t,.25),np.full(n_t,.25)])
 mins=[]
 for v in starts:
  if fix_tau is not None:v[0]=math.log(fix_tau)
  z=minimize(fun,v,jac=True,bounds=pb+[(0,2)]+[(0,4)]*(2*n_t),method='L-BFGS-B',options={'maxiter':1200,'ftol':1e-10,'gtol':1e-5});mins.append(z)
 z=min(mins,key=lambda z:z.fun); pred=predict(z.x); k=num+1+2*n_t-(1 if fix_tau else 0);res=dict(model=model,tau_ps=float(math.exp(z.x[0])),signal=float(z.x[num]*sigscale),nll=float(z.fun),deviance=dev(Y,pred),aic=float(2*z.fun+2*k),success=bool(z.success),message=str(z.message),fitted_signal_by_time=(z.x[num]*sigscale*tshape(model,z.x[:num])).tolist())
 if model=='turnon':res['a_ps']=float(math.exp(z.x[1]))
 if model in ['hard','soft']:res['threshold_ps']=float(z.x[1])
 if model=='soft':res['width_ps']=float(math.exp(z.x[2]))
 return res,z.x
if __name__=="__main__":
    first=choose(np.load('lhcb400-first-local.npy'));h=np.histogram(first[:,0],m_edges)[0]
    fit=minimize(lambda v:poisson(h,v[2]*massshape(v[0],v[1])+v[3]*left+v[4]*right),[1865,7,len(first)*.5,len(first)*.25,len(first)*.25],method='L-BFGS-B',bounds=bounds_mass,options={'maxiter':3000,'ftol':1e-12});mu,sig=fit.x[:2]
    hold=np.load('lhcb400-holdout-local.npy');allres=[]
    for lo,hi in [(1,np.inf),(10,20),(20,40),(40,np.inf)]:
     dat=choose(hold,lo,hi);Y=np.histogram2d(dat[:,5],dat[:,0],bins=[t_edges,m_edges])[0];F=massshape(mu,sig);d=dict(gamma_lo=lo,gamma_hi=hi if np.isfinite(hi) else None,n=int(Y.sum()),models=[])
     for model in ['exp','turnon','hard','soft']:
      result,v=fit_model(Y,F,model);profile=[]
      for tau in [.30,.35,.40,.4103,.45,.50,.60,.70,.80,.90,1.]:
       p,_=fit_model(Y,F,model,fix_tau=tau,init=v);profile.append(dict(tau_ps=tau,nll=p['nll'],deviance=p['deviance'],success=p['success']))
      result['profile']=profile;d['models'].append(result)
     if lo==1:
      d['mass_shape_sensitivity']=[]
      for mu2,sig2 in [(mu-1,sig),(mu+1,sig),(mu,.9*sig),(mu,1.1*sig)]:
       for model in ['exp','soft']:
        r,v=fit_model(Y,massshape(mu2,sig2),model);d['mass_shape_sensitivity'].append(dict(mu=float(mu2),sigma=float(sig2),result=r))
     allres.append(d)
    print(json.dumps(dict(training_mass=dict(mu=float(mu),sigma=float(sig),fit_success=bool(fit.success),n=len(first),nll=float(fit.fun)),holdout=allres,notes=['Poisson mixture of selected display candidates, not an acceptance calibration.','Same data used to choose retrospective model family; no physical significance.','Training mass shape fixed, background time-bin-specific linear shape; mass shape variation not known.','Empty bins included in Poisson likelihood; no event provenance to prove independent candidates.']),indent=2))
