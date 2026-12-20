"""NEXT-96 C4. Q3-approved synthetic cases only, all localized sources."""
import json
import os
import platform
import resource
import sys
import time
import numpy as np
import scipy
from scipy import sparse
from scipy.linalg import expm
from scipy.sparse.csgraph import shortest_path
from scipy.sparse.linalg import expm_multiply
from handoff import HERE,BASE,digest,publish,encode

STEPS = np.arange(321)/20
TICKS = np.array([2,4,6,8])
ALPHAS = np.arange(20,81)/40
INDEX = np.rint(20*np.outer(ALPHAS,TICKS)).astype(int)
PROCESSES = ('heat','walk','wave')


def action(op,x):
    return expm_multiply(op,x,start=0,stop=16,num=321,endpoint=True)


def verlet(lap,kappa,steps):
    x = np.eye(lap.shape[0])
    v = np.zeros_like(x)
    f = -kappa*(lap@x)
    xs,vs = [x.copy()],[v.copy()]
    for i in range(1,16*steps+1):
        v += f/(2*steps)
        x += v/steps
        f = -kappa*(lap@x)
        v += f/(2*steps)
        if i%(steps//20)==0:
            xs.append(x.copy())
            vs.append(v.copy())
    return np.array(xs),np.array(vs)


def norm(x):
    return float(np.max(np.linalg.norm(x,axis=1)))


def wave_energy(x,v,kappa,w,i,j):
    # Every edge contributes equal potential share to each endpoint.
    z = x/w[None,:,None]
    e = v**2
    for a,b in zip(i,j):
        pair = kappa*.5*(z[:,a]-z[:,b])**2
        e[:,a] += pair
        e[:,b] += pair
    return e


def fronts(fields,dist):
    radii = [1,2,4,8]
    thresholds = [.0001,.001,.01]
    # fields[t,vertex,source]. First quarter tick satisfying each condition.
    x = fields[:161:5]
    x = x/x.sum(axis=1,keepdims=True)
    tails = np.stack([(x*(dist>r)).sum(axis=1) for r in radii],axis=2)
    reaches = tails[:,:,:,None]>=np.array(thresholds)
    first = np.where(reaches.any(axis=0),reaches.argmax(axis=0),-1)
    cumulative = np.stack([(x*(dist<=r)).sum(axis=1) for r in range(int(dist.max())+1)],axis=-1)
    qr = np.stack([(cumulative>=p-1e-13).argmax(axis=2) for p in (.5,.9,.99)],axis=2)
    return dict(arrivals=first.tolist(),radii=qr.transpose(1,0,2).tolist(),
                early=tails[[1,2,4]].transpose(1,0,2).tolist())


def fit(prediction,truth):
    # Equal weight to sources and ticks. Never fit a source-specific factor.
    losses = {}
    for p in PROCESSES:
        losses[p] = np.linalg.norm(prediction[p]-truth[p],axis=(1,2))/np.linalg.norm(truth[p])
    rows = {}
    for p,l in losses.items():
        idx = min(np.where(l<=l.min()+1e-12)[0],key=lambda j:(abs(j-20),j))
        others = abs(np.arange(len(l))-idx)>=8
        delta = l[others].min()-l[idx]
        rows[p] = dict(index=int(idx),alpha=float(ALPHAS[idx]),own=float(l[idx]),
                       unity=float(l[20]),separation=float(delta),
                       identified=bool(idx not in (0,60) and delta>.005 and
                            np.sqrt(np.mean(truth[p]**2))>=1e-8))
    idx = rows['heat']['index']
    for p in PROCESSES:
        rows[p]['common'] = float(losses[p][idx])
        rows[p]['max_source_common'] = float(np.max(np.linalg.norm(prediction[p][idx]-truth[p],axis=0)
                                           /np.linalg.norm(truth[p],axis=0)))
    return rows


def calibrate(row):
    n = row['n']
    i,j = np.array(row['edges']).T
    a = sparse.csr_matrix((np.ones(len(i)),(i,j)),shape=(n,n))
    a = a+a.T
    dist = shortest_path(a,directed=False,unweighted=True)
    w = np.sqrt(np.asarray(a.sum(axis=1)).ravel())
    d = sparse.diags(1/w)
    lap = sparse.eye(n)-d@a@d
    ev,u = np.linalg.eigh(lap.toarray())
    ev = np.clip(ev,0,2)
    ev[0] = 0
    eye = np.eye(n)
    heat = action(-lap,eye)
    walk = [eye]
    for _ in range(16):
        walk.append(walk[-1]-.5*(lap@walk[-1]))
    walk = np.array(walk)
    f = (STEPS%1)[:,None,None]
    walk = walk[STEPS.astype(int)]*(1-f)+walk[np.ceil(STEPS).astype(int)]*f
    fields = dict(heat=heat,walk=walk)
    failures = []
    errors = {}

    def record(label,value,tol):
        errors[label] = float(value)
        if not (0<=value<=tol):
            failures.append(label)

    def mass(x):
        return x*w[None,:,None]/w[None,None,:]

    diagnostics = {}
    for p,x in fields.items():
        record(p+'_mass',np.max(abs(mass(x).sum(axis=1)-1)),1e-10)
        diagnostics[p] = fronts(mass(x),dist)
    for kappa in (.5,1.,2.):
        block = sparse.bmat([[None,sparse.eye(n)],[-kappa*lap,None]],format='csr')
        exact = action(block,np.vstack((eye,np.zeros_like(eye))))
        key = 'wave_'+str(kappa)
        for t in (2,4,8,16):
            ref = expm(t*block.toarray())[:,:n]
            record(key+'_block_'+str(t),np.linalg.norm(exact[t*20]-ref,axis=0).max(),1e-10)
        coarse = None
        for steps in (80,160):
            x,v = verlet(lap,kappa,steps)
            e = wave_energy(x,v,kappa,w,i,j)
            prefix = key+'_'+str(steps)
            record(prefix+'_field',norm(x-exact[:,:n]),.005)
            record(prefix+'_mass',np.max(abs(mass(x).sum(axis=1)-1)),1e-10)
            record(prefix+'_energy',np.max(abs(e.sum(axis=1)/kappa-1)),.001)
            if coarse is None:
                coarse = x
            else:
                record(key+'_halving',norm(x-coarse),.005)
        diagnostics[key] = fronts(e,dist)
        if kappa==1:
            fields['wave'] = x
    pred = {p:np.diagonal(x,axis1=1,axis2=2)[INDEX] for p,x in fields.items()}
    cases = {}
    for label,alpha,beta in [('unit',1.,1.),('scaled',1.5,1.5),('mismatch',1.5,.5)]:
        truth = dict(heat=np.exp(-np.outer(alpha*TICKS,ev))@(u**2).T,
                     walk=(1-ev/2)**(alpha*TICKS[:,None]).astype(int)@(u**2).T,
                     wave=np.cos(np.outer(beta*TICKS,np.sqrt(ev)))@(u**2).T)
        result = fit(pred,truth)
        for p,r in result.items():
            if label=='mismatch' and p=='wave':
                if not r['common']>.10:
                    failures.append('missed mismatch')
            elif abs(r['alpha']-alpha)>.025 or r['common']>.01 or not r['identified']:
                failures.append(label+'_'+p)
        cases[label] = result
    return dict(name=row['name'],sources=n,errors=errors,cases=cases,failures=failures,fronts=diagnostics)


def main():
    start = time.perf_counter()
    if not __debug__ or resource.getrlimit(resource.RLIMIT_AS)[0]!=3145728*1024:
        raise RuntimeError('Assertions and ulimit -v 3145728 required')
    assert all(os.environ[k]=='1' for k in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'))
    q = HERE.parent/'Q/Q3'
    launch = json.loads((q/'receipt.json').read_text())
    gate = json.loads((q/'clock-release.json').read_text())
    plan = HERE/'C3/clock-plan.json'
    data = HERE/'C1/fixtures.json'
    assert launch['status']=='ACCEPTED' and launch['id']=='Q3'
    assert launch['output_sha256']==digest(q/'clock-release.json')
    assert digest(plan)==gate['clock_plan_sha256'] and digest(data)==gate['fixtures_sha256']
    deps = [q/'receipt.json',q/'clock-release.json',plan,data,HERE/'C3/receipt.json']
    prev = json.loads((HERE/'C3/receipt.json').read_text())
    assert prev['output_sha256']==digest(plan) and prev['id']=='C3'
    target = HERE/'C4/calibration.json'
    if sys.argv[1:] not in ([],['--publish']):
        raise ValueError('expected empty arguments or --publish')
    if sys.argv[1:] and (target.exists() or (target.parent/'receipt.json').exists()):
        raise FileExistsError('Retain the old attempt')
    rows = [calibrate(r) for r in json.loads(data.read_text())['fixtures']]
    failures = [(r['name'],r['failures']) for r in rows if r['failures']]
    report = dict(status='BLOCK' if failures else 'PASS',failures=failures,
                  units='probe time',times=STEPS.tolist(),ticks=TICKS.tolist(),
                  arrival_layout='source x radius [1,2,4,8] x threshold [1e-4,1e-3,1e-2]. Index j denotes ((j-1)/4,j/4], 0 = at start, -1 = censored after 8.',
                  radii_layout='source x quarter-tick j=0..32 x quantile [.5,.9,.99]. BFS only on static C1 fixtures.',
                  early_layout='source x time [.25,.5,1] x radius [1,2,4,8]. Fraction strictly outside radius.',
                  fixtures=rows)
    raw = (json.dumps(report,separators=(',',':'),allow_nan=False)+'\n').encode()
    receipt = dict(id='C4',owner='C',revision='hour1',requires=['C3','Q3'],status='SUBMITTED',
                   protocol='C3.1',input_sha256={str(x.relative_to(BASE)):digest(x) for x in deps},
                   code_sha256={name:digest(HERE/name) for name in ('calibrate.py','handoff.py')},
                   seed='deterministic, all fixture vertices',
                   command='export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 && ulimit -v 3145728 && python calibrate.py --publish',
                   cwd=str(HERE.relative_to(BASE)),output_sha256=__import__('hashlib').sha256(raw).hexdigest(),
                   versions=dict(python=platform.python_version(),scipy=scipy.__version__,numpy=np.__version__),
                   resources=dict(wall_s=time.perf_counter()-start,peak_rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
                                  output_bytes=len(raw),blas_threads=1,vm_limit_kib=3145728),
                   observed=dict(graphs=len(rows),sources=sum(r['sources'] for r in rows),scenarios=12,failures=failures),
                   missing=[],tests=['exact spectral targets','Verlet against block exponential','step halving','mass','energy','wrong clock'],
                   uncertainty='Deterministic sensor and solver checks only',
                   limitations='Static fixtures lack birth traces. Genealogy and g6 transfer pending.',
                   next='Q review. Hold C5 until A5 and Q4.' if not failures else 'Q review failed guards, withhold C5')
    if sys.argv[1:]:
        publish(target,raw)
        publish(target.parent/'receipt.json',encode(receipt))
    else:
        sys.stdout.buffer.write(raw)
    print(json.dumps(receipt),file=sys.stderr)


if __name__=='__main__':
    main()
