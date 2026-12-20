"""C1. Static normalized diffusion, lazy walk and time-aligned wave references."""
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import eigsh, expm_multiply
from handoff import run


def fixtures():
    yield 'path', 13, [(i,i+1) for i in range(12)]
    yield 'cycle', 16, [(i,(i+1)%16) for i in range(16)]
    yield 'grid', 20, [(i,i+step) for i in range(20) for step in (1,5)
                       if i+step<20 and (step==5 or i%5!=4)]
    yield 'branched', 15, [((i-1)//2,i) for i in range(1,15)]


def clock(values, coeff):
    # Reference returns. Candidate times exactly hit integer walk steps.
    times = np.array([2,4,6,8])
    def returns(process,t):
        z = np.outer(t,values)
        if process=='walk':
            f = (1-values/2)**np.asarray(t,dtype=int)[:,None]
        elif process=='heat':
            f = np.exp(-z)
        else:
            f = np.cos(np.outer(t,np.sqrt(values)))
        return f@coeff**2
    processes = ['heat','walk','wave']
    factors = [.5,1,1.5,2]
    targets = {p:returns(p,1.5*times) for p in processes}
    losses = [np.linalg.norm(returns('heat',t*times)-targets['heat']) for t in factors]
    factor = factors[np.argmin(losses)]
    matched = {p:float(np.linalg.norm(returns(p,factor*times)-targets[p])) for p in processes}
    wrong = np.linalg.norm(returns('wave',factor*times)-returns('wave',.5*times))
    assert factor==1.5 and sorted(losses)[1]>1e-4 and max(matched.values())<1e-12 and wrong>.05
    return dict(training_errors=losses,factor=factor,matched_l2=matched,
                incompatible_wave_l2=float(wrong))


def control(name,n,edges):
    i,j = np.array(edges).T
    a = sparse.csr_matrix((np.ones(len(i)),(i,j)),shape=(n,n))
    a = a+a.T
    weights = np.sqrt(np.asarray(a.sum(axis=1)).ravel())
    d = sparse.diags(1/weights)
    lap = sparse.eye(n)-d@a@d
    vals,v = np.linalg.eigh(lap.toarray())
    vals = np.clip(vals,0,2)
    vals[0] = 0
    source = np.eye(n)[0]
    coeff = v.T@source
    ev,u = eigsh(lap,k=2,which='SA',v0=np.linspace(.1,1,n)**2,tol=1e-13)
    family = np.isclose(vals,vals[1],atol=1e-10,rtol=0)
    proj = v[:,family]
    error = np.linalg.norm(u[:,1]-proj@(proj.T@u[:,1]))
    residual = np.linalg.norm(lap@u[:,1]-ev[1]*u[:,1])
    assert abs(ev[1]-vals[1])<1e-11 and error<1e-9 and residual<1e-11
    walk = source.copy()
    rows = []
    for t in range(1,9):
        walk -= .5*(lap@walk)
        heat = expm_multiply(-t*lap,source)
        if t in (1,2,4,8):
            row = dict(t=t,walk_error=np.linalg.norm(walk-v@((1-vals/2)**t*coeff)),
                       heat_error=np.linalg.norm(heat-v@(np.exp(-t*vals)*coeff)),
                       walk_mass_error=abs(weights@walk/weights[0]-1),
                       heat_mass_error=abs(weights@heat/weights[0]-1))
            assert max(value for k,value in row.items() if k!='t')<1e-11
            rows.append(row)
    waves = []
    for kappa in (.5,1.,2.):
        for dt in (.125,.0625):
            x = source.copy()
            velocity = np.zeros(n)
            force = -kappa*(lap@x)
            e0 = -force@x
            mass,energy,field = 0,0,0
            for step in range(1,int(8/dt)+1):
                velocity += .5*dt*force
                x += dt*velocity
                force = -kappa*(lap@x)
                velocity += .5*dt*force
                energy = max(energy,abs((velocity@velocity-x@force)/e0-1))
                mass = max(mass,abs(weights@x/weights[0]-1))
                ref = v@(np.cos(np.sqrt(kappa*vals)*step*dt)*coeff)
                field = max(field,np.linalg.norm(x-ref))
            assert field<.05 and mass<1e-10 and energy<.017
            waves.append(dict(kappa=kappa,dt=dt,max_field=field,max_mass=mass,max_energy=energy))
        assert waves[-2]['max_field']>3.5*waves[-1]['max_field']
    return dict(name=name,n=n,edges=edges,source=0,gap=vals[1],multiplicity=int(family.sum()),
                gap_residual=residual,slow_span_error=error,checks=rows,waves=waves,
                clock=clock(vals,coeff))


def main():
    data = [control(*args) for args in fixtures()]
    return dict(frozen=True,growth_index=None,probe_time=[1,2,4,8],clock_times=[2,4,6,8],
                factors=[.5,1,1.5,2],fixtures=data),dict(
        seed='deterministic, fixed eigsh start',observed=dict(graphs=4,walk_heat_checks=16,
        wave_paths=24,matched_clocks=4,incompatible_clocks=4),
        tests=['sparse vs dense references','same-time Verlet energy and step halving',
               'slow eigenspace and residual','synthetic heat fit and wrong wave scale'],
        uncertainty='FP64 numerical residuals per fixture, no statistical sample',
        limitations='Static synthetic cases, return curves from spectral controls',
        next='Q review and C2 scratch costs')


if __name__=='__main__':
    run('C1',main)
