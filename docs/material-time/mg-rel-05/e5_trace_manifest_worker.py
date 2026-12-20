"""Synthetic-only manifest builder and sparse trace worker for E5.

This module cannot create a released/family50 manifest. A caller must explicitly
mark each fixture synthetic; real family50 analysis requires a separately
reviewed implementation and frozen amendment.
"""
from __future__ import annotations
import hashlib,json,os,tempfile,platform,sys,time,resource,contextlib
from pathlib import Path
from typing import Any
import numpy as np
from scipy import sparse
import scipy

SCHEMA="mgrel05.e5-trace-manifest"
WORKER_SCHEMA="mgrel05.e5-trace-worker"
PROBES=128
SENSITIVITY_PROBES=32
BOOTSTRAPS=2000
MAX_ROWS=160
MAX_SPARSE_MATVECS=MAX_ROWS*PROBES*512
MAX_CPU_SECONDS=4*60*60
MAX_MEMORY_BYTES=3*1024**3
TIMES=np.asarray([8,12,16,24,32,48,64,96,128,192,256,384,512],int)
RNG_NAMESPACE=20261220

def _environment():
    thread_vars=("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS","NUMEXPR_NUM_THREADS")
    blas=np.__config__.show(mode="dicts")
    return {"python":platform.python_version(),"implementation":platform.python_implementation(),
            "numpy":np.__version__,"scipy":scipy.__version__,"platform":sys.platform,
            "numpy_build_sha256":hashlib.sha256(_canonical_json(blas)).hexdigest(),
            "thread_environment":{k:os.environ.get(k) for k in thread_vars}}

def _fixed_task_selection(task,generation,tag):
    return (int(task.get("family",-1))==50 and task.get("grammar") in ("TD","B") and
        int(task.get("history",-1)) in range(201,209) and int(task.get("root",-1)) in (0,1) and
        int(task.get("q",-1))==50 and int(task.get("epsilon",-1))==25 and
        task.get("kernel")=="candidate" and task.get("schedule")=="uniform_edge" and
        task.get("initial_graph")=="single_edge" and int(generation) in range(3,8) and tag=="base")

def sha256_file(path):
    h=hashlib.sha256()
    with open(path,"rb") as f:
        for block in iter(lambda:f.read(1024*1024),b""):h.update(block)
    return h.hexdigest()

def _canonical_json(value):return json.dumps(value,sort_keys=True,separators=(",",":"),allow_nan=False).encode()

def _edge_hash(edges):
    a=np.asarray(edges,dtype=np.int64)
    return hashlib.sha256(a.tobytes(order="C")).hexdigest()

def _canonical_edges(edges):
    a=np.asarray(edges,dtype=np.int64)
    if a.ndim!=2 or a.shape[1]!=2:raise ValueError("edges must have shape (M,2)")
    b=np.sort(a,axis=1)
    if np.any(b[:,0]==b[:,1]):raise ValueError("self-loop found")
    b=np.unique(b,axis=0)
    return np.ascontiguousarray(b,dtype=np.int64)

def _row_id(task,generation,tag):
    raw=f"{task['history']}|{task['root']}|{task['grammar']}|{generation}|{tag}"
    return "trace-synth-"+hashlib.sha256(raw.encode()).hexdigest()[:20]

