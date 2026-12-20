import json
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import e5_trace_manifest_worker as w
import e5_trace_scratch_validator as validator


def _cycle(n):return np.asarray([(i,(i+1)%n) for i in range(n)],dtype=np.int64)

def _star(n):return np.asarray([(0,i) for i in range(1,n)],dtype=np.int64)

def _descriptor(tmp_path,edges,grammar="TD",history=201,root=0,generation=3):
    p=tmp_path/f"g{generation}-{grammar}-{root}.npz";np.savez(p,edges=edges)
    return {"synthetic":True,"snapshot_path":str(p),"n":int(edges.max()+1),"generation":generation,"tag":"base",
        "task":{"family":50,"history":history,"root":root,"grammar":grammar,"q":50,"epsilon":25,
                "kernel":"candidate","schedule":"uniform_edge","initial_graph":"single_edge"}}


def test_synthetic_manifest_fixed_scope_hashes_and_atomic_restart(tmp_path):
    rows=[_descriptor(tmp_path,_cycle(16),"TD",201,0,3),_descriptor(tmp_path,_star(16),"B",201,1,3)]
    manifest_path=tmp_path/"manifest.json";manifest=w.build_synthetic_manifest(rows,manifest_path)
    assert manifest["scope"]=="SYNTHETIC_ONLY" and manifest["manifest_status"]=="NOT_RELEASED"
    assert manifest["probe_count"]==128 and manifest["nested_sensitivity_count"]==32
    assert manifest["selection_complete"] is False and manifest["selection_expected_rows"]==160
    assert manifest["environment"]["numpy_build_sha256"] and "OPENBLAS_NUM_THREADS" in manifest["environment"]["thread_environment"]
    assert manifest["budget"]["max_sparse_matvecs_total"]==2*128*512
    assert json.loads(manifest_path.read_text())["manifest_sha256"]==manifest["manifest_sha256"]
    with pytest.raises(ValueError,match="partial manifest"):
        w.run_manifest(manifest,tmp_path/"out")
    output=tmp_path/"out";first=w.run_manifest(manifest,output,allow_partial_test=True);second=w.run_manifest(manifest,output,allow_partial_test=True)
    assert all(r["status"]=="COMPUTED" for r in first)
    assert all(r["status"]=="ALREADY_COMPLETE" for r in second)
    for row in manifest["rows"]:
        payload=json.loads((output/(row["id"]+".json")).read_text())["payload"]
        assert payload["probe_count"]==128 and payload["nested_sensitivity_count"]==32
        assert payload["probe_stream_sha256"] and payload["nested32_probe_stream_sha256"]
        assert payload["probe_seed_domain"]=="E5-TRACE-v1|probe-rademacher"
        rng=np.random.default_rng(np.random.SeedSequence(payload["probe_seed_words"]))
        probes=rng.choice(np.asarray([-1.,1.]),size=(128,row["n"]))
        import hashlib
        assert payload["probe_stream_sha256"]==hashlib.sha256(np.ascontiguousarray(probes).tobytes()).hexdigest()
        assert payload["nested32_probe_stream_sha256"]==hashlib.sha256(np.ascontiguousarray(probes[:32]).tobytes()).hexdigest()
        assert "row-major" in payload["probe_order"]
        assert payload["worker_source_sha256"]==w.sha256_file(Path(w.__file__).resolve())
        assert np.allclose(payload["uniform_source"]["mean32"],np.mean(np.asarray(payload["raw_probe_curves_uniform"])[:32],axis=0))
        assert payload["paired_probe_trajectory_difference"]["paired_probe_trajectories"] is True


@pytest.mark.parametrize("grammar,family,synthetic",[("C",50,True),("A",51,True),("A",50,False)])
def test_builder_rejects_nonfixed_or_non_synthetic_scope(tmp_path,grammar,family,synthetic):
    row=_descriptor(tmp_path,_cycle(8),grammar)
    row["task"]["family"]=family;row["synthetic"]=synthetic
    with pytest.raises(ValueError):w.build_synthetic_manifest([row])


