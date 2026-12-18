import json, hashlib, collections, pathlib, zlib, math, sys
import numpy as np
import scipy.optimize
import lhcb400_reader  # registers independent legacy layout reader
import uproot
meta=json.load(open('lhcb-400-meta.json'))['metadata']['files'];ordered=sorted(meta,key=lambda x:int(x['key'].split('_')[-1].split('.')[0]));sel=[f for j,f in enumerate(ordered) if j%5!=0] if '--holdout' in sys.argv else ordered[::5]; rows=[];fps=collections.Counter();labels=collections.Counter(); files=[]; evn=0; invalid=collections.Counter(); counts=collections.Counter(); daughter_check=[];geometry=[]
for src in sel:
 f=pathlib.Path('lhcb400')/src['key'];info=dict(name=src['key'],portal_bytes=src['size'],portal_checksum=src['checksum'])
 if not f.exists():files.append(dict(**info,status='missing'));continue
 raw=f.read_bytes();sha=hashlib.sha256(raw).hexdigest();check=hex(zlib.adler32(raw))[2:].zfill(8)
 if len(raw)!=src['size'] or check!=src['checksum'].split(':')[1]:files.append(dict(**info,status='checksum_failure'));continue
 try:
  with uproot.open(f) as r:events=r['MCEvent/event'].array(library='np')
 except Exception as e:files.append(dict(**info,status='parse_failure',error=str(e)[:200]));continue
 files.append(dict(**info,status='ok',sha256=sha,events=len(events)));evn+=len(events)
 for e in events:
  tracks=[a.all_members for a in e];ids=[str(a['particleId']) for a in tracks];labels.update(ids)
  for i,(tag,a) in enumerate(zip(ids,tracks)):
   if tag.lower() not in ('d0','d0bar','anti-d0','d~0'):continue
   counts[tag]+=1;p=np.array([a['px'],a['py'],a['pz']]);E=a['E'];m=a['mass'];pv=np.array([a['pvx'],a['pvy'],a['pvz']]);pts=a['track'].member('xyz').astype(float)
   if pts.shape!=(2,3) or not np.isfinite(np.r_[p,E,m,pv,pts.ravel()]).all() or m<=0:invalid['geometry_or_mass']+=1;continue
   pp=np.linalg.norm(p); beta=pp/E;gamma=E/m
   if not 0<beta<1 or gamma<1:invalid['kinematic']+=1;continue
   dd=pts[1]-pv; L=dd@p/pp;norm=np.linalg.norm(dd); tau=L*m/(pp*.299792458);lab=L/(beta*.299792458);cos=L/norm if norm else np.nan
   closure=(E*E-pp*pp-m*m)/(m*m);pv_err=np.linalg.norm(pts[0]-pv)
   geometry.append([pv_err,cos,closure,norm-L,lab-tau*gamma]); fp=hashlib.sha256(np.r_[p,E,m,pv,pts.ravel(),a['ipchi2']].tobytes()).hexdigest();fps[fp]+=1
   rows.append([m,pp,gamma,L,lab,tau,a['ipchi2'],a['ip'],beta,np.linalg.norm(p[:2])])
   if i+2<len(tracks):
    ds=tracks[i+1:i+3];dt=ids[i+1:i+3]; dspts=[d['track'].member('xyz') for d in ds]
    if sorted(x[:2] for x in dt)==sorted(['K-','pi']) or sorted(x[:2] for x in dt)==sorted(['K+','pi']):
     if all(len(x)>0 for x in dspts) and max(abs(x[0][2]-pts[1][2]) for x in dspts)<.001:
      ps=np.array([[d[k] for k in ('px','py','pz')] for d in ds]);es=sum(d['E'] for d in ds);daughter_check.append([np.linalg.norm(ps.sum(axis=0)-p),es-E,max(np.linalg.norm(d[0]-pts[1]) for d in dspts)])
a=np.array(rows).reshape(-1,10);
if '--save-local-rows' in sys.argv:np.save('lhcb400-holdout-local.npy' if '--holdout' in sys.argv else 'lhcb400-first-local.npy',a)
g=np.array(geometry).reshape(-1,5);ds=np.array(daughter_check).reshape(-1,3)
def quant(v):
 v=v[np.isfinite(v)];return np.quantile(v,[0,.1,.5,.9,1]).tolist() if len(v) else None
summary={k:quant(a[:,i]) for i,k in enumerate(['mass_MeV','p_MeV','gamma_SR','L_mm','lab_ps','corrected_ps','ipchi2','ip_mm','beta_SR','pT_MeV'])}
geom={k:quant(g[:,i]) for i,k in enumerate(['PV_start_difference_mm','pointing_cosine','relative_dispersion_closure','norm_minus_projected_mm','lab_minus_gamma_tau_ps'])}
daught={k:quant(ds[:,i]) for i,k in enumerate(['p_vector_closure_MeV','energy_closure_MeV','daughter_start_max_offset_mm'])}
# For a truncated exponential on [0,T], mean= tau - T/expm1(T/tau), solve only for valid interior.
T=3.; mass0=1864.84; scal=30/38
mom=lambda t:t-T/np.expm1(T/t) if T/t<700 else t
fits=[]
for low,high in [(1,10),(10,20),(20,40),(40,float('inf')),(1,float('inf'))]:
 for icut in [5,20,100,float('inf')]:
  cut=(a[:,2]>=low)&(a[:,2]<high)&(a[:,6]<icut)&(a[:,5]>=0)&(a[:,5]<=3); b=a[cut];mass=np.abs(b[:,0]-mass0);signal=mass<=15;side=(mass>=30)&(mass<=49);weights=signal.astype(float)-scal*side.astype(float);net=weights.sum();avg=(weights@b[:,5])/net if net>0 else None;estimate=err=None
  if net>25 and 0<avg<1.5:
   estimate=scipy.optimize.brentq(lambda t:mom(t)-avg,1e-8,1e5);var=np.sum(weights**2*(b[:,5]-avg)**2)/net**2;h=estimate*1e-5;der=(mom(estimate+h)-mom(estimate-h))/(2*h);err=float(np.sqrt(var)/der)
  fits.append(dict(gamma_min=low,gamma_max=high if np.isfinite(high) else None,ipchi2_max=icut if np.isfinite(icut) else None,selected=len(b),signal=int(signal.sum()),sidebands=int(side.sum()),net=float(net),mean_proxy_ps=float(avg) if avg is not None else None,conditional_lifetime_ps=estimate,naive_se_ps=err))
print(json.dumps(dict(files=files,events=evn,track_labels=labels,D0_labels=counts,invalid=invalid,valid_candidates=len(a),unique_fingerprints=len(fps),repeated_fingerprints=sum(v-1 for v in fps.values()),negative_flight=int(np.sum(a[:,3]<0)),mass_within_15MeV=int(np.sum(abs(a[:,0]-mass0)<=15)),summary=summary,geometry=geom,daughter_check_count=len(ds),daughter_check=daught,selected_fits=fits,notes=['Educational label and geometry, not raw detector hits or unbiased events.','Velocity and energy consistency inferred using SR, no direct TOF.','Selection/acceptance unknown, no empirical hypothesis test or independence claim.']),indent=2))