def build_synthetic_manifest(rows,manifest_path=None):
    """Hash and validate explicit synthetic snapshot descriptors only."""
    items=[]
    for r in rows:
        if r.get("synthetic") is not True:raise ValueError("only explicitly synthetic snapshot rows are accepted")
        task=r.get("task",{})
        if not _fixed_task_selection(task,r["generation"],r.get("tag","base")):
            raise ValueError("row outside fixed family50-shaped A/B core-cell selection")
        required=("history","root","q","epsilon","kernel","schedule","initial_graph")
        if any(k not in task for k in required):raise ValueError("synthetic task lacks frozen condition/root fields")
        if int(r["generation"]) not in range(3,8):raise ValueError("generation outside fixed E5 g3–g7 scope")
        path=Path(r["snapshot_path"]).resolve()
        with np.load(path,allow_pickle=False) as z:
            if "edges" not in z:raise ValueError("snapshot has no edges array")
            edges=np.asarray(z["edges"],dtype=np.int64)
            n=int(r["n"])
        if np.any(edges<0) or np.any(edges>=n):raise ValueError("edge endpoint outside [0,n)")
        canonical=_canonical_edges(edges)
        if len(canonical)!=len(edges):raise ValueError("parallel or duplicate undirected edges")
        graph_sha=_edge_hash(canonical)
        row=dict(id=_row_id(task,int(r["generation"]),"base"),task=task,generation=int(r["generation"]),tag="base",
            n=n,m=int(len(edges)),snapshot_path=str(path),snapshot_sha256=sha256_file(path),
            ordered_edges_sha256=_edge_hash(np.ascontiguousarray(edges,dtype=np.int64)),
            canonical_graph_sha256=graph_sha,synthetic=True,
            max_sparse_matvecs=int(PROBES*TIMES[-1]),
            estimated_edge_visits=int(PROBES*TIMES[-1]*2*len(edges)),
            raw_probe_curve_bytes=int(2*PROBES*len(TIMES)*8))
        row["source_row_sha256"]=hashlib.sha256(_canonical_json(row)).hexdigest()
        items.append(row)
    ids=[r["id"] for r in items]
    if len(set(ids))!=len(ids):raise ValueError("duplicate synthetic row IDs")
    expected={(h,root,g,grammar) for h in range(201,209) for root in (0,1) for g in range(3,8) for grammar in ("TD","B")}
    actual={(int(x["task"]["history"]),int(x["task"]["root"]),int(x["generation"]),x["task"]["grammar"]) for x in items}
    body=dict(schema=SCHEMA,schema_version=1,scope="SYNTHETIC_ONLY",manifest_status="NOT_RELEASED",
        release_id=None,family=50,grammars=["TD","B"],protocol_aliases={"TD":"A"},tag="base",probe_count=PROBES,
        selection=dict(histories=list(range(201,209)),roots=[0,1],generations=list(range(3,8)),grammars=["TD","B"],protocol_aliases={"TD":"A"},
            q=50,epsilon=25,kernel="candidate",schedule="uniform_edge",initial_graph="single_edge",tag="base"),
        selection_complete=actual==expected,selection_expected_rows=len(expected),selection_present_rows=len(actual),
        nested_sensitivity_count=SENSITIVITY_PROBES,times=TIMES.tolist(),environment=_environment(),rows=items,
        budget=dict(row_count=len(items),max_sparse_matvecs_total=int(sum(x["max_sparse_matvecs"] for x in items)),
                    estimated_edge_visits_total=int(sum(x["estimated_edge_visits"] for x in items)),
                    row_cap=MAX_ROWS,sparse_matvec_cap=MAX_SPARSE_MATVECS,cpu_seconds_cap=MAX_CPU_SECONDS,
                    memory_bytes_cap=MAX_MEMORY_BYTES,thread_cap=1),
        builder_policy="synthetic-only fixture manifest; never a family50 release manifest")
    body["manifest_sha256"]=hashlib.sha256(_canonical_json(body)).hexdigest()
    if manifest_path is not None:_write_atomic_json(Path(manifest_path),body)
    return body

