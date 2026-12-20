"""Development controls for an independent grounded inverse of normalized L."""
from fractions import Fraction
from pathlib import Path
import csv
import json
import os
import resource
import sys
import tempfile
import time

import numpy as np
from scipy import sparse
from scipy.linalg import eigh
from scipy.sparse.csgraph import connected_components
from scipy.sparse.linalg import eigsh, splu, LinearOperator

HERE = Path(__file__).resolve().parent
LAB = HERE.parents[1]
sys.path.insert(0, str(LAB))
NS = 0x4e30314e
OUTPUT = Path(os.environ.get("MGREL_N01_OUTPUT", HERE / "numerics"))
OUTPUT.mkdir(parents=True, exist_ok=True)


def incidence(n, edges):
    edges = np.asarray(edges, dtype=int)
    if n < 2 or edges.ndim != 2 or edges.shape[1] != 2 or not len(edges):
        raise ValueError("invalid graph")
    if edges.min() < 0 or edges.max() >= n or np.any(edges[:, 0] == edges[:, 1]):
        raise ValueError("invalid endpoints")
    if len(np.unique(np.sort(edges, axis=1), axis=0)) != len(edges):
        raise ValueError("duplicate edge")
    b = sparse.coo_matrix((np.tile([1., -1.], len(edges)),
                           (edges.ravel(), np.repeat(np.arange(len(edges)), 2))),
                          shape=(n, len(edges))).tocsr()
    lap = (b @ b.T).tocsr()
    degree = lap.diagonal()
    if np.any(degree <= 0):
        raise ValueError("isolated vertex")
    if connected_components(lap, directed=False, return_labels=False) != 1:
        raise ValueError("disconnected graph")
    inv = sparse.diags(1 / np.sqrt(degree))
    norm = (inv @ lap @ inv).tocsr()
    null = np.sqrt(degree / degree.sum())
    return lap, degree, norm, null


def grounded_inverse(norm, null, anchor):
    """Apply P L_ground^-1 P with insertion at the grounded coordinate."""
    keep = np.arange(len(null)) != anchor
    factor = splu(norm[keep][:, keep].tocsc())
    def apply(rhs):
        rhs = np.asarray(rhs).reshape(-1)
        projected = rhs - null * np.dot(null, rhs)
        solution = np.zeros_like(projected)
        solution[keep] = factor.solve(projected[keep])
        return solution - null * np.dot(null, solution)
    return LinearOperator(norm.shape, matvec=apply, rmatvec=apply, dtype=float)


def full_shift(norm, shift, seed, k):
    values, vectors = eigsh(norm, k=k, sigma=shift, which="LM",
                             v0=np.random.default_rng(seed).standard_normal(norm.shape[0]),
                             tol=1e-12, ncv=min(norm.shape[0], max(24, 2*k+1)))
    order = np.argsort(values)
    return values[order], vectors[:, order]


def rational_inertia(lap, degree, threshold):
    """Exact Fraction congruence by one- or two-coordinate pivots."""
    n = len(degree)
    if n > 32:
        raise ValueError("exact control limited to <=32 vertices")
    t = Fraction(float(threshold))
    a = lap.toarray().astype(int)
    matrix = [[Fraction(int(a[i, j])) - (t*int(degree[i]) if i == j else 0)
               for j in range(n)] for i in range(n)]
    neg = zero = 0
    while matrix:
        pivot = next((i for i, row in enumerate(matrix) if row[i]), None)
        if pivot is None:
            pair = next(((i,j) for i in range(len(matrix)) for j in range(i)
                         if matrix[i][j]), None)
            if pair is None:
                zero += len(matrix)
                break
            # Exact 2x2 pivot [[0,b],[b,0]] has one negative eigenvalue.
            i,j = pair
            b = matrix[i][j]
            keep = [k for k in range(len(matrix)) if k not in pair]
            matrix = [[matrix[r][s] -
                       (matrix[r][i]*matrix[j][s] + matrix[r][j]*matrix[i][s])/b
                       for s in keep] for r in keep]
            neg += 1
        else:
            d = matrix[pivot][pivot]
            neg += d < 0
            keep = [k for k in range(len(matrix)) if k != pivot]
            matrix = [[matrix[r][s] - matrix[r][pivot]*matrix[pivot][s]/d
                       for s in keep] for r in keep]
    return int(neg), zero


