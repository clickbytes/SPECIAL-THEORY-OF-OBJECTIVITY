"""MG2-04 full labelled finite gadget evolution, in dimensionless units."""
import hashlib
import itertools
import json
from pathlib import Path
import time

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import eigsh, expm_multiply

HERE = Path(__file__).resolve().parent
D = [(0,2),(2,3),(3,5),(2,4),(4,5),(5,1)]
T = [(0,2),(2,1),(2,3),(3,4),(4,5),(5,3)]
TIMES = [0,.25,.5,1,2,4,8]
PAIRS = np.array(list(itertools.product([1,-1], repeat=2)))
PERMS = list(itertools.permutations(range(2,6)))
STATES = np.array(list(itertools.product([1,-1], repeat=8))).reshape(256,4,2)
SIZE = 24 * 256

def labelled(edges, perm):
    mapping = [0,1,*perm]
    return tuple(sorted(tuple(sorted((mapping[a],mapping[b]))) for a,b in edges))

GRAPHS = [g for base in (D,T) for g in sorted({labelled(base,p) for p in PERMS})]
assert len(GRAPHS)==24

def energies(a,b):
    config = np.concatenate((np.broadcast_to([a,b],(256,2,2)), STATES), axis=1)
    result=[]
    for graph in GRAPHS:
        edges=np.array(graph)
        ds=(config[:,edges[:,0],:]-config[:,edges[:,1],:])**2
        result.append((ds[:,:,0]/2+2*ds[:,:,1]+ds[:,:,0]*ds[:,:,1]/16).sum(axis=1))
    return np.array(result)

def matrix(energy, gamma, signed, hs=.5, ht=1):
    spin = sparse.csr_matrix((256,256))
    for k in range(8):
        rows=np.arange(256)
        spin+=sparse.csr_matrix((np.full(256,-(hs if k%2==0 else ht)),(rows,rows^(1<<(7-k)))),shape=(256,256))
    graph=np.zeros((24,24))
    graph[:12,12:]=graph[12:,:12]=-gamma/12
    sign=STATES[:,:,0].prod(axis=1) if signed else np.ones(256)
    return (sparse.diags(energy.ravel())+sparse.kron(sparse.eye(24),spin)+sparse.kron(graph,sparse.diags(sign))).tocsr()

def phase_vectors(pi, rng, count):
    return np.sqrt(pi)[:,None]*np.exp(2j*np.pi*rng.random((SIZE,count)))

def mutual_information(prob):
    joint=prob.reshape(24,256)
    joint=np.stack([joint[:12].sum(axis=0),joint[12:].sum(axis=0)])
    product=joint.sum(axis=0)[None,:]*joint.sum(axis=1)[:,None]
    mask=joint>0
    return float(np.sum(joint[mask]*np.log(joint[mask]/product[mask])))

def evolve(H, v):
    result=[]
    elapsed=0.
    for t in TIMES:
        if t!=elapsed:
            v=expm_multiply((-1j*(t-elapsed))*H,v)
        result.append(v)
        elapsed=t
    return result

def block_control(energy, gamma, signed, pi):
    H=matrix(energy,gamma,signed,0,0)
    blocks=np.stack([
        H[np.arange(24)*256+s,:][:,np.arange(24)*256+s].toarray() for s in range(256)])
    w,q=np.linalg.eigh(blocks)
    residual=np.max(np.abs(blocks@q-q*w[:,None,:]))
    p=pi.reshape(24,256).T
    exact=[]
    for t in TIMES:
        U=(q*np.exp(-1j*t*w)[:,None,:])@q.transpose(0,2,1)
        prob=(np.abs(U)**2@p[:,:,None])[:,:,0]
        exact.append(float(prob[:,:12].sum()))
    v=np.sqrt(pi).astype(complex)
    vt=expm_multiply(-1j*H,v)
    U=(q*np.exp(-1j*w)[:,None,:])@q.transpose(0,2,1)
    result=(U@np.sqrt(p)[:,:,None])[:,:,0].T.ravel()
    return dict(mixed_D=exact,residual=float(residual),sparse_pure_error=float(np.max(np.abs(vt-result))))

def symmetry_checks():
    errors=[]
    for a,b in itertools.product(PAIRS,repeat=2):
        expected=energies(PAIRS[0],a*b)
        flip_state=STATES*a
        indices=np.array([np.flatnonzero(np.all(STATES==s,axis=(1,2)))[0] for s in flip_state])
        errors.append(np.max(np.abs(energies(a,b)-expected[:,indices])))
    E=energies(PAIRS[0],PAIRS[-1])
    H=matrix(E,1,True)
    perm_errors=[]
    for perm in PERMS:
        graph_indices=[GRAPHS.index(labelled(g,perm)) for g in GRAPHS]
        inverse=np.argsort(np.asarray(perm)-2)
        state_indices=np.array([np.flatnonzero(np.all(STATES==s,axis=(1,2)))[0] for s in STATES[:,inverse]])
        indices=(np.array(graph_indices)[:,None]*256+state_indices).ravel()
        diff=H-H[indices,:][:,indices]
        perm_errors.append(np.max(np.abs(diff.data),initial=0))
    return dict(terminal_flip_energy=max(int(e) for e in errors), internal_permutation=float(max(perm_errors)))

