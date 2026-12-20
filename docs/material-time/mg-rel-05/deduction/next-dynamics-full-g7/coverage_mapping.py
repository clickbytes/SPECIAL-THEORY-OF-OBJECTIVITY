"""Metadata-only full-probe coverage and separate verified input ID template."""
from pathlib import Path
from collections import Counter
import gzip
import json
import re
import sys
import hashlib

HERE=Path(__file__).resolve().parent
LAB=HERE.parents[1]
sys.path.insert(0,str(LAB))
sys.path.insert(0,str(HERE.parent/"next-decision-N-supplement"))
import campaign
import mechanisms as m
import scaling
from native import sha,digest,canonical
sys.path.insert(0,str(HERE.parent/"next-decision-N-correction"))
from corrected import uniform_vertex

SCHEMA="MG5-D01-R3-FULL-PROBE-DRAFT-V1"
HASH=re.compile(r"^[0-9a-f]{64}$")


def expected_graphs(pr):
    task=m.Task(**pr["task"])
    graphs=[]
    for g in range(3,pr["generation"]+1):
        for tag in (("base","10") if pr["tag"]=="10" else ("base",)):
            folder=Path("data")/task.key
            stem=f"g{g}-{tag}"
            paths=dict(row=str(folder/f"{stem}.json"),snapshot=str(folder/f"{stem}.npz"),
                       metadata=str(folder/f"{stem}.meta-v1.json"))
            if tag=="base":
                paths["metadata_payload"]=str(folder/f"{stem}.meta-v1.npz")
            graphs.append(dict(generation=g,tag=tag,probe_id=f"probe:{task.key}:g{g}:{tag}",
                               expected_paths=paths))
    return graphs


def projection():
    release_path=LAB/"PILOT-RELEASE.json"
    rows,release=campaign.validate_release(release_path,campaign.load_plan())
    known={row["id"]:row for row in rows}
    release_sha=sha(release_path)
    proposals=[]
    for row in rows:
        if row["kind"]!="probe" or set(row["experiments"])!={"E5","E6","E7"}:
            continue
        task=m.Task(**row["task"])
        if task.family!=50 or task.grammar not in ("TD","B") or len(row["dependencies"])!=1:
            raise ValueError("unexpected released probe domain")
        growth=known[row["dependencies"][0]]
        if growth["kind"]!="growth" or growth["task"]!=row["task"]:
            raise ValueError("native growth dependency mismatch")
        native_row_sha=digest(row)
        growth_sha=digest(growth)
        proposal=dict(schema=SCHEMA,native_release_sha256=release_sha,native_code_sha256=release["code_sha256"],
                      native_probe_id=row["id"],native_probe_row_sha256=native_row_sha,
                      native_growth_id=growth["id"],native_growth_row_sha256=growth_sha,
                      task=row["task"],generation=row["generation"],tag=row["tag"],
                      grammar=task.grammar,schedule=task.schedule,initial_graph=task.initial_graph,
                      expected_graphs=expected_graphs(row),native_e5_seed_words=scaling._seed_words(task,row["generation"],row["tag"]),
                      admission_status="UNVERIFIED_INPUT",final_task_id=None,source_refs=None)
        proposal["proposal_id"]="MG5-PROBE-R3-PROPOSAL-"+digest({key:proposal[key] for key in
            ("schema","native_release_sha256","native_probe_id","native_probe_row_sha256","native_growth_row_sha256")})
        proposals.append(proposal)
    ids={row["proposal_id"] for row in proposals}
    if len(proposals)!=7680 or len(ids)!=7680 or ids&known.keys():
        raise ValueError("draft/native ledger coverage or collision mismatch")
    return proposals,release,release_sha,known


def check_hash(value):
    return isinstance(value,str) and HASH.fullmatch(value) is not None