def gap_check(n, edges):
    lap, degree, norm, null = incidence(n, edges)
    # K2 is too small for a k>=2 sparse eigensolve; exact 2x2 spectrum.
    if n == 2:
        ref = eigh(lap.toarray(), np.diag(degree), eigvals_only=True)
        return dict(status="EXACT_CONTROL", gap=float(ref[1]), dense_gap=float(ref[1]),
                    exact_lower=rational_inertia(lap, degree, 2*(1-1e-6)),
                    exact_upper=rational_inertia(lap, degree, 2*(1+1e-6)))
    k = min(n-1, 8)
    # Dense reference determines multiplicity and guarantees complete small cluster.
    if n <= 256:
        dense_values, dense_vectors = eigh(lap.toarray(), np.diag(degree))
        dense_vectors = np.sqrt(degree)[:, None] * dense_vectors
        multiplicity = int(np.sum(np.isclose(dense_values[1:], dense_values[1], rtol=1e-7, atol=1e-12)))
        dense_gap = float(dense_values[1])
        # Request the whole gap eigenspace and the zero mode.
        k=max(k,min(n-1,multiplicity+1))
    else:
        multiplicity = None
        dense_gap = None
    references = []
    for shift, seed in [(-1e-6, 14), (-1e-4, 17)]:
        values, vectors = full_shift(norm, shift, seed, k)
        references.append((values, vectors))
    inv_runs = []
    for anchor, seed in [(0, 20), (n-1, 21)]:
        inverse = grounded_inverse(norm, null, anchor)
        values, vectors = eigsh(inverse, k=k, which="LA", tol=1e-12,
                                 v0=np.random.default_rng(seed).standard_normal(n),
                                 ncv=min(n,max(24,2*k+1)))
        order = np.argsort(values)[::-1]
        inv_runs.append((1/values[order], vectors[:, order]))
    gap = float(inv_runs[0][0][0])
    checked_modes=min(k,max(2,multiplicity or 1))
    residual = max(float(np.linalg.norm(norm @ vectors[:, i] - vals[i]*vectors[:, i]))
                   for vals, vectors in inv_runs for i in range(checked_modes))
    residual = max(residual, max(float(np.linalg.norm(norm @ vecs[:, i] - vals[i]*vecs[:, i]))
                                 for vals, vecs in references for i in range(min(k,checked_modes+1))))
    null_err = max(abs(float(vals[0])) for vals, vecs in references)
    null_residual = max(float(np.linalg.norm(norm@vecs[:,0] - vals[0]*vecs[:,0]))
                        for vals, vecs in references)
    overlap_error = max(abs(1-abs(float(null@vecs[:,0]))) for vals,vecs in references)
    positive_null_overlap = max(abs(float(null@vecs[:,0])) for vals,vecs in inv_runs)
    checks = [float(vals[1]) for vals,vecs in references] + [float(vals[0]) for vals,vecs in inv_runs]
    if dense_gap is not None:
        checks.append(dense_gap)
    agreement = max(abs(v/gap-1) for v in checks)
    projector = None
    if multiplicity is not None and multiplicity <= k:
        reference = dense_vectors[:, 1:1+multiplicity]
        projector = min(float(np.linalg.svd(reference.T @ vecs[:, :multiplicity],compute_uv=False).min())
                        for vals,vecs in inv_runs)
        # Ordinary solver includes null, so it may not span full multiplicity.
        if multiplicity < k:
            projector = min(projector, *(float(np.linalg.svd(reference.T @ vecs[:, 1:1+multiplicity],
                                                            compute_uv=False).min()) for vals,vecs in references))
    lower = upper = None
    if n <= 32:
        lower = rational_inertia(lap, degree, gap*(1-1e-6))
        upper = rational_inertia(lap, degree, gap*(1+1e-6))
    ok = (gap > 1e-12 and agreement <= 1e-7
          and null_err <= min(1e-12, 1e-4*gap)
          and null_residual <= min(1e-12,1e-4*gap)
          and residual <= min(1e-10, 1e-4*gap) and overlap_error <= 1e-10
          and positive_null_overlap <= 1e-10
          and (projector is None or projector >= 1-1e-7)
          and (lower is None or (lower == (1,0) and upper[0] >= 2 and upper[1] == 0)))
    # Full dense reference can have an eigenspace exceeding k; record explicitly.
    cluster_status = ("NOT_DENSE_CHECKED" if multiplicity is None else
                      "CHECKED" if projector is not None else "WITHHELD_INCOMPLETE_CLUSTER")
    return dict(status="NUMERICALLY_RESOLVED" if ok else "WITHHELD",
                gap=gap, dense_gap=dense_gap, max_gap_rel_error=agreement,
                max_residual=residual, null_value_error=null_err,
                null_residual=null_residual, null_overlap_error=overlap_error,
                positive_null_overlap=positive_null_overlap,
                gap_multiplicity=multiplicity, projector_min_singular=projector,
                projector_status=cluster_status, exact_lower=lower,exact_upper=upper)


