"""Finite-volume certificates and independent controls for the radius count."""
import ctypes
from pathlib import Path
import sys

from review import check, emit, graph, np, csr_matrix
from scipy.sparse.csgraph import breadth_first_order, shortest_path

RADII = (8,16,32,64)


def attach(path):
    func = ctypes.CDLL(str(Path(path).resolve())).count_prefix
    pointer = np.ctypeslib.ndpointer
    vector = pointer(np.int32, ndim=1, flags="C_CONTIGUOUS")
    func.argtypes = [ctypes.c_int32,vector,vector,
                     pointer(np.int64, ndim=1, flags="C_CONTIGUOUS"),ctypes.c_int]
    func.restype = ctypes.c_int32
    return func


def sum_balls(func, a, early=True):
    n = a.shape[0]
    check(0 < n <= 223950 and a.shape==(n,n), "graph out of bounds")
    a.check_format(full_check=True)
    total = np.zeros(4,dtype=np.int64)
    used = func(n,a.indptr,a.indices,total,int(early))
    check(0 < used <= n, "BFS allocation failed")
    return used, list(map(int,total))


def center_bound(a):
    # Every ordered pair whose distances to p sum to <=64 is usable.
    n = a.shape[0]
    for p in range(0,n,max(1,n//32)):
        d = shortest_path(a, indices=p, unweighted=True, directed=False, method="D")
        h = np.bincount(d[d<=64].astype(int), minlength=65).astype(np.int64)
        lower = int(h @ h.cumsum()[::-1])
        if 10*lower > n*n:
            return dict(method="center", center=p, ball_32=int(h[:33].sum()),
                        lower_pairs_64=lower, four_radii=False)
    return None


def certify(func, a):
    witness = center_bound(a)
    if witness:
        return witness
    # Relabel by BFS to improve cache locality without changing distances.
    order = breadth_first_order(a,0,directed=False,return_predecessors=False)
    n = a.shape[0]
    check(len(order)==n, "not connected")
    used, totals = sum_balls(func, a[order][:,order].tocsr())
    pairs = totals[-1]+n-used
    check(used==n or 10*pairs>n*n, "invalid negative certificate")
    return dict(method="exact" if used==n else "prefix", sources=used,
                sums=totals, lower_pairs_64=pairs, four_radii=10*pairs<=n*n)


def controls(func):
    for n, kind in [(10,"dense"),(99,"path"),(4096,"path"),(97,"cycle"),
                    (1289,"cycle"),(1290,"cycle"),(1291,"cycle")]:
        d = np.abs(np.arange(n)[:,None]-np.arange(n)[None,:])
        if kind=="cycle":
            d = np.minimum(d,n-d)
        elif kind=="dense":
            d = np.minimum(d,1)
        a = csr_matrix(d==1,dtype=np.int32)
        exact = [int((d<=r).sum()) for r in RADII]
        check(sum_balls(func,a,False)==(n,exact), "all-source mismatch")
        rec = certify(func,a)
        check(rec["lower_pairs_64"]<=exact[-1], "invalid bound")
        check(rec["four_radii"]==(10*exact[-1]<=n*n), "wrong grid decision")
    emit({"controls":7,"status":"PASS"})


if __name__=="__main__":
    func = attach(sys.argv[1])
    if sys.argv[2]=="controls":
        controls(func)
    else:
        emit(certify(func,graph(sys.argv[2])[2]))
