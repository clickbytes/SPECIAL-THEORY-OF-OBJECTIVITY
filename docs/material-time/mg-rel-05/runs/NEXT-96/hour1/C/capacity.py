"""C2. Private deterministic TD scratch costs. No scheduler imports or production paths."""
import csv
import io
import os
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import time
import numpy as np
from scipy import sparse
from scipy.sparse.csgraph import breadth_first_order
from scipy.sparse.linalg import eigsh,expm_multiply
from handoff import run,digest

SEED = [0x4E393643,0x48314332]


def rss():
    return int(Path('/proc/self/status').read_text().split('VmHWM:')[1].split()[0])


def passive(g):
    # Identical prescribed slots and types across size prefixes.
    count = (6**g-1)//5
    slots = (np.random.default_rng(SEED+[0]).random(count)*(5*np.arange(count)+1)).astype(int)
    types = np.random.default_rng(SEED+[1]).integers(0,2,size=count,dtype=np.uint8)
    edges = np.empty((6**g,2),dtype=np.int32)
    edges[0] = [0,1]
    started = time.perf_counter()
    for i,slot in enumerate(slots):
        u,v = edges[slot]
        end = 5*i
        edges[slot] = edges[end]
        a,b,c,d = range(2+4*i,6+4*i)
        edges[end:end+6] = ([(u,a),(a,b),(b,d),(a,c),(c,d),(d,v)] if types[i]
                            else [(u,a),(a,v),(a,b),(b,c),(c,d),(d,b)])
    return edges,time.perf_counter()-started


def recover(root,edges):
    checkpoint = root/'edges.npy'
    with checkpoint.open('wb') as f:
        np.save(f,edges)
    expected = digest(checkpoint)
    # Kill the child after fsync of a staged replacement. The prior checkpoint must survive.
    child = """import os,signal
with open('edges.partial','xb') as f:
    f.write(b'bad')
    f.flush()
    os.fsync(f.fileno())
os.kill(os.getpid(),signal.SIGKILL)
"""
    assert subprocess.run([sys.executable,'-c',child],cwd=root).returncode==-signal.SIGKILL
    assert (root/'edges.partial').read_bytes()==b'bad'
    assert digest(checkpoint)==expected
    np.testing.assert_array_equal(np.load(checkpoint,allow_pickle=False),edges)
    checkpoint.write_bytes(b'bad')
    assert digest(checkpoint)!=expected
    with (root/'edges.partial').open('wb') as f:
        np.save(f,edges)
        f.flush()
        os.fsync(f.fileno())
    os.replace(root/'edges.partial',checkpoint)
    assert digest(checkpoint)==expected
    return expected,checkpoint.stat().st_size


def clocks(lap,weights):
    source = np.zeros(len(weights))
    source[0] = 1.
    dt = .0625
    x = source.copy()
    v = np.zeros_like(x)
    force = -lap@x
    e0 = -force@x
    walk = source.copy()
    mass,energy = 0.,0.
    for i in range(1,129):
        v += .5*dt*force
        x += dt*v
        force = -lap@x
        v += .5*dt*force
        energy = max(energy,abs((v@v-x@force)/e0-1))
        if i%16==0:
            walk -= .5*(lap@walk)
            mass = max(mass,abs(weights@walk/weights[0]-1),abs(weights@x/weights[0]-1))
    for t in (1,2,4,8):
        heat = expm_multiply(-t*lap,source)
        mass = max(mass,abs(weights@heat/weights[0]-1))
    assert mass<1e-10 and energy<.003
    return mass,energy


def benchmark(g):
    n = 2+4*((6**g-1)//5)
    start = time.perf_counter()
    edges,elapsed = passive(g)
    total = time.perf_counter()-start
    with tempfile.TemporaryDirectory(prefix='NEXT96-C2-',dir='/tmp') as tmp:
        sha,size = recover(Path(tmp),edges)
    start = time.perf_counter()
    i,j = edges.T
    a = sparse.csr_matrix((np.ones(len(i)),(i,j)),shape=(n,n))
    a = a+a.T
    assert a.nnz==2*len(edges)
    weights = np.sqrt(np.asarray(a.sum(axis=1)).ravel())
    d = sparse.diags(1/weights)
    lap = sparse.eye(n)-d@a@d
    prep = time.perf_counter()-start
    start = time.perf_counter()
    for v in np.linspace(0,n-1,8,dtype=int):
        order,pred = breadth_first_order(a,v)
        assert len(order)==n
    bfs = time.perf_counter()-start
    start = time.perf_counter()
    mass,energy = clocks(lap,weights)
    clock = time.perf_counter()-start
    start = time.perf_counter()
    pairs = []
    for shift in (-1e-8,-1e-9):
        val,vec = eigsh(lap,k=3,sigma=shift,which='LM',v0=np.linspace(.1,1,n)**2,tol=1e-11)
        residual = np.linalg.norm(lap@vec[:,1]-val[1]*vec[:,1])
        assert abs(val[0])<1e-11 and val[1]>0 and residual<1e-6*val[1]
        pairs.append((val[1],residual))
    gap = time.perf_counter()-start
    disagreement = abs(pairs[0][0]/pairs[1][0]-1)
    assert disagreement<1e-7
    return dict(g=g,n=n,m=len(edges),passive_s=elapsed,passive_with_draws_s=total,
                sparse_setup_s=prep,bfs8_s=bfs,clock1_s=clock,dual_shift_s=gap,
                peak_hwm_kib=rss(),snapshot_bytes=size,edge_npy_sha256=sha,
                gap1=pairs[0][0],gap2=pairs[1][0],gap_relative_delta=disagreement,
                max_residual=max(x[1] for x in pairs),max_mass_drift=mass,
                max_wave_energy_drift=energy,recovery='PASS')


def main():
    rows = [benchmark(g) for g in (6,7)]
    buf = io.StringIO()
    writer = csv.DictWriter(buf,fieldnames=rows[0].keys(),lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
    return buf.getvalue().encode(),dict(seed=SEED,observed=dict(sizes=2,graphs=2,independent_streams=2,
        killed_writers=2,recovered_snapshots=2,shift_solves=4),
        tests=['partial never promoted after SIGKILL','corruption detected, edges rebuilt from RAM',
               'connected graph','two shift residuals and agreement','mass and energy bounds'],
        uncertainty='One timing per size, shared host. HWM cumulative over both fixtures.',
        limitations='Synthetic TD prescribed births, one source clock through 8, BFS traversal only',
        next='Q review for cost planning and C3 design only')


if __name__=='__main__':
    run('C2',main)
