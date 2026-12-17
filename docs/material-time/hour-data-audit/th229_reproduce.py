"""Numerical reproduction of Fig2f & Fig3; figure-source data, not raw events.
Huang et al., Nature 658 (2026), DOI 10.1038/s41586-026-11122-1.
Figshare record DOI 10.6084/m9.figshare.33386191.v1, CC BY 4.0 landing page.
"""
import argparse, csv, hashlib, io, json, zipfile
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares

FILES = {
    'fig2.zip': ('https://ndownloader.figshare.com/files/68503591','b0898e76f34a6f908954cab50fa432a1'),
    'fig3.zip': ('https://ndownloader.figshare.com/files/68503594','d688aa694bca79daa0d08c434915c4b3'),
}

def read_csv(archive, member):
    with zipfile.ZipFile(archive) as z:
        with z.open(member) as f:
            return list(csv.DictReader(io.TextIOWrapper(f, encoding='utf-8-sig')))

def column(rows, key): return np.array([float(r[key]) for r in rows])

def fit_decay(rows, lo, hi, weighted):
    t, y, s = [column(rows,k) for k in ('time_s','count_rate_cps','error_bar_cps')]
    m = (t>=lo)&(t<=hi)
    t,y,s = t[m], y[m], s[m]
    sig = s if weighted else np.ones_like(s)
    def predict(p): return p[0]*np.exp(-t/p[1])+p[2]
    def jac(p):
        ex=np.exp(-t/p[1])
        return np.stack([ex, p[0]*ex*t/p[1]**2, np.ones_like(t)],axis=1)/sig[:,None]
    res=least_squares(lambda p:(predict(p)-y)/sig, [680.,630.,25.],
                      jac=jac,bounds=([0.,1.,0.],[np.inf,1e5,np.inf]),xtol=1e-12,gtol=1e-10,ftol=1e-12)
    p=res.x
    raw=y-predict(p)
    rss=float(raw@raw)
    J=jac(p)
    bread=np.linalg.inv(J.T@J)
    e=raw/sig
    # Conditional iid: weighted assumes provided sigmas absolute, OLS fits common variance.
    iid=np.sqrt(np.diag(bread*(1. if weighted else rss/(len(t)-3))))
    scores=J*e[:,None]
    meat=scores.T@scores
    hac={}
    for lag in (10,30,100):
        M=meat.copy()
        for k in range(1,lag+1):
            X=scores[k:].T@scores[:-k]
            M+=(1-k/(lag+1))*(X+X.T)
        hac[str(lag)]=float(np.sqrt(max(0,(bread@M@bread)[1,1])))
    return dict(n=len(t), window_s=[lo,hi],weighted=weighted,A_cps=float(p[0]),tau_s=float(p[1]),B_cps=float(p[2]),
                iid_tau_se_s=float(iid[1]),HAC_tau_se_s=hac,rms_cps=float(np.sqrt(rss/len(t))),
                reduced_weighted_chi2=float((e@e)/(len(t)-3)) if weighted else None,
                residual_lag1=float(np.corrcoef(raw[:-1],raw[1:])[0,1]),success=bool(res.success))

def allan_fit(rows):
    x=np.log(column(rows,'tau_s'))
    y=np.log(column(rows,'allan_deviation'))
    sig=(np.log(column(rows,'errorbar_upper'))-np.log(column(rows,'errorbar_lower')))/2
    w=1/sig**2
    def fixed(mask): return float(np.exp(np.average((y+.5*x)[mask],weights=w[mask])))
    allmask=np.ones(len(x),dtype=bool)
    marker=np.array([r['plot_point'].lower()=='true' for r in rows])
    coef=np.linalg.lstsq(np.stack([np.ones_like(x),x],1)/sig[:,None],y/sig,rcond=None)[0]
    return dict(n=len(x),n_markers=int(marker.sum()),span_s=[float(np.exp(x.min())),float(np.exp(x.max()))],
                amplitude_all=float(fixed(allmask)),amplitude_markers=float(fixed(marker)),
                free_exponent=float(coef[1]),free_amplitude=float(np.exp(coef[0])))

def main():
    arg=argparse.ArgumentParser()
    arg.add_argument('--data-dir',type=Path,default=Path('.'))
    a=arg.parse_args()
    provenance={}
    for filename,(url,md5) in FILES.items():
        raw=(a.data_dir/filename).read_bytes()
        assert hashlib.md5(raw).hexdigest()==md5,filename
        provenance[filename]=dict(url=url,md5=md5,sha256=hashlib.sha256(raw).hexdigest())
    decay=read_csv(a.data_dir/'fig2.zip','Fig2/data/panel_f/decay.csv')
    source=read_csv(a.data_dir/'fig2.zip','Fig2/data/panel_f/fit_parameters.csv')
    expected={x['parameter']:float(x['value']) for x in source}
    fits=[fit_decay(decay,lo,hi,w) for lo,hi in [(0,3000),(0,1500),(0,2250),(300,3000),(600,3000)] for w in [False,True]]
    src=read_csv(a.data_dir/'fig3.zip','Fig3/results/fit_parameters.csv')
    expected_a={r['dataset_id']:float(r['amplitude_A']) for r in src}
    frequency={}
    for key in expected_a:
        rows=read_csv(a.data_dir/'fig3.zip',f'Fig3/data/fig3_{key}.csv')
        ans=allan_fit(rows); ans['source_amplitude']=expected_a[key]
        ans['fractional_difference']=ans['amplitude_all']/expected_a[key]-1
        frequency[key]=ans
    out=dict(figure_source='10.6084/m9.figshare.33386191.v1',provenance=provenance,source_decay_fit=expected,
             decay=fits,allan=frequency)
    print(json.dumps(out,indent=2,allow_nan=False))
    assert abs(fits[0]['tau_s']/expected['tau_s']-1)<.01
    assert all(abs(ans['fractional_difference'])<1e-10 for ans in frequency.values())
    assert all(r['success'] for r in fits)

if __name__=='__main__': main()
