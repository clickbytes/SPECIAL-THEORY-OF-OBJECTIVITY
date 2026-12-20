"""Integrity, restart and containment regressions for the separate E7 supplement."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import uuid

import numpy as np
import pytest

import supplement as s
from native import NativeCatalog,LAB,canonical,digest,sha,check_graph,graph_hash
from corrected import propagate,uniform_vertex

PROBE="probe:f50-h201-r0-q05000-a02500-b02500-TD-candidate:g3:base"


@pytest.fixture
def scratch(tmp_path):
    root=tmp_path/"supplement"
    root.mkdir()
    for name in ("state","results","attempts","logs"):
        (root/name).mkdir()
    n=17
    words=[42]
    ids=dict(uniform=uniform_vertex(n,words),central=8,peripheral=0)
    identity=dict(schema=s.SCHEMA,code_sha256="code",seed_words=words,source_ids=ids,
                  config=s.CONFIG,native=dict(native_probe_id=PROBE,n=n),source_reference={})
    task=dict(id=s.PREFIX+digest(identity),identity=identity)
    observation,_=propagate(n,[(i,i+1) for i in range(n-1)],words,source_override=ids)
    return root,task,observation


def new_result(root,task,observation,attempt=None):
    attempt=attempt or uuid.uuid4().hex
    s.state_payload(root,task,"manifest","RUNNING",attempt)
    checksum=s.write_result(root,task,"manifest",attempt,observation,1.,123)
    return attempt,checksum


def test_computed_and_corrupt_result_retained(scratch):
    root,task,observation=scratch
    attempt,checksum=new_result(root,task,observation)
    s.state_payload(root,task,"manifest","COMPUTED",attempt,result_sha256=checksum)
    assert s.inspect_state(root,task,"manifest")["status"]=="COMPUTED"
    state,result,sidecar=s.locations(root,task)
    result.write_bytes(b"corrupted bytes")
    assert s.inspect_state(root,task,"manifest")["status"]=="CORRUPT"
    s.archive_records(root,task)
    assert not result.exists() and not state.exists()
    archived=list((root/"attempts"/task["id"]).glob("*/*"))
    assert any(p.read_bytes()==b"corrupted bytes" for p in archived)
    attempt2,checksum=new_result(root,task,observation)
    assert attempt2!=attempt
    s.state_payload(root,task,"manifest","COMPUTED",attempt2,result_sha256=checksum)
    assert s.inspect_state(root,task,"manifest")["status"]=="COMPUTED"


def test_interrupted_subprocess_result_commit_recovery(scratch,tmp_path):
    root,task,observation=scratch
    payload=tmp_path/"input.json"
    payload.write_bytes(canonical(dict(task=task,observation=observation)))
    script="""