def _verify_manifest(manifest,allow_partial_test=False):
    if manifest.get("schema")!=SCHEMA or manifest.get("scope")!="SYNTHETIC_ONLY" or manifest.get("manifest_status")!="NOT_RELEASED":
        raise ValueError("worker accepts only unreleased synthetic manifests")
    body=dict(manifest);claimed=body.pop("manifest_sha256",None)
    if claimed!=hashlib.sha256(_canonical_json(body)).hexdigest():raise ValueError("manifest checksum mismatch")
    if manifest.get("probe_count")!=PROBES or manifest.get("nested_sensitivity_count")!=SENSITIVITY_PROBES or manifest.get("times")!=TIMES.tolist():
        raise ValueError("fixed protocol scope mismatch")
    if manifest.get("environment")!=_environment():raise ValueError("pinned numerical environment mismatch")
    if not manifest.get("selection_complete") and not allow_partial_test:
        raise ValueError("partial manifest is refused outside explicit synthetic test mode")
    budget=manifest.get("budget",{})
    if int(budget.get("row_count",MAX_ROWS+1))>MAX_ROWS or int(budget.get("max_sparse_matvecs_total",MAX_SPARSE_MATVECS+1))>MAX_SPARSE_MATVECS:
        raise ValueError("manifest exceeds fixed row or sparse-matvec budget")
    thread_env=manifest["environment"].get("thread_environment",{})
    if any(v not in (None,"1") for v in thread_env.values()):raise ValueError("thread environment exceeds single-thread cap")

def _key_words(row,domain):
    key=f"E5-TRACE-v1|{domain}|{row['id']}|{row['task']['history']}|{row['task']['root']}|{row['task']['grammar']}|{row['generation']}|{row['tag']}".encode()
    digest=hashlib.sha256(key).digest()
    words=np.frombuffer(digest[:16],dtype="<u4").astype(int).tolist()
    return [RNG_NAMESPACE,*words]

def _symmetric_normalized_adjacency(n,edges):
    e=np.asarray(edges,dtype=np.int64)
    u=np.r_[e[:,0],e[:,1]];v=np.r_[e[:,1],e[:,0]]
    A=sparse.coo_matrix((np.ones(len(u)),(u,v)),shape=(n,n)).tocsr();A.sum_duplicates()
    degree=np.asarray(A.sum(axis=1)).ravel()
    if np.any(degree<=0):raise ValueError("isolated vertex not supported by normalized walk")
    inv=sparse.diags(1/np.sqrt(degree));S=(inv@A@inv).tocsr()
    return S,degree

def _slope_ds(times,curve,mask):
    t=np.asarray(times,float)[mask];p=np.asarray(curve,float)[mask]
    if len(t)<4 or np.any(~np.isfinite(p)) or np.any(p<=0):return None
    return float(-2*np.polyfit(np.log(t),np.log(p),1)[0])

def _trace_curves(S,degree,words):
    n=S.shape[0];pi=degree/float(degree.sum());rng=np.random.default_rng(np.random.SeedSequence(words))
    probes=rng.choice(np.asarray([-1.,1.]),size=(PROBES,n)); wanted={int(t):i for i,t in enumerate(TIMES)}
    uniform=np.empty((PROBES,len(TIMES)));stationary=np.empty_like(uniform)
    for i,z in enumerate(probes):
        v=z.copy()
        for t in range(1,int(TIMES[-1])+1):
            v=S@v
            j=wanted.get(t)
            if j is not None:
                uniform[i,j]=float(z@v/n)
                stationary[i,j]=float((pi*z)@v)
    return uniform,stationary,hashlib.sha256(np.ascontiguousarray(probes).tobytes()).hexdigest(),hashlib.sha256(np.ascontiguousarray(probes[:SENSITIVITY_PROBES]).tobytes()).hexdigest()

