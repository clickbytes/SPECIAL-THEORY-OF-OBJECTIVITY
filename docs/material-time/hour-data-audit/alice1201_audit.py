import tarfile,io,hashlib,zlib,re,json,collections
import numpy as np
import uproot
from pathlib import Path
f=Path('alice-mc.tgz'); data=f.read_bytes(); assert zlib.adler32(data)==0x49beca01
PDG={310:(.497611,.13957039,.13957039),3122:(1.115683,.13957039,.938272088),-3122:(1.115683,.938272088,.13957039)} # negative, positive daughter masses
rows=[]; files=[]; schemas=collections.Counter(); counts=collections.Counter(); fingerprints=collections.Counter(); events=0
with tarfile.open(f) as t:
 for member in sorted(t.getmembers(),key=lambda m:m.name):
  if not re.fullmatch(r'alice-mc/eve_files/data/AliVSD_MasterClass_(?:[1-9]|1\d|20)\.root',member.name):continue
  blob=t.extractfile(member).read(); root=uproot.open(io.BytesIO(blob)); files.append(dict(name=member.name,sha256=hashlib.sha256(blob).hexdigest(),bytes=len(blob)))
  for ev in root.keys(recursive=False,cycle=False):
   directory=root[ev]; events+=1; schemas[','.join(sorted(directory.keys(cycle=False)))]+=1
   if 'RecV0s' not in directory: continue
   v=directory['RecV0s']; labels=v['V0/fPdg'].array(library='np'); counts.update(str(int(p)) for p in labels)
   vec=lambda n:np.array([[float(z.member('f'+axis)) for axis in 'XYZ'] for z in v['V0/'+n].array(library='np')]).reshape(-1,3)
   a,b,dec=map(vec,['fPNeg','fPPos','fVCa']); pv=np.array([np.nan,np.nan]); support=0
   if 'RecTracks' in directory:
    tr=directory['RecTracks']; xy=np.column_stack([tr['R/fV/fV.f'+axis].array(library='np') for axis in 'XY']); xy=xy[np.linalg.norm(xy,axis=1)<.5]; support=len(xy)
    if support>=3:pv=np.median(xy,axis=0)
   for pdg,an,bp,d in zip(labels,a,b,dec):
    fp=hashlib.sha256(np.r_[float(pdg),an,bp,d].tobytes()).hexdigest(); fingerprints[fp]+=1
    if int(pdg) not in PDG or not np.isfinite(np.r_[an,bp,d]).all():continue
    mass,ma,mb=PDG[int(pdg)]; p=an+bp; pt=np.linalg.norm(p[:2]); pp=np.linalg.norm(p)
    if pt<=0 or pp<=0:continue
    E=lambda q,m:np.sqrt(q@q+m*m)
    inv=np.sqrt(max(0,(E(an,ma)+E(bp,mb))**2-pp**2)); gamma=np.sqrt(1+(pp/mass)**2); beta=pp/(mass*gamma)
    l0=d[:2]@p[:2]/pt; l1=(d[:2]-pv)@p[:2]/pt
    # t_lab=projected transverse L/(beta*c*pt/p); time in ps, c = .0299792458 cm/ps.
    t0=l0*pp/(pt*beta*.0299792458); t1=l1*pp/(pt*beta*.0299792458)
    rows.append([int(pdg),pp,pt,inv,mass,gamma,l0,l1,t0,t1,t0/gamma,t1/gamma,support])
arr=np.array(rows); summaries=[]
for pdg,(mass,_,__) in PDG.items():
 for subset in ['all','p<1.5','p>=1.5']:
  sel=(arr[:,0]==pdg)
  if subset!='all':sel &= arr[:,1]<1.5 if subset=='p<1.5' else arr[:,1]>=1.5
  a=arr[sel]; metrics={}
  for name,k in [('p_GeV',1),('gamma_SR',5),('mass_GeV',3),('l_beam_cm',6),('l_track_median_cm',7),('lab_time_beam_ps',8),('lab_time_track_median_ps',9),('SR_corrected_beam_ps',10),('SR_corrected_track_median_ps',11)]:
   y=a[:,k]; y=y[np.isfinite(y)]; metrics[name]=dict(n=len(y),q10_median_q90=np.quantile(y,[.1,.5,.9]).tolist() if len(y) else None)
  summaries.append(dict(pdg=pdg,subset=subset,n=len(a),mass_within_20MeV=int(np.sum(abs(a[:,3]-mass)<.02)),negative_beam_projection=int(np.sum(a[:,6]<0)),negative_track_median_projection=int(np.sum(a[:,7]<0)),metrics=metrics))
print(json.dumps(dict(archive_sha256=hashlib.sha256(data).hexdigest(),files=files,events=events,schemas=schemas,labels=counts,unique_fingerprints=len(fingerprints),repeated_fingerprints=sum(v-1 for v in fingerprints.values()),summaries=summaries,notes=['Selected educational records, labels not independently validated; no unbiased lifetime estimate or physical test.','Beamline and track-start median are approximate proxies for a missing event production vertex.','Only transverse projection avoids arbitrary longitudinal origin; velocity from SR energy-momentum relation.']),indent=2))
