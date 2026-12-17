"""Educational CERN D0 sample schema and selection audit; not a dilation test."""
import argparse, json, hashlib, zlib
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
import uproot

URL='https://opendata.cern.ch/record/lhcb-401/files/MasterclassData.root'
META='https://opendata.cern.ch/api/records/lhcb-401'
REF_PS=.4103
NAMES=('D0_MINIPCHI2','D0_PT','D0_MM','D0_TAU')

def mean_trunc(tau,W):
    z=W/tau
    return tau-W*np.exp(-z)/(-np.expm1(-z))

def deriv(tau,W):
    z=W/tau
    return 1-z*z*np.exp(-z)/(-np.expm1(-z))**2

def estimate(x_s,x_b,lo,hi):
    # Equal signal and combined sideband widths; conditional sideband transfer.
    S=len(x_s); B=len(x_b); net=S-B
    if net<=0: return dict(n_signal_window=S,n_sideband=B,net=net,valid=False)
    mu=float((x_s.sum()-x_b.sum())/net)
    W=hi-lo
    if not lo<mu<lo+W/2: return dict(n_signal_window=S,n_sideband=B,net=net,valid=False,mean_ps=mu)
    tau=float(brentq(lambda t:mean_trunc(t,W)-(mu-lo),1e-8,1e6))
    vmu=float((((x_s-mu)**2).sum()+((x_b-mu)**2).sum())/net**2)
    se=np.sqrt(vmu)/deriv(tau,W)
    return dict(n_signal_window=S,n_sideband=B,net=net,nominal_purity=net/S,mean_ps=mu,
                valid=True,tau_ps=tau,nominal_se_ps=float(se),delta_ref_fraction=float(tau/REF_PS-1))

def main():
    arg=argparse.ArgumentParser()
    arg.add_argument('--file',type=Path,default=Path('MasterclassData.root'))
    a=arg.parse_args(); b=a.file.read_bytes()
    assert len(b)==1289541 and zlib.adler32(b)==0x2ebf133a,'Data checksum/size'
    f=uproot.open(a.file)
    cycles={}
    for k in f.keys():
        tree=f[k]
        filled={}
        for name in tree.keys():
            br=tree[name]
            if br.num_baskets:
                array=br.array(library='np')
                filled[name]=dict(entries=len(array),finite=int(np.isfinite(array).sum()),baskets=br.num_baskets,
                                  sha256=hashlib.sha256(array.tobytes()).hexdigest(),min=float(array.min()),max=float(array.max()))
        cycles[k]=dict(entries=tree.num_entries,named_branches=len(tree.keys()),populated=filled)
    assert cycles['DecayTree;1']['populated']==cycles['DecayTree;3']['populated']
    assert set(cycles['DecayTree;3']['populated'])==set(NAMES)
    tree=f['DecayTree;3']
    ip,pt,mass,time=[tree[n].array(library='np').astype(float) for n in NAMES]
    pt/=1000; time*=1000
    dmass=np.abs(mass-1864.84)
    rows=[]
    for p0,p1 in [(2.5,20),(2.5,5),(5,10),(10,20)]:
        for icut in [5,20,100,None]:
            for lo,hi in [(.2,5),(.3,5)]:
                selected=(pt>=p0)&(pt<p1)&(time>=lo)&(time<hi)&(ip>=0)
                if icut is not None: selected &= ip<icut
                xs=time[selected&(dmass<20)]
                for slo,shi in [(40,60),(60,80)]:
                    xb=time[selected&(dmass>=slo)&(dmass<shi)]
                    r=estimate(xs,xb,lo,hi)
                    rows.append(dict(pt_GeV=[p0,p1],IPCHI2_max=icut,proper_time_window_ps=[lo,hi],abs_mass_sideband_MeV=[slo,shi],**r))
    output=dict(doi='10.7483/OPENDATA.LHCb.E7EJ.JUWR',metadata=META,file_url=URL,bytes=len(b),
                sha256=hashlib.sha256(b).hexdigest(),adler32=f'{zlib.adler32(b):08x}',uproot=uproot.__version__,
                metadata_entry_count=53948,cycles=cycles,negative_times=int((time<0).sum()),
                sentinel_minus100_ns=int((time==-100000).sum()),analysis_entries=len(time),rows=rows)
    print(json.dumps(output,indent=2,allow_nan=False))
    assert len(rows)==64 and all(r['valid'] for r in rows if r['pt_GeV']==[2.5,20])
if __name__=='__main__': main()