def _summary(curves,n,bootstrap_words):
    time_mask=TIMES>=8
    mean32=curves[:SENSITIVITY_PROBES].mean(axis=0);mean128=curves.mean(axis=0)
    # Apply one predeclared threshold rule, instantiated once from the primary
    # 128-probe mean, to the nested32 estimate and every bootstrap draw.
    fixed_mask=time_mask&(mean128>=10/n)
    ds32=_slope_ds(TIMES,mean32,fixed_mask);ds128=_slope_ds(TIMES,mean128,fixed_mask)
    boot_rng=np.random.default_rng(np.random.SeedSequence(bootstrap_words))
    boot_ds=[];boot_ds_reselected=[];boot_mask_points=[];boot_curves=[];boot_rmse=[]
    for ix in boot_rng.integers(0,PROBES,size=(BOOTSTRAPS,PROBES)):
        curve=curves[ix].mean(axis=0)
        value=_slope_ds(TIMES,curve,fixed_mask)
        if value is not None:boot_ds.append(value)
        replicate_mask=time_mask&(curve>=10/n)
        boot_mask_points.append(int(replicate_mask.sum()))
        selected_value=_slope_ds(TIMES,curve,replicate_mask)
        if selected_value is not None:boot_ds_reselected.append(selected_value)
        boot_curves.append(curve)
        if fixed_mask.any():boot_rmse.append(float(np.sqrt(np.mean(((curve[fixed_mask]-mean128[fixed_mask])/mean128[fixed_mask])**2))))
    boot_curves=np.asarray(boot_curves)
    curve_ci=(np.quantile(boot_curves,[.025,.975],axis=0).T.tolist() if len(boot_curves) else None)
    return dict(mean32=mean32.tolist(),mean128=mean128.tolist(),probe_standard_error=(curves.std(axis=0,ddof=1)/np.sqrt(PROBES)).tolist(),
        mask32=fixed_mask.tolist(),mask128=fixed_mask.tolist(),mask_source="predeclared t>=8 and full128 mean return>=10/N; same mask for nested32 and all bootstrap draws",
        valid_points_32=int(fixed_mask.sum()),valid_points_128=int(fixed_mask.sum()),
        ds32=ds32,ds128=ds128,ds_status="COMPUTED" if ds128 is not None else "UNRESOLVED_FEWER_THAN_FOUR_FIXED_POINTS",
        return_probe_bootstrap=dict(replicates=BOOTSTRAPS,conditioning="fixed mask from full128 mean; no per-replicate mask reselection",
            mean_curve_ci95_by_time=curve_ci,
            relative_rmse_vs_full128_mean_ci95=(np.quantile(boot_rmse,[.025,.975]).tolist() if boot_rmse else None),
            relative_rmse_mean=float(np.mean(boot_rmse)) if boot_rmse else None),
        ds_probe_bootstrap=dict(replicates=BOOTSTRAPS,valid=int(len(boot_ds)),ci95=(np.quantile(boot_ds,[.025,.975]).tolist() if boot_ds else None),
            resampling_unit="Rademacher probes within this fixed graph; separate from history uncertainty",
            conditioning="fixed full128 protocol threshold mask; conditional interval"),
        ds_probe_bootstrap_mask_reselected=dict(replicates=BOOTSTRAPS,valid=int(len(boot_ds_reselected)),
            unresolved=int(BOOTSTRAPS-len(boot_ds_reselected)),ci95=(np.quantile(boot_ds_reselected,[.025,.975]).tolist() if boot_ds_reselected else None),
            valid_points_quantiles=(np.quantile(boot_mask_points,[.025,.5,.975]).tolist() if boot_mask_points else None),
            resampling_unit="Rademacher probes; reapply fixed t>=8 and P>=10/N rule within each replicate",
            interpretation="includes probe-driven mask-selection variation; unresolved draws remain counted"))

def _paired_probe_difference(uniform,stationary,n,bootstrap_words):
    # One shared trajectory resample is used for both measures in each replicate.
    m_u=TIMES>=8;m_s=TIMES>=8
    mean_u=uniform.mean(axis=0);mean_s=stationary.mean(axis=0)
    m_u &= mean_u>=10/n;m_s &= mean_s>=10/n
    rng=np.random.default_rng(np.random.SeedSequence(bootstrap_words));diffs=[]
    for ix in rng.integers(0,PROBES,size=(BOOTSTRAPS,PROBES)):
        u=_slope_ds(TIMES,uniform[ix].mean(axis=0),m_u);s=_slope_ds(TIMES,stationary[ix].mean(axis=0),m_s)
        if u is not None and s is not None:diffs.append(s-u)
    return dict(status="COMPUTED" if diffs else "UNRESOLVED",paired_probe_trajectories=True,
        resampling_unit="same Rademacher probe indices for uniform and stationary curves",
        uniform_mask=m_u.tolist(),stationary_mask=m_s.tolist(),
        replicates=BOOTSTRAPS,valid=len(diffs),difference_stationary_minus_uniform_ci95=(np.quantile(diffs,[.025,.975]).tolist() if diffs else None))

