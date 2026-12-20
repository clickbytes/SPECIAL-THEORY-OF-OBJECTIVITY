"""Read-only native release and graph verification for the E7 supplement."""
from pathlib import Path
import hashlib
import json
import sys

import numpy as np
from scipy import sparse
from scipy.sparse.csgraph import connected_components

HERE=Path(__file__).resolve().parent
LAB=HERE.parents[1]
sys.path.insert(0,str(LAB))
import campaign
import mechanisms as mechanisms

PREFIX="MG5-E7-D01-R2-"


def canonical(value):
    return json.dumps(value,sort_keys=True,separators=(",",":"),allow_nan=False).encode("utf-8")


def digest(value):
    return hashlib.sha256(canonical(value)).hexdigest()


def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream,"sha256").hexdigest()


def relative_file(root,relative):
    rel=Path(relative)
    if rel.is_absolute() or ".." in rel.parts:
        raise ValueError(f"unsafe relative path: {relative}")
    candidate=(root/rel).resolve()
    if not candidate.is_relative_to(root) or not candidate.is_file():
        raise ValueError(f"missing or escaped native file: {relative}")
    return candidate


def graph_hash(edges):
    sorted_edges=np.sort(np.asarray(edges,dtype="<i8"),axis=1)
    ordered=sorted_edges[np.lexsort((sorted_edges[:,1],sorted_edges[:,0]))]
    return hashlib.sha256(ordered.tobytes()).hexdigest()


def array_hash(array):
    return hashlib.sha256(np.ascontiguousarray(array).tobytes()).hexdigest()


def check_graph(n,edges):
    if n<2 or edges.ndim!=2 or edges.shape[1]!=2 or not len(edges):
        raise ValueError("invalid graph dimensions")
    if edges.dtype.kind not in "iu" or edges.min()<0 or edges.max()>=n or np.any(edges[:,0]==edges[:,1]):
        raise ValueError("invalid graph endpoints")
    if len(np.unique(np.sort(edges,axis=1),axis=0))!=len(edges):
        raise ValueError("duplicate undirected edge")
    degree=np.bincount(edges.ravel(),minlength=n)
    if np.any(degree<=0):
        raise ValueError("isolated vertex")
    u,v=edges.T
    adjacency=sparse.csr_matrix((np.ones(len(edges)*2,dtype=np.int8),(np.r_[u,v],np.r_[v,u])),
                                 shape=(n,n))
    if connected_components(adjacency,directed=False,return_labels=False)!=1:
        raise ValueError("disconnected graph")
    return degree