import json,os,sys,uuid
from pathlib import Path
import supplement as s
root=Path(sys.argv[1]); payload=json.loads(Path(sys.argv[2]).read_bytes())
task=payload["task"]; attempt=uuid.uuid4().hex
s.state_payload(root,task,"manifest","RUNNING",attempt)
s.write_result(root,task,"manifest",attempt,payload["observation"],1.,123)
os._exit(79)
"""
    proc=subprocess.run([sys.executable,"-c",script,str(root),str(payload)],cwd=s.HERE)
    assert proc.returncode==79
    state,result,_=s.locations(root,task)
    old_hash=sha(result)
    assert s.inspect_state(root,task,"manifest")["status"]=="RECOVERABLE"
    s.recover(root,task,"manifest")
    assert sha(result)==old_hash
    assert s.inspect_state(root,task,"manifest")["status"]=="COMPUTED"
    assert s.validate_state(root,task,"manifest")["recovered"] is True
    assert list((root/"attempts"/task["id"]).glob("*/*.json"))


def test_missing_checksum_and_bad_state(scratch):
    root,task,observation=scratch
    new_result(root,task,observation)
    state,result,checksum=s.locations(root,task)
    state.write_text("invalid json")
    assert s.inspect_state(root,task,"manifest")["status"]=="RECOVERABLE"
    checksum.unlink()
    assert s.inspect_state(root,task,"manifest")["status"]=="CORRUPT"


def test_invalid_result_payload_even_rehashed(scratch):
    root,task,observation=scratch
    new_result(root,task,observation)
    _,result,sidecar=s.locations(root,task)
    payload=json.loads(result.read_bytes())
    payload["observation"]["sources"]["uniform"]["heat"][0]["mass_check"]["relative_mass_error"]=.01
    s.atomic_json(result,payload)
    sidecar.write_text(sha(result)+"\n")
    assert s.inspect_state(root,task,"manifest")["status"]=="CORRUPT"


def test_lock_and_path_containment(scratch,tmp_path):
    root,task,_=scratch
    with s.lock(root):
        assert s.writer_active(root)
        with pytest.raises(RuntimeError,match="writer"):
            with s.lock(root):
                pass
    assert not s.writer_active(root)
    native=tmp_path/"native"; native.mkdir()
    with pytest.raises(ValueError,match="independent"):
        s.safe_workspace(native/"results",native)
    with pytest.raises(ValueError,match="independent"):
        s.safe_workspace(tmp_path,native)
    state,_,_=s.locations(root,task)
    state.write_text("corrupt")
    (root/"attempts"/task["id"]).symlink_to(native,target_is_directory=True)
    with pytest.raises(ValueError,match="unsafe attempt"):
        s.archive_records(root,task)
    assert not list(native.iterdir())


class FakeCatalog:
    def __init__(self,root):
        self.root=Path(root).resolve()
        self.release_hash="test-release"
        self.changed=False

    def probe(self,probe):
        if probe!=PROBE:
            raise ValueError("unreleased probe")

    def verify_snapshot(self,probe):
        self.probe(probe)
        n=17; edges=np.array([(i,i+1) for i in range(n-1)])
        ref=dict(native_probe_id=PROBE,native_release_sha256=self.release_hash,n=n,
                 graph_sha256=("changed" if self.changed else graph_hash(edges)),snapshot_sha256="snap")
        return n,edges,check_graph(n,edges),ref


def test_plan_identity_manifest_config_revision_and_stale_sources(tmp_path,monkeypatch):
    monkeypatch.setattr(s,"NativeCatalog",FakeCatalog)
    native=tmp_path/"native"; native.mkdir()
    first=tmp_path/"first"; second=tmp_path/"second"
    a=s.plan(native,first,[PROBE],7)
    assert s.plan(native,first,[PROBE],7)==a
    b=s.plan(native,second,[PROBE],7)
    assert a["ids"]==b["ids"]
    c=s.plan(native,tmp_path/"third",[PROBE],8)
    assert a["ids"]!=c["ids"]
    header,tasks,manifest_sha,cat=s.checked_catalog(first)
    s.verify_input(cat,tasks[0],review_sources=True)
    cat.changed=True
    with pytest.raises(ValueError,match="provenance changed"):
        s.verify_input(cat,tasks[0])
    with pytest.raises(ValueError,match="differs"):
        s.plan(native,first,[PROBE],9)
    original=s.code_manifest
    monkeypatch.setattr(s,"code_manifest",lambda:dict(changed=True))
    with pytest.raises(ValueError,match="code/config"):
        s.read_manifest(first)
    monkeypatch.setattr(s,"code_manifest",original)
    header["config"]=dict(header["config"],times=[42])
    s.atomic_json(first/"manifest.json",header)
    (first/"manifest.sha256").write_text(sha(first/"manifest.json")+"\n")
    with pytest.raises(ValueError,match="code/config"):
        s.read_manifest(first)


def test_native_growth_artifact_tamper_and_wrong_revision(tmp_path):
    cat=NativeCatalog.__new__(NativeCatalog)
    cat.root=tmp_path
    cat.code_hash="expected-native-code"
    task=dict(family=50,history=201,root=0,q=50,a=25,b=25,kernel="candidate",match_kernel=None,grammar="TD")
    identifier="grow:f50-h201-r0-q05000-a02500-b02500-TD-candidate"
    row=dict(id=identifier,kind="growth",task=task,dependencies=[],metrics="cheap",gmax=3)
    cat.rows={identifier:row}
    paths=cat._expected_growth_paths(row)
    for name in paths:
        path=tmp_path/name
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_text(name)
    artifacts=[dict(path=name,sha256=sha(tmp_path/name),size=(tmp_path/name).stat().st_size)
               for name in sorted(paths)]
    state=dict(id=identifier,task=row,status="COMPUTED",code_sha256=cat.code_hash,output_manifest=artifacts)
    rel=tmp_path/"state"/(hashlib.sha256(identifier.encode()).hexdigest()+".json")
    rel.parent.mkdir()
    s.atomic_json(rel,state)
    assert cat.verified_growth(identifier)["state_sha256"]==sha(rel)
    chosen=next(iter(paths))
    (tmp_path/chosen).write_text("wrong")
    with pytest.raises(ValueError,match="artifact mismatch"):
        cat.verified_growth(identifier)
    state["code_sha256"]="wrong"
    s.atomic_json(rel,state)
    with pytest.raises(ValueError,match="not verified"):
        cat.verified_growth(identifier)


def test_native_release_rejects_blind_and_graph_controls():
    cat=NativeCatalog(LAB)
    assert cat.probe(PROBE)["kind"]=="probe"
    for probe in (PROBE.replace("f50","f51"),PROBE.replace("f50","f52"),PROBE.replace("TD","C")):
        with pytest.raises(ValueError,match="not a released"):
            cat.probe(probe)
    with pytest.raises(ValueError,match="disconnected"):
        check_graph(4,np.array([[0,1],[2,3]]))
    with pytest.raises(ValueError,match="duplicate"):
        check_graph(2,np.array([[0,1],[1,0]]))