@pytest.mark.parametrize("field,value",[("schedule","synchronous_generation"),("initial_graph","triangle"),("q",75),("history",209)])
def test_builder_rejects_other_fixed_condition_strata(tmp_path,field,value):
    row=_descriptor(tmp_path,_cycle(8));row["task"][field]=value
    with pytest.raises(ValueError,match="fixed family50-shaped"):
        w.build_synthetic_manifest([row])


def test_worker_detects_corrupt_source_and_corrupt_output(tmp_path):
    row=_descriptor(tmp_path,_cycle(16));manifest=w.build_synthetic_manifest([row]);entry=manifest["rows"][0]
    out=tmp_path/"one.json";w.run_row(manifest,entry["id"],out,allow_partial_test=True)
    data=out.read_text();out.write_text(data.replace("SYNTHETIC_ONLY","SYNTHETIC_BROKEN",1))
    with pytest.raises(ValueError,match="checksum mismatch"):
        w.run_row(manifest,entry["id"],out,allow_partial_test=True)
    out.unlink();p=Path(entry["snapshot_path"]);p.write_bytes(p.read_bytes()+b"x")
    with pytest.raises(ValueError,match="snapshot file hash mismatch"):
        w.run_row(manifest,entry["id"],out,allow_partial_test=True)


def test_retry_rejects_output_from_different_worker_hash(tmp_path):
    row=_descriptor(tmp_path,_cycle(16));m=w.build_synthetic_manifest([row]);entry=m["rows"][0]
    out=tmp_path/"worker-version.json";w.run_row(m,entry["id"],out,allow_partial_test=True)
    envelope=json.loads(out.read_text());envelope["payload"]["worker_source_sha256"]="0"*64
    envelope["payload_sha256"]=w._payload_hash(envelope["payload"]);out.write_text(json.dumps(envelope))
    with pytest.raises(ValueError,match="provenance mismatch"):
        w.run_row(m,entry["id"],out,allow_partial_test=True)


def test_atomic_writer_failure_keeps_existing_file_and_cleans_temp(tmp_path,monkeypatch):
    target=tmp_path/"stable.json";target.write_text('{"old":true}\n')
    def fail_replace(src,dst):raise OSError("synthetic replace failure")
    monkeypatch.setattr(w.os,"replace",fail_replace)
    with pytest.raises(OSError,match="synthetic replace failure"):
        w._write_atomic_json(target,{"new":True})
    assert target.read_text()=='{"old":true}\n'
    assert not list(tmp_path.glob(".stable.json.*.tmp"))


def test_rademacher_trace_matches_small_cycle_reference_within_sampling_error(tmp_path):
    row=_descriptor(tmp_path,_cycle(32));manifest=w.build_synthetic_manifest([row]);entry=manifest["rows"][0]
    output=tmp_path/"trace.json";w.run_row(manifest,entry["id"],output,allow_partial_test=True)
    payload=json.loads(output.read_text())["payload"]
    S,degree=w._symmetric_normalized_adjacency(entry["n"],_cycle(32))
    exact=[];power=np.eye(32)
    for t in range(1,int(w.TIMES[-1])+1):
        power=power@S.toarray()
        if t in set(w.TIMES.tolist()):exact.append(np.trace(power)/32)
    got=np.asarray(payload["uniform_source"]["mean128"])
    assert np.sqrt(np.mean(((got-exact)/np.maximum(exact,1e-12))**2))<.12
    assert payload["uniform_source"]["valid_points_128"]==0
    assert payload["uniform_source"]["ds_status"]=="UNRESOLVED_FEWER_THAN_FOUR_FIXED_POINTS"