class NativeCatalog:
    """Verify immutable native inputs without binding or modifying native globals."""
    def __init__(self,root):
        self.root=Path(root).resolve()
        release_path=relative_file(self.root,"PILOT-RELEASE.json")
        self.release_hash=sha(release_path)
        if self.release_hash!=sha(LAB/"PILOT-RELEASE.json"):
            raise ValueError("native release bytes differ from local frozen release")
        rows,self.release=campaign.validate_release(release_path,campaign.load_plan())
        self.rows={row["id"]:row for row in rows}
        # Verify the external ledger and native runtime source bytes too.
        for item in self.release["ledger_files"]+self.release["inputs"]:
            if sha(relative_file(self.root,item["path"]))!=item["sha256"]:
                raise ValueError("native external input hash mismatch")
        for filename in campaign.RUNTIME_FILES:
            if sha(relative_file(self.root,filename))!=sha(LAB/filename):
                raise ValueError("native external runtime mismatch")
        self.code_hash=self.release["code_sha256"]

    def probe(self,probe_id):
        row=self.rows.get(probe_id)
        if (row is None or row["kind"]!="probe" or "E7" not in row["experiments"]
                or row["task"]["family"]!=50 or row["task"]["grammar"]=="C"):
            raise ValueError("not a released family50 E7 probe ID")
        return row

    def _expected_growth_paths(self,row):
        task=mechanisms.Task(**row["task"])
        folder=Path("data")/task.key
        paths=[]
        for g in range(3,row["gmax"]+1):
            paths.extend([folder/f"g{g}-growth.json",folder/f"sequence-g{g}.npy",
                          folder/f"sequence-g{g}.json"])
            if row["metrics"]=="cheap":
                for tag in ("base","10"):
                    stem=f"g{g}-{tag}"
                    paths.extend([folder/f"{stem}.json",folder/f"{stem}.meta-v1.json"])
                    if g>=6:
                        paths.append(folder/f"{stem}-trap.json")
        # campaign.output_paths includes any NPZ beside these JSON files.
        paths.extend(p.with_suffix(".npz") for p in list(paths)
                     if p.suffix==".json" and (self.root/p.with_suffix(".npz")).is_file())
        return {str(p) for p in paths}

    def verified_growth(self,growth_id):
        row=self.rows.get(growth_id)
        if row is None or row["kind"]!="growth":
            raise ValueError("invalid native growth dependency")
        parents=[self.verified_growth(parent) for parent in row.get("dependencies",[])]
        state_rel=f"state/{hashlib.sha256(growth_id.encode()).hexdigest()}.json"
        path=relative_file(self.root,state_rel)
        before=sha(path)
        state=json.loads(path.read_bytes())
        if (state.get("id")!=growth_id or state.get("task")!=row
                or state.get("status")!="COMPUTED" or state.get("code_sha256")!=self.code_hash):
            raise ValueError("growth dependency is not verified COMPUTED")
        entries=state.get("output_manifest",[])
        mapping={entry["path"]:entry for entry in entries}
        if len(entries)!=len(mapping) or set(mapping)!=self._expected_growth_paths(row):
            raise ValueError("native growth manifest incomplete or noncanonical")
        for rel,entry in mapping.items():
            src=relative_file(self.root,rel)
            if src.stat().st_size!=entry["size"] or sha(src)!=entry["sha256"]:
                raise ValueError(f"native growth artifact mismatch: {rel}")
        if sha(path)!=before:
            raise ValueError("native state changed during verification")
        return dict(id=growth_id,state_path=state_rel,state_sha256=before,
                    output_manifest_sha256=digest(entries),artifacts=mapping,parents=parents)

    def verify_snapshot(self,probe_id,growth=None,*,check_base=True):
        row=self.probe(probe_id)
        task=mechanisms.Task(**row["task"])
        if len(row["dependencies"])!=1:
            raise ValueError("unexpected native probe dependency")
        if growth is None:
            growth=self.verified_growth(row["dependencies"][0])
        if growth["id"]!=row["dependencies"][0]:
            raise ValueError("wrong verified growth dependency")
        g=row["generation"]; tag=row["tag"]
        folder=Path("data")/task.key
        stem=f"g{g}-{tag}"
        paths={name:str(folder/f"{stem}{suffix}") for name,suffix in
               (("snapshot",".npz"),("row",".json"),("metadata",".meta-v1.json"))}
        if any(rel not in growth["artifacts"] for rel in paths.values()):
            raise ValueError("required snapshot absent from native manifest")
        files={name:relative_file(self.root,rel) for name,rel in paths.items()}
        for name,path in files.items():
            if sha(path)!=growth["artifacts"][paths[name]]["sha256"]:
                raise ValueError("native graph input changed after growth verification")
        native_row=json.loads(files["row"].read_text())
        meta=json.loads(files["metadata"].read_text())
        with np.load(files["snapshot"],allow_pickle=False) as data:
            if set(data.files)!={"n","edges"}:
                raise ValueError("unexpected native graph snapshot keys")
            n=int(data["n"])
            if data["edges"].dtype.kind not in "iu":
                raise ValueError("invalid native edge dtype")
            edges=np.asarray(data["edges"],dtype="<i8")
        degree=check_graph(n,edges)
        n0,m0={"single_edge":(2,1),"path_2":(3,2),"triangle":(3,3)}[task.initial_graph]
        count=m0*(6**g-1)//5
        if n!=n0+4*count or len(edges)!=m0*6**g or meta.get("event_index")!=count:
            raise ValueError("native generation graph size mismatch")
        if native_row.get("fraction")!=(0. if tag=="base" else .1):
            raise ValueError("native disturbance fraction mismatch")
        if tag=="10" and not native_row.get("perturbation",{}).get("reached"):
            raise ValueError("native disturbance target not reached")
        graph=graph_hash(edges)
        snapshot_sha=sha(files["snapshot"])
        if (native_row.get("status")!="COMPUTED" or native_row.get("task")!=row["task"]
                or native_row.get("generation")!=g or native_row.get("n")!=n
                or native_row.get("snapshot_sha256")!=snapshot_sha
                or native_row.get("graph_sha256")!=graph):
            raise ValueError("native snapshot row identity mismatch")
        if (meta.get("schema")!="mgrel05.graph-snapshot" or meta.get("schema_version")!=1
                or meta.get("task_id")!=task.key or meta.get("task")!=row["task"]
                or meta.get("generation")!=g or meta.get("n")!=n or meta.get("M")!=len(edges)
                or meta.get("graph_sha256")!=graph or meta.get("native_snapshot_sha256")!=snapshot_sha
                or meta.get("schedule")!=task.schedule or meta.get("initial_graph")!=task.initial_graph):
            raise ValueError("native graph metadata identity mismatch")
        status=meta.get("metadata_status")
        if status=="COMPLETE":
            rel=str(folder/f"{stem}.meta-v1.npz")
            if rel not in growth["artifacts"]:
                raise ValueError("complete metadata payload absent from manifest")
            payload=relative_file(self.root,rel)
            if sha(payload)!=meta.get("metadata_payload_sha256") or sha(payload)!=growth["artifacts"][rel]["sha256"]:
                raise ValueError("native metadata payload mismatch")
            with np.load(payload,allow_pickle=False) as data:
                for key in data.files:
                    if array_hash(data[key])!=meta.get(f"{key}_sha256"):
                        raise ValueError("native metadata array digest mismatch")
                if not np.array_equal(data["edges"],edges) or data["tags"].shape!=(len(edges),):
                    raise ValueError("native metadata edge order or tag shape mismatch")
                if array_hash(data["edges"])!=meta.get("ordered_edges_sha256"):
                    raise ValueError("native metadata ordered edge digest mismatch")
                event_digest=hashlib.sha256("".join(meta[k] for k in ("events_sha256","event_edges_sha256",
                            "event_ages_sha256","event_parent_tags_sha256","event_parent_edges_sha256")).encode()).hexdigest()
                if event_digest!=meta.get("event_history_sha256"):
                    raise ValueError("native metadata event history digest mismatch")
            paths["metadata_payload"]=rel
        elif status!="BLOCKED_TRANSFER" or tag!="10":
            raise ValueError("unrecognized metadata status")
        base_sha=None
        if tag=="10" and check_base:
            base_id=probe_id.rsplit(":",1)[0]+":base"
            base,_,base_degree,base_ref=self.verify_snapshot(base_id,growth,check_base=False)
            if base!=n or not np.array_equal(base_degree,degree):
                raise ValueError("disturbance degree mismatch")
            base_sha=base_ref["snapshot_sha256"]
            if meta.get("source_snapshot_sha256")!=base_sha:
                raise ValueError("disturbance source snapshot identity mismatch")
        refs={name:dict(path=rel,sha256=growth["artifacts"][rel]["sha256"],
                        size=growth["artifacts"][rel]["size"]) for name,rel in paths.items()}
        ref=dict(native_probe_id=probe_id,native_growth_id=growth["id"],
                 native_release_sha256=self.release_hash,native_code_sha256=self.code_hash,
                 growth_state_sha256=growth["state_sha256"],growth_manifest_sha256=growth["output_manifest_sha256"],
                 growth_parent_digests=[[p["id"],p["state_sha256"],p["output_manifest_sha256"]] for p in growth["parents"]],
                 n=n,m=len(edges),generation=g,tag=tag,graph_sha256=graph,
                 snapshot_sha256=snapshot_sha,ordered_edges_sha256=array_hash(edges),
                 metadata_status=status,source_base_snapshot_sha256=base_sha,inputs=refs)
        if sha(relative_file(self.root,growth["state_path"]))!=growth["state_sha256"]:
            raise ValueError("native growth state changed during snapshot verification")
        return n,edges,degree,ref
