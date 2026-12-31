"""MG5-H202-OFFLINE-02. Compute all source bits, then audit native sample."""
import ctypes
from pathlib import Path
import sys
import tempfile
import subprocess

from review import CASES, HERE, check, emit, engine, graph, np
from scipy.sparse.csgraph import reverse_cuthill_mckee


def attach(path):
    func = ctypes.CDLL(str(Path(path).resolve())).bitsums
    vec = np.ctypeslib.ndpointer(np.int32,ndim=1,flags="C_CONTIGUOUS")
    func.argtypes = [ctypes.c_int32,vec,vec,vec,
                     np.ctypeslib.ndpointer(np.int64, ndim=1, flags="C_CONTIGUOUS"),ctypes.POINTER(ctypes.c_int32)]
    func.restype = ctypes.c_int
    return func


def sum_bits(func, a, sizes=None):
    a.check_format(full_check=True)
    n = a.shape[0]
    check(0<n<=223950 and a.shape==(n,n), "graph dimensions")
    order = np.ascontiguousarray(reverse_cuthill_mckee(a,symmetric_mode=True),dtype=np.int32)
    check(np.array_equal(np.sort(order),np.arange(n)), "origin order")
    sums = np.zeros(4,dtype=np.int64)
    ptr = None
    if sizes is not None:
        check(sizes.shape==(n,) and sizes.dtype==np.int32 and sizes.flags.c_contiguous
              and sizes.flags.writeable, "size vector layout")
        ptr = sizes.ctypes.data_as(ctypes.POINTER(ctypes.c_int32))
    check(func(n,a.indptr,a.indices,order,sums,ptr)==1,"bitset allocation")
    if sizes is not None:
        check(sizes.min()>0 and sizes.max()<=n and sizes.sum()==sums[-1],"source totals")
    return list(map(int,sums))


def controls(func):
    from scipy.sparse import csr_matrix
    for n, kind in [(10,"dense"),(99,"path"),(4096,"path"),(97,"cycle"),
                    (1289,"cycle"),(1290,"cycle"),(1291,"cycle")]:
        d = np.abs(np.arange(n)[:,None]-np.arange(n)[None,:])
        if kind=="cycle":
            d = np.minimum(d,n-d)
        elif kind=="dense":
            d = np.minimum(d,1)
        a = csr_matrix(d==1,dtype=np.int32)
        exact = [int((d<=r).sum()) for r in (8,16,32,64)]
        sizes = np.zeros(n,dtype=np.int32)
        check(sum_bits(func,a,sizes)==exact, "bitset mismatch")
        check(np.array_equal(sizes,(d<=64).sum(axis=1)), "source sizes")
    emit({"controls":7,"status":"PASS"})


def measure(func, case, generation, history=202, sizes=None):
    n, edges, a, receipt = graph(case, generation, history)
    grammar, root, tag = CASES[case]
    f = engine()
    task = f.engine.mechanisms.Task(family=50, history=history, root=root, grammar=grammar)
    scaling = f.engine.scaling
    check(scaling.SOURCES==32 and list(scaling.RADII[:4])==[8,16,32,64],"native settings")
    rng = scaling._rng(task,generation,tag)
    sources = np.sort(rng.choice(n,32,replace=False))
    adj = scaling._adjacency(n,edges)
    sampled = scaling._ball_counts(adj,sources,scaling.RADII[:4])
    total = sum_bits(func, a, sizes)
    if sizes is not None:
        check(sizes[sources].sum()==sampled[-1]*32, "sample vs bitset")
    return dict(graph=receipt["graph"], snapshot=receipt["snapshot"], n=n,
                sums=total, pass_exact=bool(10*total[-1]<=n*n),
                sample_sums=list(map(int,sampled*32)),
                pass_sample=bool(10*sampled[-1]<=n))


def replay():
    out = {}
    with tempfile.TemporaryDirectory() as tmp:
        binary = Path(tmp)/"bitballs.so"
        subprocess.run(["cc","-O3","-std=c11","-Wall","-Wextra","-Werror",
                        "-fPIC","-shared",HERE/"bitballs.c","-o",binary],check=True)
        def run(*args):
            import json
            return json.loads(subprocess.check_output(
                [sys.executable,"-B",__file__,binary,*args],text=True,timeout=180))
        check(run("controls")=={"controls":7,"status":"PASS"},"bitset controls")
        for generation in ("6","7"):
            for case in CASES:
                name = "g"+generation+"-"+case
                print(name,file=sys.stderr,flush=True)
                try:
                    out[name] = run(case,generation)
                except (subprocess.SubprocessError,ValueError) as err:
                    out[name] = dict(status="HOLD",reason=type(err).__name__)
    emit(out)


if __name__=="__main__":
    if len(sys.argv)==1:
        replay()
    else:
        func = attach(sys.argv[1])
        if sys.argv[2]=="controls":
            controls(func)
        else:
            emit(measure(func,sys.argv[2],int(sys.argv[3])))