def final_identity(proposal,refs,source_policy,release_code_sha256):
    """Build a distinct unopened-full identity after external source verification.

    The caller must actually use NativeCatalog and a drained admission audit;
    this function verifies completeness and identity binding, not file contents.
    """
    if proposal.get("schema")!=SCHEMA or not check_hash(release_code_sha256):
        raise ValueError("invalid proposal/revision")
    task=m.Task(**proposal["task"])
    if task.family!=50 or task.grammar not in ("TD","B"):
        raise ValueError("unreleased family or grammar")
    by_graph={(ref["generation"],ref["tag"]):ref for ref in refs}
    expected={(x["generation"],x["tag"]):x for x in proposal["expected_graphs"]}
    if len(by_graph)!=len(refs) or set(by_graph)!=set(expected):
        raise ValueError("missing or duplicate verified graph input")
    growth_states=set();growth_manifests=set()
    n0,m0={"single_edge":(2,1),"path_2":(3,2),"triangle":(3,3)}[task.initial_graph]
    for key,ref in by_graph.items():
        g,tag=key
        wanted=expected[key]
        if (ref["native_probe_id"]!=wanted["probe_id"]
                or ref["native_growth_id"]!=proposal["native_growth_id"]
                or ref["native_release_sha256"]!=proposal["native_release_sha256"]
                or ref["native_code_sha256"]!=proposal["native_code_sha256"]
                or ref["n"]!=n0+4*m0*(6**g-1)//5 or ref["m"]!=m0*6**g):
            raise ValueError("verified graph native identity mismatch")
        if ref["metadata_status"]!=("COMPLETE" if tag=="base" else "BLOCKED_TRANSFER"):
            raise ValueError("unexpected native metadata domain")
        for field in ("graph_sha256","snapshot_sha256","ordered_edges_sha256",
                      "growth_state_sha256","growth_manifest_sha256"):
            if not check_hash(ref.get(field)):
                raise ValueError("missing verified graph or growth hash")
        growth_states.add(ref["growth_state_sha256"]);growth_manifests.add(ref["growth_manifest_sha256"])
        if set(ref["inputs"])!=set(wanted["expected_paths"]):
            raise ValueError("incomplete verified per-input manifest")
        for name,expected_path in wanted["expected_paths"].items():
            item=ref["inputs"][name]
            if item.get("path")!=expected_path or not check_hash(item.get("sha256")) or item.get("size",0)<=0:
                raise ValueError("invalid per-input path/hash")
        if ref["inputs"]["snapshot"]["sha256"]!=ref["snapshot_sha256"]:
            raise ValueError("snapshot hash binding mismatch")
        if tag=="10" and ref.get("source_base_snapshot_sha256")!=by_graph[(g,"base")]["snapshot_sha256"]:
            raise ValueError("disturbance baseline source mismatch")
    if len(growth_states)!=1 or len(growth_manifests)!=1:
        raise ValueError("inconsistent growth-state provenance across inputs")
    baseline=by_graph[(proposal["generation"],"base")]
    words=source_policy.get("seed_words")
    ids=source_policy.get("source_ids",{})
    if (source_policy.get("policy")!="baseline_paired_seeded_uniform"
            or source_policy.get("baseline_graph_sha256")!=baseline["graph_sha256"]
            or source_policy.get("baseline_snapshot_sha256")!=baseline["snapshot_sha256"]
            or not isinstance(words,list) or not words or
            any(not isinstance(word,int) or word<0 for word in words)
            or set(ids)!={"uniform","central","peripheral"}
            or any(not isinstance(value,int) or not 0<=value<baseline["n"] for value in ids.values())
            or ids["uniform"]!=uniform_vertex(baseline["n"],words)):
        raise ValueError("invalid corrected source policy")
    identity=dict(schema=SCHEMA,route="UNOPENED_FULL",proposal_id=proposal["proposal_id"],
                  native_release_sha256=proposal["native_release_sha256"],native_code_sha256=proposal["native_code_sha256"],
                  native_probe_id=proposal["native_probe_id"],native_probe_row_sha256=proposal["native_probe_row_sha256"],
                  native_growth_id=proposal["native_growth_id"],native_growth_row_sha256=proposal["native_growth_row_sha256"],
                  graph_inputs=[by_graph[key] for key in sorted(by_graph)],
                  native_e5_seed_words=proposal["native_e5_seed_words"],corrected_source_policy=source_policy,
                  release_code_sha256=release_code_sha256)
    identifier="MG5-PROBE-R3-"+digest(identity)
    if identifier in (proposal["native_probe_id"],proposal["proposal_id"]):
        raise ValueError("native or draft identity collision")
    return dict(id=identifier,identity=identity)


def main(output):
    output=Path(output)
    if output.exists():
        raise ValueError("draft mapping already exists")
    output.mkdir()
    proposals,release,release_sha,known=projection()
    raw=b"".join(canonical(row)+b"\n" for row in proposals)
    target=output/"coverage.jsonl.gz"
    target.write_bytes(gzip.compress(raw,compresslevel=6,mtime=0))
    counts={}
    for fields in (("generation",),("grammar",),("tag",),("schedule","initial_graph"),("generation","grammar","tag")):
        values=Counter("/".join(str(row[key]) for key in fields) for row in proposals)
        counts["/".join(fields)]=dict(sorted(values.items()))
    summary=dict(schema=SCHEMA,status="METADATA_ONLY_NO_DISPATCH",native_release_sha256=release_sha,
                 native_code_sha256=release["code_sha256"],native_ledger_count=len(known),
                 ledger_files=release["ledger_files"],proposal_count=len(proposals),native_id_collisions=0,
                 source_hashes_verified=0,final_ids_admitted=0,raw_sha256=hashlib.sha256(raw).hexdigest(),
                 compressed_sha256=sha(target),counts=counts)
    (output/"coverage-summary.json").write_text(json.dumps(summary,indent=2,allow_nan=False)+"\n")
    print(summary["proposal_count"],summary["counts"]["generation"],summary["counts"]["grammar"])


if __name__=="__main__":
    main(sys.argv[1] if len(sys.argv)>1 else HERE/"coverage-evidence")
