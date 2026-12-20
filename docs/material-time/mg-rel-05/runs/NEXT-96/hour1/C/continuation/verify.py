"""Independent ARC-C2 audit using B3 incidence, explicit propagation and index resampling."""
from pathlib import Path
import hashlib
import json
import os
import resource
import sys
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import expm_multiply

HERE = Path(__file__).resolve().parent
MG = HERE.parents[4]
sys.path.insert(0,str(HERE.parents[1]/'B/B3'))
from core import build
sys.path.insert(0,str(MG/'review04'))
from check04 import gap


def sha(a):
    return hashlib.sha256(a.tobytes()).hexdigest()


def replay(start,slots,births):
    graph = start.tolist()
    templates = (
        [(0,2),(2,1),(2,3),(3,4),(4,5),(5,3)],
        [(0,2),(2,3),(3,5),(2,4),(4,5),(5,1)])
    for step,(slot,label) in enumerate(zip(slots,births,strict=True)):
        a = 174+4*step
        vertices = graph[slot]+[a,a+1,a+2,a+3]
        graph[slot] = graph[-1]
        graph.pop()
        graph.extend([[vertices[x],vertices[y]] for x,y in templates[label]])
    return np.asarray(graph,dtype='<i4')


def probe(graph,ids,saved):
    i,j = graph.T
    adjacency = sparse.coo_matrix((np.ones(len(i)),(i,j)),shape=(37326,37326)).tocsr()
    adjacency += adjacency.T
    degree = adjacency.getnnz(axis=1)
    operator = sparse.diags(1/degree)@adjacency
    lap = sparse.eye(37326)-operator
    base = np.zeros((37326,8))
    base[ids,np.arange(8)] = 1.
    heat = expm_multiply(-lap,base,start=0,stop=8,num=5)[1:]
    wave_operator = sparse.bmat([[None,sparse.eye(37326)],[-lap,None]],format='csr')
    wave = expm_multiply(wave_operator,np.vstack((base,np.zeros_like(base))),
                         start=0,stop=8,num=5)[1:,:37326]
    walk = []
    lazy = (sparse.eye(37326)+operator)/2
    for _ in range(4):
        base = lazy@(lazy@base)
        walk.append(base)
    # Similarity by diagonal degree factors preserves diagonal entries.
    returns = np.array([a[:,ids,np.arange(8)].mean(axis=1) for a in (heat,np.array(walk),wave)])
    value,residual,iterations = gap(adjacency)
    loss = float(np.max(np.abs(returns-saved['returns'])))
    err = float(abs(value/saved['shifts'][0][0]-1))
    assert loss<1e-10 and err<1e-7
    return dict(max_absolute_return=loss,relative_gap=err,residual=residual,iterations=iterations)


def audit_scores(records):
    # Index bootstrap on sufficient sums within each history.
    target = json.loads((HERE/'summary.json').read_text())['estimates']
    squares = []
    rates = []
    for h in records:
        sq,rate = [],[]
        for root in h['records']:
            a,b = [root['arms'][arm] for arm in ('local_passive','far_passive')]
            x,y = np.array(a['returns']),np.array(b['returns'])
            sq.append(np.stack([np.sum((x-y)**2,axis=1),np.sum(y*y,axis=1)]))
            l,f = a['shifts'][0][0],b['shifts'][0][0]
            rate.append([f/l,np.log1p(-f/2)/np.log1p(-l/2),np.sqrt(f/l)])
        squares.append(np.sum(sq,axis=0))
        rates.append(np.mean(np.log(rate),axis=0))
    rng = np.random.default_rng([0x4e394346,0,4])
    ids = np.vstack((np.arange(32),rng.choice(32,(20000,32))))
    num = np.asarray(squares)[ids].sum(axis=1)
    losses = np.sqrt(num[:,0]/num[:,1])
    ratios = np.exp(np.asarray(rates)[ids].mean(axis=1))
    estimates = {}
    for j,p in enumerate(('heat','walk','wave')):
        estimates[p+'_loss'] = losses[:,j]
        estimates[p+'_rate'] = ratios[:,j]
    estimates['heat_minus_wave_rate'] = ratios[:,0]-ratios[:,2]
    worst = 0.
    for name,x in estimates.items():
        ref = target[name]
        y = [ref['estimate'],*ref['marginal95'],*ref['simultaneous']]
        z = [x[0],*np.percentile(x[1:],[2.5,97.5,2.5/7,100-2.5/7])]
        worst = max(worst,float(np.max(abs(np.subtract(y,z)))))
    assert worst<1e-12
    return worst


def main():
    if not __debug__ or resource.getrlimit(resource.RLIMIT_AS)[0]!=3145728*1024:
        raise RuntimeError('Assertions and ulimit -v 3145728 required')
    assert all(os.environ[k]=='1' for k in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'))
    records = [json.loads((HERE/f'records/h{h:02d}.json').read_text())['record'] for h in range(1,33)]
    discrepancy = audit_scores(records)
    checks = {}
    with build() as lib,np.load(MG/'recovery05/snapshots.npz',allow_pickle=False) as z:
        for h,row in enumerate(records,1):
            streams = [np.random.default_rng([0x4e394346,h,s]) for s in range(4)]
            bounds = np.arange(216,46656,5,dtype=np.int32)
            slots = streams[0].integers(bounds,dtype=np.int32)
            noise = [gen.random(len(slots)) for gen in streams[1:]]
            assert row['h']==h and sha(slots)==row['slot_sha256']
            for root,data in enumerate(row['records']):
                prefix = f'h{h}_r{root}_g3_'
                births = np.empty(len(slots),dtype=np.uint8)
                lib.control(len(slots),z[prefix+'control_edges'],z[prefix+'control_tags'],
                            slots,*noise,births)
                assert sha(births)==data['births_sha256']
                for arm in ('control','local_passive','far_passive'):
                    graph = replay(z[prefix+arm+'_edges'],slots,births)
                    assert sha(graph)==data['graph_sha256'][arm]
                    if h==1 and arm!='control':
                        checks[prefix+arm] = probe(graph,row['sources'],data['arms'][arm])
    print(json.dumps(dict(g6_graph_hashes=192,birth_replays=64,independent_probes=checks,
                          max_bootstrap_difference=discrepancy),indent=2))


if __name__=='__main__':
    main()
