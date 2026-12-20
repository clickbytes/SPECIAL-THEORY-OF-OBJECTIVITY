"""Integrity and recovery controls for the separate full-probe executor."""
from copy import deepcopy
import json
from pathlib import Path
import uuid

import numpy as np
import pytest

import executor as ex
from test_coverage import fake_inputs
from coverage_mapping import uniform_vertex


@pytest.fixture
def held(tmp_path):
    proposal=next(p for p in ex.projection()[0] if p["generation"]==3 and p["tag"]=="base"
                  and p["initial_graph"]=="single_edge")
    refs=fake_inputs(proposal)
    words=[123]
    policy=dict(policy="baseline_paired_seeded_uniform",baseline_graph_sha256="b"*64,
                baseline_snapshot_sha256="a"*64,seed_words=words,
                source_ids=dict(uniform=uniform_vertex(174,words),central=0,peripheral=1))
    task=ex.final_identity(proposal,refs,policy,"f"*64)
    identity=task["identity"]
    record=dict(status="COMPUTED",n=174,m=216,seed_words=identity["native_e5_seed_words"],
                source_graph_sha256="b"*64,snapshot_sha256="a"*64,return_probability=[],
                msd_graph_distance=[],stationary_weighted={},fits={},
                E6={"relaxation":{"status":"WITHHELD_INDEX"}},propagation={},growing_dynamics={},
                corrected_propagation={"status":"HELD_PROPAGATION"})
    for name in ("state","results","attempts","logs"):
        (tmp_path/name).mkdir()
    return tmp_path,task,"3"*64,record


def test_interrupted_result_recovery_and_corruption(held):
    root,task,manifest,record=held
    attempt=uuid.uuid4().hex
    ex.write_state(root,task,manifest,"RUNNING",attempt)
    assert ex.inspect(root,task,manifest)["status"]=="INTERRUPTED"
    status,checksum=ex.write_result(root,task,manifest,attempt,record,1,1)
    assert status=="COMPUTED_WITH_HELD"
    assert ex.inspect(root,task,manifest)["status"]=="RECOVERABLE"
    ex.recover(root,task,manifest)
    assert ex.inspect(root,task,manifest)==dict(status=status,result_sha256=checksum)
    state,path,side=ex.paths(root,task)
    assert ex.sha(path)==checksum
    with pytest.raises(ValueError):
        ex.write_result(root,task,manifest,attempt,record,1,1)
    path.write_bytes(b"broken")
    assert ex.inspect(root,task,manifest)["status"]=="CORRUPT"
    ex.archive_records(root,task)
    assert ex.inspect(root,task,manifest)["status"]=="PENDING"
    assert list((root/"attempts"/task["id"]).glob("*/*.gz"))


def test_corrected_source_override_and_numeric_result(held):
    root,task,manifest,record=held
    policy=task["identity"]["corrected_source_policy"]
    edges=np.column_stack((np.arange(173),np.arange(1,174)))
    _,corrected=ex.stream_propagate(174,edges,policy["seed_words"],source_override=policy["source_ids"])
    record["corrected_propagation"]=corrected
    record["E6"]["relaxation"]=dict(status="NUMERIC_INDEX_BRACKET",gap=.001,
        estimate=dict(status="NUMERICALLY_RESOLVED",max_gap_rel_error=0.),
        brackets=[dict(lower=.000999,upper=.001001,success=True,
                       lower_counts=[dict(count=1)]*2,upper_counts=[dict(count=2)]*2)])
    status,_=ex.write_result(root,task,manifest,uuid.uuid4().hex,record,1,1)
    assert status=="COMPUTED"
    ex.validate_result(root,task,manifest)


def test_native_original_state_collision(tmp_path):
    class Native:
        root=tmp_path
        rows={"example":{"id":"example"}}
    path=tmp_path/"state"
    path.mkdir()
    target=path/(ex.hashlib.sha256(b"example").hexdigest()+".json")
    assert ex.original_state(Native,"example") is None
    target.write_text(json.dumps(dict(id="example",task=Native.rows["example"],status="COMPUTED")))
    assert ex.original_state(Native,"example")["status"]=="COMPUTED"
    target.write_text("{")
    assert ex.original_state(Native,"example")["status"]=="CORRUPT"
