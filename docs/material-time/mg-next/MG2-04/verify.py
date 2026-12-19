"""Independent zero-spin-hopping trace control via explicit 24-state blocks."""
import itertools
import hashlib
import json
from pathlib import Path
import numpy as np
from scipy.linalg import expm

HERE = Path(__file__).parent
REFERENCE = json.loads((HERE/"results.json").read_text())
D = ((0,2),(2,3),(3,5),(2,4),(4,5),(5,1))
T = ((0,2),(2,1),(2,3),(3,4),(4,5),(5,3))
G = []
for gadget in (D,T):
    family = set()
    for perm in itertools.permutations((2,3,4,5)):
        m = dict(zip(range(6),(0,1)+perm))
        family.add(tuple(sorted(tuple(sorted((m[i],m[j]))) for i,j in gadget)))
    assert len(family)==12
    G.extend(sorted(family))

def block(assignment, gamma, signed):
    H = np.zeros((24,24))
    for k,g in enumerate(G):
        for i,j in g:
            s = assignment[i][0] != assignment[j][0]
            t = assignment[i][1] != assignment[j][1]
            H[k,k] += 2*s+8*t+(s and t)
    sign = np.prod([q[0] for q in assignment[2:]]) if signed else 1
    H[:12,12:] = H[12:,:12] = -gamma*sign/12
    return H

def main():
    report=[]
    for cell in REFERENCE["cells"]:
        a=(1,1)
        b=list(itertools.product((1,-1),repeat=2))[cell["terminal"]]
        blocks=np.array([block([a,b,*zip(bits[::2],bits[1::2])],cell["gamma"],cell["signed"])
                         for bits in itertools.product((1,-1),repeat=8)])
        pi=np.exp(-.5*np.diagonal(blocks,axis1=1,axis2=2))
        pi/=pi.sum()
        rng=np.random.default_rng(np.random.SeedSequence([20261220,4,cell["model"],cell["terminal"],5]))
        phases=np.exp(2j*np.pi*rng.random((256,24,32)))
        psi=np.sqrt(pi)[:,:,None]*phases
        rows=[]
        for time, expected in zip([0,.25,.5,1,2,4,8],cell["exact_block"]["mixed_D"]):
            U=expm(-1j*time*blocks)
            exact=float((np.abs(U)**2@pi[:,:,None])[:,:12].sum())
            sampled=(np.abs(U@psi)**2)[:,:12,:].sum(axis=(0,1))
            rows.append(dict(time=time,exact=exact,independent_error=abs(expected-exact),
                             samples=sampled.tolist(),mean=float(sampled.mean()),se=float(sampled.std(ddof=1)/np.sqrt(32)),
                             half_means=[float(x.mean()) for x in np.array_split(sampled,2)]))
        report.append(dict(terminal=cell["terminal"],model=cell["model"],rows=rows))
    (HERE/"block-verification.json").write_text(json.dumps(dict(command="OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python verify.py",code_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),cells=report),indent=2)+"\n")
if __name__=="__main__":
    main()