def _payload_hash(payload):return hashlib.sha256(_canonical_json(payload)).hexdigest()

def _write_atomic_json(path,value):
    path.parent.mkdir(parents=True,exist_ok=True)
    raw=(json.dumps(value,sort_keys=True,indent=2,allow_nan=False)+"\n").encode()
    fd,tmp=tempfile.mkstemp(prefix=f".{path.name}.",suffix=".tmp",dir=path.parent)
    try:
        with os.fdopen(fd,"wb") as f:f.write(raw);f.flush();os.fsync(f.fileno())
        os.replace(tmp,path)
        try:
            dfd=os.open(path.parent,os.O_DIRECTORY);os.fsync(dfd);os.close(dfd)
        except (AttributeError,OSError):pass
    except Exception:
        try:os.unlink(tmp)
        except FileNotFoundError:pass
        raise

def _load_output(path):
    envelope=json.loads(path.read_text());payload=envelope.get("payload");claimed=envelope.get("payload_sha256")
    if not isinstance(payload,dict) or claimed!=_payload_hash(payload):raise ValueError("existing output checksum mismatch")
    return payload,claimed

def _verify_row_source(row):
    if row.get("synthetic") is not True or not _fixed_task_selection(row.get("task",{}),row.get("generation",-1),row.get("tag")):
        raise ValueError("row outside synthetic fixed family50-shaped core-cell selection")
    source=dict(row);claimed=source.pop("source_row_sha256",None)
    if claimed!=hashlib.sha256(_canonical_json(source)).hexdigest():raise ValueError("source row checksum mismatch")
    if int(row.get("max_sparse_matvecs",-1))!=PROBES*int(TIMES[-1]):raise ValueError("row preflight cost mismatch")
    if int(row.get("estimated_edge_visits",-1))!=PROBES*int(TIMES[-1])*2*int(row["m"]):raise ValueError("row preflight edge-visit cost mismatch")
    if sha256_file(row["snapshot_path"])!=row["snapshot_sha256"]:raise ValueError("snapshot file hash mismatch")
    with np.load(row["snapshot_path"],allow_pickle=False) as z:edges=np.asarray(z["edges"],dtype=np.int64)
    if len(edges)!=row["m"] or np.any(edges<0) or np.any(edges>=row["n"]):raise ValueError("snapshot edge count/range mismatch")
    if _edge_hash(np.ascontiguousarray(edges))!=row["ordered_edges_sha256"]:raise ValueError("ordered edge hash mismatch")
    if _edge_hash(_canonical_edges(edges))!=row["canonical_graph_sha256"]:raise ValueError("canonical graph hash mismatch")
    return edges

