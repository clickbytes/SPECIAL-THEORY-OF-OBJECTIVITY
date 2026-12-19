"""Bloch integrals for three stipulated periodic fermion graph families."""
import hashlib
import json
from pathlib import Path
import platform

import numpy as np
import scipy

HERE = Path(__file__).parent
BETAS = [0,.25,.5,1,2,4,8,16,32,64,128]
FAMILIES = ['extended','compact_axis','block_ring']
RESOLUTIONS = {'extended':[96,192,384,768,1536],
               'compact_axis':[128,256,512,1024,2048,4096],
               'block_ring':[128,256,512,1024,2048,4096]}
TOL = 1e-6


def periodic_grid(n, shift=0):
    return 2*np.pi*(np.arange(n)+shift)/n


def honeycomb_singular_values(nx, ny, shiftx=0, shifty=0):
    x = np.exp(-1j*periodic_grid(nx,shiftx))
    y = np.exp(-1j*periodic_grid(ny,shifty))
    return np.abs(1 + x[:,None] + y[None,:]).ravel()


def block_singular_values(nmom, shift=0):
    matrices = np.zeros((nmom,9,9),dtype=complex)
    for i in range(9):
        for s in [0,1,3]:
            matrices[:,i,(i+s)%9] = 1
    matrices[:,0,0] = np.exp(1j*periodic_grid(nmom,shift))
    return np.linalg.svd(matrices,compute_uv=False).ravel()


def spectrum(family, resolution, shift):
    if family=='extended':
        return honeycomb_singular_values(resolution,resolution,shift,shift)
    if family=='compact_axis':
        return honeycomb_singular_values(3,resolution,0,shift)
    if family=='block_ring':
        return block_singular_values(resolution,shift)
    raise ValueError(family)


def log_density(singular,beta):
    x=beta*singular/2
    return float(np.mean(np.logaddexp(x,-x)))


def observables(singular):
    e0=-float(np.mean(singular))/2
    return dict(mean_singular_value=-2*e0,ground_energy_per_vertex=e0,
                beta_rows=[dict(beta=b,logZ_per_vertex=log_density(singular,b),
                                free_energy_per_vertex=(-log_density(singular,b)/b if b>0 else None))
                           for b in BETAS])


def validate_finite():
    old = json.loads((HERE/'fermion-geometry-results.json').read_text())
    rows=[]
    for row in old['cubic_fixtures']:
        name=row['name']
        if name not in FAMILIES:
            continue
        n=row['n']; l=round(np.sqrt(n/2))
        if name=='extended':
            singular=honeycomb_singular_values(l,l)
        elif name=='compact_axis':
            singular=honeycomb_singular_values(3,l*l//3)
        else:
            singular=block_singular_values(n//18)
        energies=np.sort(np.concatenate((-singular,singular)))
        assert len(energies)==n
        spectrum_error=float(np.max(np.abs(energies-np.sort(-np.array(row['adjacency_spectrum'])))))
        log_error=max(abs(n*log_density(singular,r['beta'])-r['logZ_GC']) for r in row['matter']['rows'])
        ground_error=abs(float(np.sum(energies[:n//2]))-row['matter']['ground_energy_half_filling'])
        assert max(spectrum_error,log_error,ground_error)<=1e-8
        rows.append(dict(family=name,n=n,spectrum_error=spectrum_error,logZ_error=log_error,
                         ground_energy_error=ground_error))
    return rows


def estimate_family(family):
    results=[]
    last_spectra={}
    for m in RESOLUTIONS[family]:
        row={'resolution':m}
        for shift in [0,.5]:
            s=spectrum(family,m,shift)
            row['unshifted' if shift==0 else 'midpoint']=observables(s)
            if m==RESOLUTIONS[family][-1] and shift==0:
                last_spectra[family]=s
        results.append(row)
    final=results[-1]['unshifted']
    prev=results[-2]['unshifted']
    mid=results[-1]['midpoint']
    def errors(x,y,z):
        step=abs(x-y); shift=abs(x-z)
        return dict(step_difference=step,shift_difference=shift,pass_gate=max(step,shift)<=TOL)
    ground=errors(final['ground_energy_per_vertex'],prev['ground_energy_per_vertex'],mid['ground_energy_per_vertex'])
    convergence=[]
    for a,b,c in zip(final['beta_rows'],prev['beta_rows'],mid['beta_rows']):
        convergence.append(dict(beta=a['beta'],**errors(a['logZ_per_vertex'],b['logZ_per_vertex'],c['logZ_per_vertex'])))
    return dict(grids=results,convergence=convergence,ground_convergence=ground),last_spectra[family]


def resolved(value,valid):
    if not valid or abs(value)<=TOL:
        return 'unresolved'
    return 'competitor' if value>0 else 'extended'


def crossover(ext,competitor,lo,hi):
    def diff(beta):
        return log_density(competitor,beta)-log_density(ext,beta)
    left=diff(lo); right=diff(hi)
    assert left*right<0
    for step in range(1,41):
        if hi-lo<=1e-4:
            return dict(beta_interval=[lo,hi],delta_at_bounds=[left,right],steps=step-1,stop='width')
        mid=(lo+hi)/2; value=diff(mid)
        if abs(value)<=TOL:
            return dict(beta_interval=[lo,hi],delta_at_bounds=[left,right],steps=step,stop='diagnostic_resolution',
                        unresolved_midpoint=mid,delta_at_midpoint=value)
        if value*left>0:
            lo=mid; left=value
        else:
            hi=mid; right=value
    return dict(beta_interval=[lo,hi],delta_at_bounds=[left,right],steps=40,stop='iteration_cap')


def run():
    finite=validate_finite()
    families={}; singular={}
    for family in FAMILIES:
        families[family],singular[family]=estimate_family(family)
    ext=families['extended']; ext_last=ext['grids'][-1]['unshifted']
    comparisons={}
    for name in FAMILIES[1:]:
        alt=families[name]; alt_last=alt['grids'][-1]['unshifted']
        delta=[]
        for a,b,c,d in zip(alt_last['beta_rows'],ext_last['beta_rows'],alt['convergence'],ext['convergence']):
            difference=a['logZ_per_vertex']-b['logZ_per_vertex']
            delta.append(dict(beta=a['beta'],delta_logZ_per_vertex=difference,
                              preference=resolved(difference,c['pass_gate'] and d['pass_gate'])))
        ground=alt_last['ground_energy_per_vertex']-ext_last['ground_energy_per_vertex']
        valid_ground=alt['ground_convergence']['pass_gate'] and ext['ground_convergence']['pass_gate']
        crossings=[]
        for a,b in zip(delta,delta[1:]):
            if a['beta']>0 and {a['preference'],b['preference']}=={'competitor','extended'}:
                crossings.append(crossover(singular['extended'],singular[name],a['beta'],b['beta']))
        comparisons[name]=dict(beta_rows=delta,delta_ground_energy_per_vertex=ground,
                               ground_preference=resolved(-ground,valid_ground),crossovers=crossings)
    return dict(schema=1,protocol_sha256=hashlib.sha256((HERE/'fermion-thermodynamic-protocol.md').read_bytes()).hexdigest(),
                finite_parent_sha256=hashlib.sha256((HERE/'fermion-geometry-results.json').read_bytes()).hexdigest(),
                versions=dict(python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__),
                finite_validation=finite,families=families,comparisons=comparisons)


if __name__=='__main__':
    print(json.dumps(run(),sort_keys=True,separators=(',',':'),allow_nan=False))
