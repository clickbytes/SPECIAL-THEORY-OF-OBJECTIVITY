"""Metadata-only full mapping and final-ID binding controls."""
from copy import deepcopy
import pytest
from coverage_mapping import projection,final_identity,uniform_vertex


def fake_inputs(proposal):
    refs=[]
    for g in proposal["expected_graphs"]:
        size=g["generation"]
        inputs={name:dict(path=path,sha256="a"*64,size=123) for name,path in g["expected_paths"].items()}
        refs.append(dict(generation=size,tag=g["tag"],native_probe_id=g["probe_id"],
            native_growth_id=proposal["native_growth_id"],native_release_sha256=proposal["native_release_sha256"],
            native_code_sha256=proposal["native_code_sha256"],n=2+4*(6**size-1)//5,m=6**size,
            metadata_status="COMPLETE" if g["tag"]=="base" else "BLOCKED_TRANSFER",
            graph_sha256="b"*64,snapshot_sha256="a"*64,ordered_edges_sha256="c"*64,
            growth_state_sha256="d"*64,growth_manifest_sha256="e"*64,inputs=inputs,
            source_base_snapshot_sha256="a"*64 if g["tag"]=="10" else None))
    return refs


def test_mapping_and_final_id_requires_verified_input_hashes():
    proposals,release,sha,known=projection()
    assert len(proposals)==7680 and len({row["native_probe_id"] for row in proposals})==7680
    proposal=next(row for row in proposals if row["generation"]==3 and row["tag"]=="10"
                  and row["initial_graph"]=="single_edge")
    refs=fake_inputs(proposal)
    words=[123]
    policy=dict(policy="baseline_paired_seeded_uniform",baseline_graph_sha256="b"*64,
                baseline_snapshot_sha256="a"*64,seed_words=words,
                source_ids=dict(uniform=uniform_vertex(174,words),central=0,peripheral=1))
    first=final_identity(proposal,refs,policy,"f"*64)
    assert first["id"] not in known and first["id"]!=proposal["proposal_id"]
    assert final_identity(proposal,list(reversed(refs)),policy,"f"*64)==first
    assert final_identity(proposal,refs,policy,"9"*64)["id"]!=first["id"]
    missing=deepcopy(refs);missing[0]["inputs"]["snapshot"]["sha256"]=None
    with pytest.raises(ValueError):
        final_identity(proposal,missing,policy,"f"*64)
    wrong=deepcopy(refs);wrong[-1]["source_base_snapshot_sha256"]="9"*64
    with pytest.raises(ValueError):
        final_identity(proposal,wrong,policy,"f"*64)
    with pytest.raises(ValueError):
        final_identity(proposal,refs[:-1],policy,"f"*64)