def _run_row(row,output_path,manifest_sha256):
    out=Path(output_path)
    _verify_row_source(row)
    worker_hash=sha256_file(Path(__file__).resolve())
    if out.exists():
        old,oldsha=_load_output(out)
        if (old.get("row_id")==row["id"] and old.get("manifest_sha256")==manifest_sha256 and
            old.get("snapshot_sha256")==row["snapshot_sha256"] and old.get("source_row_sha256")==row["source_row_sha256"] and
            old.get("worker_source_sha256")==worker_hash):
            return {"status":"ALREADY_COMPLETE","payload_sha256":oldsha}
        raise ValueError("existing output provenance mismatch; refusing overwrite")
    edges=_verify_row_source(row)
    words=_key_words(row,"probe-rademacher");boot_words=_key_words(row,"paired-probe-bootstrap")
    S,degree=_symmetric_normalized_adjacency(row["n"],edges)
    u,s,stream_hash,nested_hash=_trace_curves(S,degree,words)
    payload=dict(schema=WORKER_SCHEMA,schema_version=1,scope="SYNTHETIC_ONLY",row_id=row["id"],
        task=row["task"],generation=row["generation"],tag=row["tag"],n=row["n"],m_undirected=row["m"],
        manifest_sha256=manifest_sha256,source_row_sha256=row["source_row_sha256"],
        snapshot_sha256=row["snapshot_sha256"],ordered_edges_sha256=row["ordered_edges_sha256"],
        canonical_graph_sha256=row["canonical_graph_sha256"],probe_count=PROBES,nested_sensitivity_count=SENSITIVITY_PROBES,
        probe_seed_words=words,probe_seed_domain="E5-TRACE-v1|probe-rademacher",probe_stream_sha256=stream_hash,
        probe_order="row-major probe index 0..127; nested32 is the byte-identical prefix 0..31",
        nested32_probe_stream_sha256=nested_hash,bootstrap_seed_words=boot_words,
        bootstrap_seed_domain="E5-TRACE-v1|paired-probe-bootstrap",times=TIMES.tolist(),
        row_preflight=dict(max_sparse_matvecs=row["max_sparse_matvecs"],estimated_edge_visits=row["estimated_edge_visits"],
            raw_probe_curve_bytes=row["raw_probe_curve_bytes"]),environment=_environment(),
        uniform_source=_summary(u,row["n"],boot_words),stationary_weighted=_summary(s,row["n"],boot_words),
        paired_probe_trajectory_difference=_paired_probe_difference(u,s,row["n"],boot_words),
        raw_probe_curves_uniform=u.tolist(),raw_probe_curves_stationary=s.tolist(),
        estimator="Rademacher z^T S^t z/N and z^T diag(pi) S^t z; symmetric normalized sparse adjacency",
        uncertainty="within-graph probe bootstrap only; no history aggregation in this synthetic worker")
    payload["worker_source_sha256"]=worker_hash
    digest=_payload_hash(payload);_write_atomic_json(out,{"payload":payload,"payload_sha256":digest})
    return {"status":"COMPUTED","payload_sha256":digest}

def _memory_cap():
    @contextlib.contextmanager
    def manager():
        soft,hard=resource.getrlimit(resource.RLIMIT_AS);target=min(MAX_MEMORY_BYTES,hard if hard!=resource.RLIM_INFINITY else MAX_MEMORY_BYTES)
        changed=soft==resource.RLIM_INFINITY or soft>target
        if changed:resource.setrlimit(resource.RLIMIT_AS,(target,hard))
        try:yield target
        finally:
            if changed:resource.setrlimit(resource.RLIMIT_AS,(soft,hard))
    return manager()

def run_row(manifest,row_id,output_path,allow_partial_test=False):
    _verify_manifest(manifest,allow_partial_test=allow_partial_test)
    matches=[r for r in manifest["rows"] if r["id"]==row_id]
    if len(matches)!=1:raise ValueError("row id is absent or duplicated in verified manifest")
    with _memory_cap():return _run_row(matches[0],output_path,manifest["manifest_sha256"])

def run_manifest(manifest,output_dir,allow_partial_test=False):
    _verify_manifest(manifest,allow_partial_test=allow_partial_test);outdir=Path(output_dir);results=[];start=time.process_time()
    for row in manifest["rows"]:
        if time.process_time()-start>MAX_CPU_SECONDS:raise TimeoutError("fixed total CPU-time cap exceeded")
        results.append({"row_id":row["id"],**run_row(manifest,row["id"],outdir/(row["id"]+".json"),allow_partial_test=allow_partial_test)})
    if time.process_time()-start>MAX_CPU_SECONDS:raise TimeoutError("fixed total CPU-time cap exceeded")
    return results
