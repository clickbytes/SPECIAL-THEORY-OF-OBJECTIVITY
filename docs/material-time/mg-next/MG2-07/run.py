"""MG2-07 conditional exact harmonic response controls."""
import hashlib
import json
from pathlib import Path
import sys
import time

import numpy as np
from scipy import sparse
from scipy.sparse.csgraph import shortest_path
from scipy.sparse.linalg import expm_multiply

HERE=Path(__file__).parent
sys.path.insert(0,str(HERE.parent.parent))
from relational_growth_grammar import GADGETS, sync

TIMES=np.arange(5121)*.025
THRESHOLDS=[.01,.05,.1]
AMPLITUDES=[1e-4,5e-5]

def graph(name):
    if name=="path":
        return [(i,i+1) for i in range(173)],174,87
    edges,n=[(0,1)],2
    for _ in range(3):
        edges,n=sync(edges,n,GADGETS[name][0])
    assert n==174
    return edges,n,0

def first_crossing(signal,threshold):
    ids=np.flatnonzero(signal>=threshold)
    if not ids.size:
        return None
    i=int(ids[0])
    return [float(TIMES[max(0,i-1)]),float(TIMES[i])]

def control(name):
    edges,n,source=graph(name)
    A=np.zeros((n,n))
    for a,b in edges:
        A[a,b]=A[b,a]=1.
    degree=A.sum(axis=1)
    L=np.eye(n)-A/np.sqrt(degree[:,None]*degree[None,:])
    values,V=np.linalg.eigh(L)
    eig_error=float(np.max(np.linalg.norm(L@V-V*values,axis=0)))
    positive=np.flatnonzero(values>1e-12)
    values=np.maximum(values,0)
    values[values<1e-12]=0
    low=[]
    for rank in [8,16]:
        actual=int(np.searchsorted(values,values[positive[rank-1]]+1e-10,side='right')-positive[0])
        basis=V[:,positive[0]:positive[0]+actual]
        projection=basis@basis.T
        low.append(dict(requested=rank,actual=actual,trace=float(np.trace(projection)),
                        idempotence_error=float(np.max(np.abs(projection@projection-projection)))))
    distance=shortest_path(sparse.csr_matrix(A),directed=False,unweighted=True,indices=source)
    radii=[2**k for k in range(1,int(np.ceil(np.log2(distance.max())))) if 2**k<distance.max()]
    initial=np.zeros(n)
    initial[source]=np.sqrt(degree[source])
    modes=V.T@initial
    normalized=[]
    rows=[]
    for J,sector in [(1,"s"),(4,"t")]:
        omega=np.sqrt(J*values)
        response=(np.cos(TIMES[:,None]*omega)*modes)@V.T
        normalized.append(response)
        # Independent first-order Hamiltonian generator in mass-normalized coordinates.
        generator=sparse.bmat([[None,sparse.eye(n)],[-J*sparse.csr_matrix(L),None]],format="csr")
        independent=[]
        for t in [0,.25,.5,1,2]:
            state=expm_multiply(t*generator,np.concatenate((initial,np.zeros(n))))[:n]
            expected=(np.cos(t*omega)*modes)@V.T
            independent.append(float(np.linalg.norm(expected-state)/np.linalg.norm(initial)))
        mode=positive[0]
        period=2*np.pi/omega[mode]
        phase_times=np.arange(512)*period/64
        trace=np.cos(omega[mode]*phase_times)
        measured=2*np.pi*np.fft.rfftfreq(len(trace),d=period/64)[np.argmax(abs(np.fft.rfft(trace))[1:])+1]
        assert abs(measured/omega[mode]-1)<1e-10
        assert max(independent)<1e-10
        for amplitude in AMPLITUDES:
            # Independent block-diagonal sectors: cross response exactly zero.
            active=response*amplitude
            squared=active**2
            total=squared.sum(axis=1)
            result=[]
            for radius in radii:
                fraction=squared[:,distance>radius].sum(axis=1)/total
                result.append(dict(radius=radius,thresholds={str(x):first_crossing(fraction,x) for x in THRESHOLDS},
                                   fraction=fraction.tolist()))
            rows.append(dict(sector=sector,amplitude=amplitude,J=J,mode_omega=float(omega[mode]),
                             mode_fft_omega=float(measured),eight_periods=float(8*period),
                             cross_max=0.,max_independent_error=max(independent),radii=result))
    scaling=float(np.max(np.abs(normalized[0][::2]-normalized[1][:len(normalized[0][::2])])))
    amplitude_error=max(np.max(np.abs(np.array(a['fraction'])-np.array(b['fraction'])))
                        for i,j in [(0,1),(2,3)] for a,b in zip(rows[i]['radii'],rows[j]['radii']))
    frequency_ratio=rows[2]['mode_omega']/rows[0]['mode_omega']
    assert abs(frequency_ratio-2)<1e-10
    return dict(graph=name,n=n,source=source,max_distance=float(distance.max()),eig_residual=eig_error,
                graph_sha256=hashlib.sha256(np.asarray(sorted(tuple(sorted(e)) for e in edges),dtype='<i8').tobytes()).hexdigest(),
                frequencies=values.tolist(),low_projectors=low,frequency_ratio=frequency_ratio,
                amplitude_fraction_error=float(amplitude_error),rescaled_field_error=scaling,rows=rows)

def main():
    start=time.monotonic()
    report=dict(model_id="MG2-HARMONIC-TWO-SECTOR-CONTROL",status="CONDITIONAL",assumptions="fixed graph, lambda=0,r=0",
                times=TIMES.tolist(),graphs=[control(name) for name in ['D','T','path']],
                hashes={p:hashlib.sha256((HERE/p).read_bytes()).hexdigest() for p in ['PROTOCOL.md','EXECUTION.md','run.py']},
                command="OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python run.py",
                pending=["G1/G2 and MG2-05 outcomes, dynamic graph and nonlinear states","three sizes and independent histories",
                         "physical scale calibration and dynamic z, G3, Lorentz tests"],
                wall_seconds=time.monotonic()-start)
    (HERE/"results.json").write_text(json.dumps(report,separators=(',',':'))+"\n")

if __name__=="__main__":
    main()