def path(n):
    return [(i,i+1) for i in range(n-1)]


def cycle(n):
    return path(n)+[(n-1,0)]


def torus(side):
    return [(i*side+j, i*side+(j+1)%side) for i in range(side) for j in range(side)] + [
        (i*side+j, ((i+1)%side)*side+j) for i in range(side) for j in range(side)]


def hierarchical(root, g):
    rng = np.random.default_rng([NS, 0, root])
    edges = [(0,1)]
    n=2
    for generation in range(g):
        child=[]
        for u,v in edges:
            x,z,w,t=range(n,n+4)
            n+=4
            bit=root if generation == 0 else int(rng.integers(2))
            child.extend([(u,x),(x,z),(z,t),(x,w),(w,t),(t,v)] if bit else
                         [(u,x),(x,v),(x,z),(z,w),(w,t),(t,z)])
        edges=child
    return n,edges


def rewire(n, edges, root, g):
    rng = np.random.default_rng([NS,1,root,g])
    output=[tuple(sorted(e)) for e in edges]
    edge_set=set(output)
    accepted=0
    count=max(1,len(edges)//20)
    for _ in range(100*count):
        i,j=rng.choice(len(output),2,replace=False)
        a,b=output[i]; c,d=output[j]
        if len({a,b,c,d})!=4:
            continue
        if rng.integers(2):
            c,d=d,c
        x,y=tuple(sorted((a,d))),tuple(sorted((c,b)))
        if x in edge_set or y in edge_set:
            continue
        old1,old2=output[i],output[j]
        edge_set.difference_update((old1,old2))
        edge_set.update((x,y))
        output[i],output[j]=x,y
        accepted+=1
        if accepted==count:
            break
    assert np.array_equal(np.bincount(np.asarray(output).ravel(),minlength=n),
                          np.bincount(np.asarray(edges).ravel(),minlength=n))
    return output,accepted


def fixtures():
    yield "K2",2,[(0,1)],2.
    for n in (17,129):
        yield f"path{n}",n,path(n),1-np.cos(np.pi/(n-1))
    for n in (24,96):
        yield f"cycle{n}",n,cycle(n),1-np.cos(2*np.pi/n)
    for n in (32,128):
        yield f"star{n}",n,[(0,i) for i in range(1,n)],1.
    for side in (8,32):
        yield f"torus{side}",side**2,torus(side),(1-np.cos(2*np.pi/side))/2
    edges=[(i,j) for start in (0,12) for i in range(start,start+12)
           for j in range(i+1,start+12)]+[(11,12)]
    yield "barbell24",24,edges,None
    yield "disconnected16",16,cycle(8)+[(a+8,b+8) for a,b in cycle(8)],None
    yield "isolate",17,path(16),None
    for root in (0,1):
        for g in (3,4,5):
            n,e=hierarchical(root,g)
            yield f"synthetic-r{root}-g{g}-base",n,e,None
            r,accepted=rewire(n,e,root,g)
            if accepted != len(e)//20:
                raise RuntimeError("rewire coverage")
            yield f"synthetic-r{root}-g{g}-rewired",n,r,None


def main():
    rows=[]; timing=[]
    for name,n,edges,known in fixtures():
        start=time.perf_counter()
        try:
            result=gap_check(n,edges)
        except (ValueError,RuntimeError,MemoryError) as error:
            result=dict(status="WITHHELD",reason=repr(error))
        if known is not None and "gap" in result:
            result["analytic_gap"]=float(known)
            result["analytic_relative_error"]=abs(result["gap"]/known-1)
            if result["analytic_relative_error"]>1e-7:
                result["status"]="WITHHELD"
        rows.append(dict(fixture=name,n=n,m=len(edges),**result))
        timing.append(dict(fixture=name,seconds=time.perf_counter()-start))
        print(name,result["status"],flush=True,file=sys.stderr)
    return rows,timing


if __name__=="__main__":
    rows,timing=main()
    p=OUTPUT
    (p/"gap-results.json").write_text(json.dumps(rows,indent=2,allow_nan=False)+"\n")
    columns=sorted({key for row in rows for key in row})
    with (p/"admissibility.csv").open("w") as stream:
        writer=csv.DictWriter(stream,lineterminator="\n",fieldnames=["fixture","n","m","status"]+
                              [c for c in columns if c not in {"fixture","n","m","status"}])
        writer.writeheader()
        writer.writerows(rows)
    (p/"timing.json").write_text(json.dumps(dict(rows=timing,peak_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss),indent=2)+"\n")