def summarize(H, vectors):
    rows=[]
    initial=np.real(np.sum(vectors[0].conj()*(H@vectors[0]),axis=0))
    for t, v in zip(TIMES,vectors):
        p=np.abs(v)**2
        pure=p[:,0]
        sampled=p[:,:][:,1:]
        d=sampled[:12*256].sum(axis=0)
        reduced=v[:,0].reshape(24,256)
        eig=np.linalg.eigvalsh(reduced@reduced.conj().T)
        eig=eig[eig>0]
        rows.append(dict(t=t,pure_D=float(pure[:12*256].sum()), mixed_D=float(d.mean()),
                         mixed_se=float(d.std(ddof=1)/np.sqrt(len(d))),
                         mixed_D_half=[float(x.mean()) for x in np.array_split(d,2)],
                         mixed_D_samples=d.tolist(), pure_entropy=float(-np.dot(eig,np.log(eig))),
                         pure_class_matter_MI=mutual_information(pure),
                         mixed_class_matter_MI=mutual_information(sampled.mean(axis=1)),
                         max_norm_error=float(np.max(np.abs(p.sum(axis=0)-1))),
                         max_energy_drift=float(np.max(np.abs(np.real(np.sum(v.conj()*(H@v),axis=0))-initial))),
                         pure_energy=float(initial[0]), mixed_energy=float(initial[1:].mean())))
    return rows

def run_cell(term, model, gamma, signed):
    energy=energies(PAIRS[0],PAIRS[term])
    H=matrix(energy,gamma,signed)
    pi=np.exp(-.5*energy.ravel())
    pi/=pi.sum()
    rng=np.random.default_rng(np.random.SeedSequence([20261220,4,model,term,4]))
    v=np.column_stack([np.sqrt(pi),phase_vectors(pi,rng,32)])
    rows=summarize(H,evolve(H,v))
    initial_rows=None
    if any(r["mixed_se"]>.01 or abs(np.diff(r["mixed_D_half"])[0])>.02 for r in rows):
        initial_rows=rows
        v=np.column_stack([v,phase_vectors(pi,rng,96)])
        rows=summarize(H,evolve(H,v))
    v0=np.random.default_rng(np.random.SeedSequence([20261220,4,model,term,6])).normal(size=SIZE)
    eig, vec=eigsh(H,k=1,which="LA",v0=v0,ncv=60,maxiter=1000,tol=1e-11)
    diff=H-H.T
    result=dict(terminal=term,model=model,gamma=gamma,signed=signed,rows=rows,initial_32=initial_rows,
                hermiticity=float(np.max(np.abs(diff.data),initial=0)),
                eigensolver_residual=float(np.max(np.linalg.norm(H@vec-vec*eig,axis=0))),
                exact_block=block_control(energy,gamma,signed,pi))
    if gamma==0:
        result["zero_gamma_error"]=max(abs(r[key]-rows[0][key]) for r in rows for key in ["pure_D","mixed_D"])
    if signed:
        # Gauge transformation flips all T basis phases based on one internal s spin.
        W=np.ones(SIZE)
        W[12*256:]=np.tile(STATES[:,0,0],12)
        transformed=sparse.diags(W)@H@sparse.diags(W)
        original=expm_multiply(-1j*H,np.sqrt(pi))
        gauge=expm_multiply(-1j*transformed,W*np.sqrt(pi))
        transformed_eig=eigsh(transformed,k=1,which="LA",v0=W*v0,ncv=60,maxiter=1000,tol=1e-11,return_eigenvectors=False)
        si=0; sj=128; g=0; h=12
        cycle=[g*256+si,h*256+si,h*256+sj,g*256+sj]
        result["gauge"]=dict(probability_error=float(np.max(np.abs(np.abs(original)**2-np.abs(gauge)**2))),
                             eigenvalue_error=float(np.max(np.abs(np.sort(eig)-np.sort(transformed_eig)))),
                             loop_sign=float(np.prod([np.sign(H[a,b]) for a,b in zip(cycle,cycle[1:]+cycle[:1])])))
    return result

def main():
    start=time.monotonic()
    path=HERE/"results.json"
    h=lambda p: hashlib.sha256((HERE/p).read_bytes()).hexdigest()
    result=dict(model_id="MG2-QUANTUM-LOCAL",parameters=dict(beta=.5,lambda_=1,Js=1,Jt=4,hs=.5,ht=1),
                dimensions=[12,12,256,SIZE],seed_format=[20261220,4,"model","terminal",4],
                protocol_sha256=h("PROTOCOL.md"),execution_sha256=h("EXECUTION.md"),code_sha256=h("run.py"),
                command="OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python run.py",
                symmetry=symmetry_checks(),cells=[],pending=[])
    configs=list(enumerate([(0,False),(.25,False),(1,False),(.25,True),(1,True)]))
    result["pending"]=[[term,model] for term in range(4) for model,_ in configs]
    def save():
        result["wall_seconds"]=time.monotonic()-start
        tmp=path.with_suffix(".tmp")
        tmp.write_text(json.dumps(result,indent=2)+"\n")
        tmp.replace(path)
    save()
    for term in range(4):
        for model,(gamma,signed) in configs:
            print(term,model,flush=True)
            result["cells"].append(run_cell(term,model,gamma,signed))
            result["pending"].remove([term,model])
            save()

if __name__=="__main__":
    main()
