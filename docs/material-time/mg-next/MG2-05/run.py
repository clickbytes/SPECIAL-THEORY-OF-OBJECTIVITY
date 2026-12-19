"""Conditional finite-size heat-bath experiments on fixed MG2-01 grammars."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import resource
import time

import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import shortest_path

HERE = Path(__file__).resolve().parent
resource.setrlimit(resource.RLIMIT_AS, (3 * 2**30, 3 * 2**30))


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


local = load("mg2_local", HERE.parent / "MG2-02/run.py")
geometry = load("mg2_geometry", HERE.parent / "MG2-01/run.py")
BETAS = (.1,.2,.4,.6,.8,1.,1.2,1.6,2.)
MODELS = ((1,"D"),(2,"T"))
HISTORIES = tuple(range(31,35))
GENERATIONS = (3,4,5)
ENERGY = local.edge_energy(1)


def rng(model, history, stream):
    return np.random.default_rng(np.random.SeedSequence([20261220,5,model,history,stream]))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(path, value):
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(value, indent=2, allow_nan=False) + "\n")
    temp.replace(path)


def greedy_coloring(A):
    n = A.shape[0]
    colors = np.full(n,-1,dtype=int)
    padded = np.full((n,3),n,dtype=int)
    for vertex in range(n):
        adjacent = A.indices[A.indptr[vertex]:A.indptr[vertex+1]]
        padded[vertex,:len(adjacent)] = adjacent
        used = colors[adjacent]
        colors[vertex] = next(c for c in range(4) if c not in used)
    u,v = A.nonzero()
    assert np.all(colors[u] != colors[v])
    return [np.flatnonzero(colors == c) for c in np.unique(colors)], padded


def conditional_cdf(beta):
    # Neighbor state 4 denotes an absent edge.
    extended = np.column_stack((ENERGY, np.zeros(4)))
    digits = np.array(list(np.ndindex(5,5,5)))
    costs = sum(extended[:, digits[:,slot]] for slot in range(3)).T
    weights = np.exp(-beta*costs)
    probs = weights/weights.sum(axis=1,keepdims=True)
    return np.cumsum(probs, axis=1)


def verify_conditionals():
    max_error = 0.
    for beta in BETAS:
        cdf = conditional_cdf(beta)
        for key,digits in enumerate(np.ndindex(5,5,5)):
            weights = []
            for s,t in local.STATES:
                total = 0.
                for digit in digits:
                    if digit == 4:
                        continue
                    a,b = local.STATES[digit]
                    total += (s-a)**2/2 + 2*(t-b)**2 +(s-a)**2*(t-b)**2/16
                weights.append(np.exp(-beta*total))
            expected = np.array(weights)/sum(weights)
            actual = np.diff(np.r_[0,cdf[key]])
            max_error = max(max_error,float(np.max(abs(expected-actual))))
    assert max_error <= 1e-12
    return {"max_probability_error":max_error, "cases":len(BETAS)*125, "passed":True}


def sweep(states, groups, neighbors, table, gen):
    for group_index in gen.permutation(len(groups)):
        vertices = groups[group_index]
        other = states[neighbors[vertices]]
        keys = 25*other[:,0]+5*other[:,1]+other[:,2]
        draws = gen.random(len(vertices))
        states[vertices] = np.minimum(3, (draws[:,None] > table[keys]).sum(axis=1))


def correlations(A, model, history, generation):
    n = A.shape[0]
    sources = rng(model,history,900+generation).choice(n,32,replace=False)
    distances = shortest_path(A, directed=False, unweighted=True, indices=sources)
    labels = np.zeros(distances.shape,dtype=int)
    positive = distances > 0
    labels[positive] = np.floor(np.log2(distances[positive])).astype(int)+1
    bins = labels.max()+1
    src = np.broadcast_to(np.arange(32)[:,None],distances.shape)
    col = np.broadcast_to(np.arange(n)[None,:],distances.shape)
    matrix = csr_matrix((np.ones(distances.size),((labels*32+src).ravel(),col.ravel())),shape=(bins*32,n))
    moment = csr_matrix(distances**2)
    counts = np.bincount(labels.ravel(),minlength=bins)
    mean = distances.sum(axis=1)/(n-1)
    return sources, matrix, moment, counts, float(mean.mean()), float(mean.std(ddof=1)/np.sqrt(32))


def correlation_sums(spins, sources, matrix, moment):
    s = spins[sources]
    pair = ((matrix @ spins).reshape(-1,len(sources),2)*s).sum(axis=1)
    numerator = ((moment @ spins)*s).sum(axis=0)
    return pair,numerator


def estimate_correlation(raw,numerator,mean_spins,sources,matrix,moment,counts,L):
    disconnected, disconnected_moment = correlation_sums(mean_spins,sources,matrix,moment)
    connected = raw-disconnected
    num = numerator-disconnected_moment
    den = 2*connected.sum(axis=0)
    xi = [float(np.sqrt(x/y)) if y>0 and x>=0 else None for x,y in zip(num,den)]
    return dict(raw=(raw/counts[:,None]).tolist(),connected=(connected/counts[:,None]).tolist(),
                pair_counts=counts.tolist(),numerator=num.tolist(),denominator=den.tolist(),
                xi=xi,xi_over_L=[x/L if x is not None else None for x in xi])


def ess(values):
    centered = values-values.mean()
    variance = np.dot(centered,centered)
    if variance == 0:
        return None
    ac = np.correlate(centered,centered,mode="full")[len(values)-1:]/variance
    tau = 1.
    for i in range(1,len(ac)-1,2):
        pair = ac[i]+ac[i+1]
        if pair <= 0:
            break
        tau += 2*pair
    return float(len(values)/tau)


def split_rhat(values):
    half = values.shape[1]//2
    split = np.concatenate((values[:,:half],values[:,-half:]),axis=0)
    within = split.var(axis=1,ddof=1).mean()
    between = half*split.mean(axis=1).var(ddof=1)
    if within == 0:
        return None
    return float(np.sqrt(((half-1)*within/half+between/half)/within))


def scalar_observables(magnetization,beta,n):
    m = np.asarray(magnetization)
    square = (m*m).mean(axis=0)
    fourth = (m**4).mean(axis=0)
    return {"magnetization": m.mean(axis=0).tolist(),
            "abs_magnetization": np.abs(m).mean(axis=0).tolist(),
            "susceptibility": (n*beta*m.var(axis=0)).tolist(),
            "binder": [float(1-b/3/a**2) if a>0 else None for a,b in zip(square,fourth)]}


def simulate(edges, n, groups, neighbors, correlations_data, model, history, generation, beta_index, warm, samples):
    beta = BETAS[beta_index]
    table = conditional_cdf(beta)
    sources,matrix,moment,counts,L,L_se = correlations_data
    chains = []
    means = []
    all_raw,all_num = [],[]
    for chain in range(4):
        gen = rng(model,history,10000*generation+100*beta_index+chain)
        states = np.empty(n+1,dtype=np.int8)
        states[n] = 4
        if chain in (0,1):
            states[:n] = 3*chain
        else:
            states[:n] = gen.integers(4,size=n,dtype=np.int8)
        for _ in range(warm):
            sweep(states,groups,neighbors,table,gen)
        series = np.empty((samples,3))
        mean_spins = np.zeros((n,2))
        raw = np.zeros((len(counts),2))
        numerator = np.zeros(2)
        for i in range(samples):
            sweep(states,groups,neighbors,table,gen)
            spins = local.STATES[states[:n]]
            series[i,:2] = spins.mean(axis=0)
            series[i,2] = ENERGY[states[edges[:,0]],states[edges[:,1]]].sum()/n
            mean_spins += spins
            pair, num = correlation_sums(spins,sources,matrix,moment)
            raw += pair
            numerator += num
        mean_spins /= samples
        raw /= samples
        numerator /= samples
        means.append(mean_spins)
        all_raw.append(raw)
        all_num.append(numerator)
        chains.append({"chain":chain,"series":series.tolist(),
                       "effective_samples":[ess(series[:,j]) for j in range(3)],
                       "observables":scalar_observables(series[:,:2],beta,n),
                       "correlation":estimate_correlation(raw,numerator,mean_spins,sources,matrix,moment,counts,L)})
    all_series = np.array([c["series"] for c in chains])
    rhats = [split_rhat(all_series[:,:,j]) for j in range(3)]
    criteria = (all(x is not None and x<=1.10 for x in rhats)
                and all(x is not None and x>=20 for c in chains for x in c["effective_samples"]))
    return {"warmup":warm,"samples":samples,"chains":chains,"split_rhat":rhats,
            "passed":criteria,"L":L,"L_source_se":L_se,
            "observables":scalar_observables(all_series[:,:,:2].reshape(-1,2),beta,n),
            "correlation":estimate_correlation(np.mean(all_raw,axis=0),np.mean(all_num,axis=0),np.mean(means,axis=0),
                                               sources,matrix,moment,counts,L)}


def run(budget):
    start = time.monotonic()
    out = HERE/"data"
    out.mkdir(exist_ok=True)
    controls = verify_conditionals()
    write_json(HERE/"controls.json",controls)
    for model,name in MODELS:
        for history in HISTORIES:
            growth_rng = np.random.default_rng(np.random.SeedSequence([20261220,1,model,history,0]))
            edges,n = [(0,1)],2
            for generation in GENERATIONS:
                while len(edges)<6**generation:
                    n = geometry.step(edges,n,geometry.GADGETS[name][0],growth_rng)
                graph_path = out/f"{name}-{history}-{generation}.npz"
                np.savez_compressed(graph_path,edges=edges,n=n)
                A,degree = geometry.adjacency(edges,n)
                groups,neighbors = greedy_coloring(A)
                corr = correlations(A,model,history,generation)
                for beta_index,beta in enumerate(BETAS):
                    if time.monotonic()-start >= budget:
                        return
                    key = f"{name}-{history}-{generation}-{beta_index}"
                    path = out/f"{key}.json"
                    row = json.loads(path.read_text()) if path.exists() else {"model":name,"history":history,
                          "generation":generation,"n":n,"beta":beta,"lambda":1,"graph":graph_path.name,
                          "graph_sha256":digest(graph_path),"color_group_sizes":[len(g) for g in groups],
                          "correlation_sources":corr[0].tolist(),"attempts":[]}
                    if row.get("status") in ("COMPUTED","UNDERDETERMINED"):
                        continue
                    for warm,samples in ((100,200),(200,400)):
                        if len(row["attempts"]) and row["attempts"][-1]["warmup"]>=warm:
                            continue
                        before = time.monotonic()
                        attempt = simulate(np.asarray(edges),n,groups,neighbors,corr,model,history,generation,beta_index,warm,samples)
                        attempt["elapsed_seconds"] = time.monotonic()-before
                        row["attempts"].append(attempt)
                        row["status"] = "COMPUTED" if attempt["passed"] else ("UNDERDETERMINED" if warm==200 else "PENDING")
                        write_json(path,row)
                        print(key,warm,row["status"],round(attempt["elapsed_seconds"],2),flush=True)
                        if attempt["passed"] or time.monotonic()-start>=budget:
                            break


def summarize(elapsed_seconds):
    expected = [f"{name}-{history}-{generation}-{bi}.json" for _,name in MODELS
                for history in HISTORIES for generation in GENERATIONS for bi in range(len(BETAS))]
    records = []
    for name in expected:
        p = HERE/"data"/name
        if p.exists():
            row = json.loads(p.read_text())
            records.append({"record":name,"sha256":digest(p),"status":row["status"],
                            "graph":row["graph"],"graph_sha256":row["graph_sha256"]})
    present={r["record"] for r in records}
    report = {"model_id":"MG2-SPIN-CRITICAL-CONDITIONAL","parent_model":"MG2-SPIN-LOCAL",
              "status":"OPEN","beta":BETAS,"lambda":1,"histories":HISTORIES,"sizes":[174,1038,6222],
              "assumptions":"Conditional fixed grammar graphs, dimensionless color-class Gibbs sampling",
              "seeds":{"growth":[20261220,1],"chains":[20261220,5],"chain_stream":"10000*g+100*beta_index+chain",
                       "correlation_stream":"900+generation"},
              "command":"OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python run.py --budget 1200",
              "elapsed_this_run_seconds":elapsed_seconds,"expected_cells":len(expected),
              "computed_cells":sum(r["status"]=="COMPUTED" for r in records),
              "underdetermined_cells":sum(r["status"]=="UNDERDETERMINED" for r in records),
              "pending_cells":sum(r["status"]=="PENDING" for r in records),
              "missing_cells":sorted(set(expected)-present),"realizations":records,
              "hashes":{str(p.relative_to(HERE.parent)):digest(p) for p in (HERE/"PROTOCOL.md",HERE/"ADDENDUM-CONDITIONAL.md",Path(__file__).resolve(),HERE.parent/"MG2-01/run.py", HERE.parent/"MG2-02/run.py")},
              "controls":json.loads((HERE/"controls.json").read_text()) if (HERE/"controls.json").exists() else {"status":"PENDING"}}
    write_json(HERE/"results.json",report)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--budget",type=float,default=1200)
    parser.add_argument("--summarize",action="store_true")
    args=parser.parse_args()
    start=time.monotonic()
    try:
        if not args.summarize:
            run(args.budget)
    finally:
        summarize(time.monotonic()-start)