def test_irregular_stationary_trace_matches_exact_diagonal_reference(tmp_path):
    edges=_star(16);row=_descriptor(tmp_path,edges);m=w.build_synthetic_manifest([row]);entry=m["rows"][0]
    output=tmp_path/"irregular.json";w.run_row(m,entry["id"],output,allow_partial_test=True);payload=json.loads(output.read_text())["payload"]
    S,degree=w._symmetric_normalized_adjacency(entry["n"],edges);pi=degree/degree.sum();power=np.eye(entry["n"]);exact_u=[];exact_s=[]
    time_set=set(w.TIMES.tolist())
    for t in range(1,int(w.TIMES[-1])+1):
        power=power@S.toarray()
        if t in time_set:
            exact_u.append(np.trace(power)/entry["n"]);exact_s.append(np.trace(np.diag(pi)@power))
    for got,exact in ((payload["uniform_source"]["mean128"],exact_u),(payload["stationary_weighted"]["mean128"],exact_s)):
        got=np.asarray(got);exact=np.asarray(exact)
        assert np.sqrt(np.mean(((got-exact)/np.maximum(exact,1e-12))**2))<.20
    assert payload["paired_probe_trajectory_difference"]["status"]=="UNRESOLVED"


def test_regular_cycle_has_computed_paired_probe_bootstrap(tmp_path):
    row=_descriptor(tmp_path,_cycle(1024));m=w.build_synthetic_manifest([row]);entry=m["rows"][0]
    output=tmp_path/"cycle1024.json";w.run_row(m,entry["id"],output,allow_partial_test=True);payload=json.loads(output.read_text())["payload"]
    paired=payload["paired_probe_trajectory_difference"]
    assert paired["status"]=="COMPUTED" and paired["paired_probe_trajectories"] is True
    assert paired["valid"]==w.BOOTSTRAPS
    assert np.allclose(paired["difference_stationary_minus_uniform_ci95"],[0,0],atol=1e-14)
    selected=payload["uniform_source"]["ds_probe_bootstrap_mask_reselected"]
    assert selected["replicates"]==w.BOOTSTRAPS
    assert selected["valid"]+selected["unresolved"]==w.BOOTSTRAPS
    assert selected["valid_points_quantiles"] is not None


def test_independent_cycle_validator_checks_frozen_mask_bias_width_and_curve_error(tmp_path):
    edges=_cycle(4096);row=_descriptor(tmp_path,edges);m=w.build_synthetic_manifest([row]);entry=m["rows"][0]
    output=tmp_path/"cycle4096.json";w.run_row(m,entry["id"],output,allow_partial_test=True)
    payload=json.loads(output.read_text())["payload"]
    exact=validator.exact_cycle(4096)
    result=validator.validate(payload,exact,exact)
    assert result["status"]=="PASS_SCRATCH_REFERENCE_GATES"
    for source in result["gates"].values():
        assert source["mask_match"] and source["curve_rmse_le_5pct"]
        assert source["finite_ds_relative_bias_le_5pct"] and source["finite_ds_ci_full_width_le_10pct"]


def test_manifest_checksum_and_environment_are_revalidated(tmp_path):
    row=_descriptor(tmp_path,_cycle(8));m=w.build_synthetic_manifest([row]);bad=dict(m);bad["manifest_status"]="RELEASED"
    with pytest.raises(ValueError,match="unreleased synthetic manifests"):
        w.run_manifest(bad,tmp_path/"out",allow_partial_test=True)
    bad=dict(m);bad["rows"]=[dict(m["rows"][0],generation=4)]
    with pytest.raises(ValueError,match="manifest checksum mismatch"):
        w.run_manifest(bad,tmp_path/"out",allow_partial_test=True)
    bad=dict(m);bad["environment"]=dict(m["environment"],numpy="different")
    body=dict(bad);body.pop("manifest_sha256");bad["manifest_sha256"]=__import__("hashlib").sha256(w._canonical_json(body)).hexdigest()
    with pytest.raises(ValueError,match="pinned numerical environment mismatch"):
        w.run_manifest(bad,tmp_path/"out",allow_partial_test=True)
