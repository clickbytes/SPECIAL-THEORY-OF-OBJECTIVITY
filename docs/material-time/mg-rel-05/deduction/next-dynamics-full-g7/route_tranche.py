"""Read-only census and bounded R3 tranche planning from an audited closed commit."""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import subprocess
import shutil
import sys

from archive_source import BASE, extract
from coverage_mapping import projection
from executor import plan, atomic, code_manifest, SCHEMA as R3_SCHEMA, PREFIX as R3_PREFIX
from native import sha, digest
from routing_audit import source_receipt
from revision_routing import routing, CONTRACTS

GIB = 1024**3
SCHEMA = "MG5-R3-closed-tranche-v1"
DEFAULT_DOMAINS = {f"{grammar}/uniform_edge/single_edge/g{g}"
                   for grammar in ("TD", "B") for g in range(3, 7)}


def encoded(value):
    return (json.dumps(value, sort_keys=True, indent=2, allow_nan=False) + "\n").encode()


def digest_bytes(value):
    return hashlib.sha256(value).hexdigest()


def state_path(identifier):
    return "state/" + digest_bytes(identifier.encode()) + ".json"


class ClosedArchive:
    def __init__(self, repo, revision):
        self.repo = Path(repo).resolve()
        self.commit = self.git("rev-parse", revision + "^{commit}").decode().strip()
        if revision != self.commit:
            raise ValueError("supply the exact immutable commit SHA")
        prefix = BASE + "/"
        result = self.git("ls-tree", "-r", "--name-only", self.commit, "--", BASE)
        self.paths = {p[len(prefix):] for p in result.decode().splitlines() if p.startswith(prefix)}

    def git(self, *args):
        return subprocess.check_output(["git", "-C", str(self.repo), *args])

    def blob(self, path):
        if path not in self.paths or Path(path).is_absolute() or ".." in Path(path).parts:
            raise ValueError(f"missing or unsafe committed path: {path}")
        return self.git("show", self.commit + ":" + BASE + "/" + path)

    def receipt(self, path, release_sha):
        raw = self.blob(path)
        row = json.loads(raw)
        if (not path.startswith("window-evidence/pilot-") or row["lane"] != "pilot"
                or row["release_sha256"] != release_sha
                or not {"campaign-audit.json", "campaign-status.json"} <= row["hashes"].keys()
                or row["stage"] not in ("growth", "probe")
                or digest_bytes(self.blob("PILOT-RELEASE.json")) != release_sha):
            raise ValueError("receipt is not for the frozen pilot release")
        for name, value in row["hashes"].items():
            if digest_bytes(self.blob(name)) != value:
                raise ValueError("closed receipt summary digest mismatch")
        audit = json.loads(self.blob("campaign-audit.json"))
        status = json.loads(self.blob("campaign-status.json"))
        if (audit != row["summaries"]["campaign-audit.json"] or audit["errors"]
                or status != row["summaries"]["campaign-status.json"]
                or status["counts"].get("COMPUTED") != audit["checked"]
                or audit["checked"] != sum(p.startswith("state/") and p.endswith(".json") for p in self.paths)
                or status["pilot_tasks"] != 17680 or status["confirm"] != "NOT_RELEASED"
                or status["blind"] != "NOT_RELEASED"):
            raise ValueError("closed receipt is not a full zero-error pilot state census")
        return dict(path=path, sha256=digest_bytes(raw), checked=audit["checked"])


def growth_metadata(archive, identifier, known, code_sha, cache):
    if identifier in cache:
        return cache[identifier]
    path = state_path(identifier)
    if path not in archive.paths:
        result = dict(status="ABSENT")
    else:
        raw = archive.blob(path)
        row = json.loads(raw)
        if (row.get("id") != identifier or row.get("task") != known[identifier]
                or row.get("code_sha256") != code_sha or row.get("status") != "COMPUTED"):
            result = dict(status="NOT_VERIFIED_COMPUTED", state_sha256=digest_bytes(raw))
        else:
            entries = row.get("output_manifest", [])
            paths = [entry["path"] for entry in entries]
            parents = [growth_metadata(archive, parent, known, code_sha, cache)
                       for parent in row["task"]["dependencies"]]
            valid = (bool(entries) and len(paths) == len(set(paths))
                     and all(p in archive.paths and not Path(p).is_absolute() and ".." not in Path(p).parts for p in paths)
                     and all(type(e["size"]) is int and e["size"] > 0 and len(e["sha256"]) == 64 and all(c in "0123456789abcdef" for c in e["sha256"]) for e in entries)
                     and all(p["status"] == "COMPUTED" for p in parents))
            result = dict(status="COMPUTED" if valid else "INCOMPLETE_SOURCE_METADATA",
                          state_sha256=digest_bytes(raw), paths={e["path"]:e["size"] for e in entries})
    cache[identifier] = result
    return result


def g7_gate(path, archive, release_sha, proposals):
    if path is None:
        return set(), None
    path = Path(path).resolve()
    raw = path.read_bytes()
    row = json.loads(raw)
    known = {p["native_probe_id"]: p for p in proposals if p["generation"] == 7}
    ids = row["probe_ids"]
    if (row["schema"] != "MG5-R3-reviewed-g7-allowlist-v1" or row["commit"] != archive.commit
            or row["release_sha256"] != release_sha or not row["review_reference"]
            or len(ids) != len(set(ids)) or not ids or not set(ids) <= known.keys()):
        raise ValueError("invalid reviewed g7 allowlist")
    domains = row["validated_domains"]
    for identifier in ids:
        p = known[identifier]
        domain = "/".join(p[k] for k in ("grammar", "schedule", "initial_graph"))
        if domain not in domains or not domains[domain]:
            raise ValueError("g7 domain lacks explicit validation evidence reference")
        if identifier.rsplit(":", 1)[0] + (":10" if p["tag"] == "base" else ":base") not in ids:
            raise ValueError("g7 allowlist requires both paired probes")
    return set(ids), dict(path=str(path), sha256=digest_bytes(raw), review_reference=row["review_reference"])


def partition(rows, batches, cap):
    if not 1 <= batches <= 3 or cap < 2 or cap % 2:
        raise ValueError("1–3 partitions and an even cap of at least two are required")
    groups = defaultdict(list)
    for row in rows:
        groups[(row["generation"], row["native_growth_id"])].append(row)
    partitions = []
    current = []
    for key in sorted(groups):
        group = sorted(groups[key], key=lambda r:r["tag"])
        if len(group) != 2 or {r["tag"] for r in group} != {"base", "10"}:
            raise ValueError("incomplete paired candidate group")
        if len(current) + len(group) > cap:
            partitions.append(current)
            if len(partitions) == batches:
                return partitions
            current = []
        current.extend(r["native_probe_id"] for r in group)
    if current:
        partitions.append(current)
    return partitions


def engine_contract(entrypoint=None):
    default = Path(__file__).with_name("executor.py")
    path = Path(entrypoint).resolve() if entrypoint else default
    if path == default:
        result = dict(schema=R3_SCHEMA,prefix=R3_PREFIX,code=code_manifest())
    else:
        script = """import importlib.util,json,sys
from pathlib import Path
p=Path(sys.argv[1]);sys.path.insert(0,str(p.parent))
spec=importlib.util.spec_from_file_location(p.stem,p)
m=importlib.util.module_from_spec(spec);sys.modules[p.stem]=m;spec.loader.exec_module(m)
print(json.dumps(dict(schema=m.SCHEMA,prefix=m.PREFIX,code=m.code_manifest()),sort_keys=True))
"""
        result = json.loads(subprocess.check_output([sys.executable,"-c",script,str(path)],cwd=path.parent))
    if CONTRACTS.get(result["schema"]) != result["prefix"] or result["code"]["schema"] != result["schema"]:
        raise ValueError("unsupported engine runtime contract")
    return dict(entrypoint=str(path),entrypoint_sha256=sha(path),schema=result["schema"],prefix=result["prefix"],
                code_sha256=digest(result["code"]),code=result["code"])


def apply_domain_pair_cap(rows, cap):
    if cap is None:
        return
    if cap < 1:
        raise ValueError("domain pair cap must be positive")
    used = defaultdict(set)
    candidates = defaultdict(list)
    for row in rows:
        key = domain_key(row)
        if row["status"] == "PRIOR_OR_RESERVED":
            used[key].add(row["native_growth_id"])
        elif row["status"] == "ELIGIBLE_METADATA":
            candidates[key].append(row)
    for key, group in candidates.items():
        allowed = set(sorted({r["native_growth_id"] for r in group})[:max(0,cap-len(used[key]))])
        for row in group:
            if row["native_growth_id"] not in allowed:
                row["status"] = "DEFERRED_DOMAIN_PAIR_CAP"


def domain_key(proposal):
    return "/".join(proposal[k] for k in ("grammar", "schedule", "initial_graph")) + f"/g{proposal['generation']}"


def approved_domains(requested, proposals):
    valid = {domain_key(p) for p in proposals}
    chosen = set(requested) if requested else DEFAULT_DOMAINS
    if not chosen <= valid:
        raise ValueError("unknown released routing domain")
    return sorted(chosen)


def census(repo, revision, receipt_path, prior, expected_prior, seed, batches, cap, allowlist=None, domains=None, pair_cap=None, entrypoint=None):
    if seed < 0:
        raise ValueError("negative seed")
    archive = ClosedArchive(repo, revision)
    proposals, release, release_sha, known = projection()
    if len({p["native_growth_id"] for p in proposals}) != 768:
        raise ValueError("unexpected pilot growth denominator")
    receipt = archive.receipt(receipt_path, release_sha)
    prior = list(map(lambda p:str(Path(p).resolve()), prior))
    registry = routing(prior)
    ids = set(registry["routes"])
    if len(ids) != expected_prior or not ids <= {p["native_probe_id"] for p in proposals}:
        raise ValueError("prior registry size or released-ID mismatch")
    for item in registry["manifests"]:
        header = json.loads((Path(item["root"])/"manifest.json").read_bytes())
        if header["seed"] != seed or header["native_release_sha256"] != release_sha:
            raise ValueError("prior release or paired seed mismatch")
    approved, gate = g7_gate(allowlist, archive, release_sha, proposals)
    domain_filter = approved_domains(domains, proposals)
    engine = engine_contract(entrypoint)
    growth = {}
    rows = []
    for p in proposals:
        identifier = p["native_probe_id"]
        source = growth_metadata(archive, p["native_growth_id"], known, release["code_sha256"], growth)
        required = {path for ref in p["expected_graphs"] for path in ref["expected_paths"].values()}
        if identifier in ids and state_path(identifier) in archive.paths:
            raise ValueError(f"prior route has an original native state: {identifier}")
        if identifier in ids:
            status = "PRIOR_OR_RESERVED"
        elif state_path(identifier) in archive.paths:
            status = "ORIGINAL_STATE_PRESENT"
        elif source["status"] != "COMPUTED" or not required <= source.get("paths", {}).keys():
            status = "BLOCKED_GROWTH"
        elif p["generation"] == 7 and identifier not in approved:
            status = "DEFERRED_G7_REVIEW"
        elif domain_key(p) not in domain_filter:
            status = "DEFERRED_DOMAIN_REVIEW"
        else:
            status = "ELIGIBLE_METADATA"
        rows.append(dict(native_probe_id=identifier,native_growth_id=p["native_growth_id"],
                         generation=p["generation"],tag=p["tag"], grammar=p["grammar"],
                         schedule=p["schedule"],initial_graph=p["initial_graph"],
                         growth_status=source["status"],status=status))
    groups = defaultdict(list)
    for r in rows:
        groups[(r["generation"],r["native_growth_id"])].append(r)
    for group in groups.values():
        if len(group) != 2 or {r["tag"] for r in group} != {"base", "10"}:
            raise ValueError("release pairing mismatch")
        if any(r["status"] != "ELIGIBLE_METADATA" for r in group):
            for r in group:
                if r["status"] == "ELIGIBLE_METADATA":
                    r["status"] = "DEFERRED_INCOMPLETE_PAIR"
    eligible = [r for r in rows if r["status"] == "ELIGIBLE_METADATA"]
    lower = [r for r in eligible if r["generation"] < 7]
    pending_approved_lower = any(r["generation"] < 7 and domain_key(r) in DEFAULT_DOMAINS
        and r["status"] in ("ELIGIBLE_METADATA", "DEFERRED_DOMAIN_REVIEW", "DEFERRED_INCOMPLETE_PAIR") for r in rows)
    if lower or pending_approved_lower:
        for r in eligible:
            if r["generation"] == 7:
                r["status"] = "DEFERRED_LOWER_PRIORITY"
    apply_domain_pair_cap(rows,pair_cap)
    chosen = partition([r for r in rows if r["status"] == "ELIGIBLE_METADATA"],batches,cap)
    selected = {i for batch in chosen for i in batch}
    for r in rows:
        if r["native_probe_id"] in selected:
            r["status"] = "SELECTED_METADATA"
        elif r["status"] == "ELIGIBLE_METADATA":
            r["status"] = "DEFERRED_TRANCHE_CAP"
    selected_growth = {r["native_growth_id"] for r in rows if r["native_probe_id"] in selected}
    all_files = {}
    pending_growth = list(selected_growth)
    while pending_growth:
        identifier = pending_growth.pop()
        all_files.update(growth[identifier]["paths"])
        pending_growth.extend(parent for parent in known[identifier]["dependencies"] if parent not in selected_growth)
        selected_growth.add(identifier)
    return dict(schema=SCHEMA,stage="METADATA_ONLY",repo=str(archive.repo),commit=archive.commit,
                receipt=receipt,release_sha256=release_sha,seed=seed,requested_batches=batches,cap=cap,
                prior=registry["manifests"],expected_prior=expected_prior,g7_gate=gate,approved_domains=domain_filter,domain_pair_cap=pair_cap,engine=engine,
                total=len(rows),growth_counts=dict(Counter(growth[i]["status"] for i in {p["native_growth_id"] for p in proposals})),
                status_counts=dict(Counter(r["status"] for r in rows)),
                by_generation={str(g):dict(Counter(r["status"] for r in rows if r["generation"]==g)) for g in range(3,8)},
                selected_batches=chosen,selected_artifact_bytes=sum(all_files.values()),rows=rows)


def materialize(report, destination):
    """Existing verifier/extractor remain the admission authority for candidates."""
    repo = Path(report["repo"])
    root = atomic.safe_workspace(destination,repo)
    if root.exists() or root.is_relative_to(repo) or repo.is_relative_to(root):
        raise ValueError("destination must be new and outside native repo")
    if not report["selected_batches"]:
        raise ValueError("no eligible paired work to prepare")
    atomic.enforce_worker_limits()
    parent = next(p for p in root.parents if p.exists())
    if not atomic.resources(parent)["ok"] or shutil.disk_usage(parent).free < 15*GIB + report["selected_artifact_bytes"] + 32*1024**2:
        raise RuntimeError("insufficient resource headroom for archive materialization")
    manifests = [x["root"] for x in report["prior"]]
    if routing(manifests)["manifests"] != report["prior"]:
        raise ValueError("prior registry changed before prepare")
    if engine_contract(report["engine"]["entrypoint"]) != report["engine"]:
        raise ValueError("selected engine changed before prepare")
    root.mkdir(parents=True,exist_ok=False)
    (root/"census.json").write_bytes(encoded(report))
    receipt = extract(repo,report["commit"],root/"source",[i for batch in report["selected_batches"] for i in batch])
    receipt_file = root/"source-receipt.json"
    receipt_file.write_bytes(encoded(receipt))
    results = []
    for index, ids in enumerate(report["selected_batches"],1):
        if not atomic.resources(root)["ok"]:
            raise RuntimeError("resource headroom changed; retain partial candidate artifacts")
        if routing(manifests)["manifests"][:len(report["prior"])] != report["prior"]:
            raise ValueError("prior registry changed during prepare")
        ws = root/f"batch-{index}"
        engine = report["engine"]
        if engine_contract(engine["entrypoint"]) != engine:
            raise ValueError("engine changed during prepare")
        if engine["entrypoint"] == str(Path(__file__).with_name("executor.py")):
            compatible = [m for m in manifests if json.loads((Path(m)/"manifest.json").read_bytes())["schema"] == R3_SCHEMA]
            result = plan(root/"source",ws,ids,False,report["seed"],None,compatible)
        else:
            command = [sys.executable,engine["entrypoint"],"plan","--workspace",str(ws),"--native-root",str(root/"source"),"--seed",str(report["seed"])]
            for identifier in ids:
                command.extend(("--probe-id",identifier))
            for manifest in manifests:
                manifest_schema=json.loads((Path(manifest)/"manifest.json").read_bytes())["schema"]
                if engine["schema"] != R3_SCHEMA or manifest_schema == R3_SCHEMA:
                    command.extend(("--prior-manifest",manifest))
            result = json.loads(subprocess.check_output(command,cwd=Path(engine["entrypoint"]).parent))
        header = json.loads((ws/"manifest.json").read_bytes())
        if header["schema"] != engine["schema"] or header["code_sha256"] != engine["code_sha256"] or header["code"] != engine["code"]:
            raise ValueError("prepared manifest does not match pinned engine")
        actual_ids = {json.loads(line)["identity"]["native_probe_id"] for line in (ws/"tasks.jsonl").read_text().splitlines()}
        if actual_ids != set(ids) or result["ready"] != len(ids) or result["coverage_counts"] != {"READY":len(ids)}:
            raise ValueError("batch source validation incomplete; retain candidate for inspection")
        results.append(dict(workspace=str(ws),ready=len(ids),manifest_sha256=result["manifest_sha256"]))
        manifests.append(str(ws))
    final_registry = routing(manifests)
    if final_registry["manifests"][:len(report["prior"])] != report["prior"]:
        raise ValueError("prior registry changed during prepare")
    outcome = dict(stage="REVIEWABLE_CANDIDATES_ONLY",census_sha256=sha(root/"census.json"),
                   batches=results,routing=final_registry,source=source_receipt(receipt_file))
    (root/"tranche.json").write_bytes(encoded(outcome))
    return outcome


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("census", "prepare"))
    parser.add_argument("--repo", required=True)
    parser.add_argument("--commit", required=True)
    parser.add_argument("--receipt", required=True, help="committed path relative to mg-rel-05")
    parser.add_argument("--prior-manifest", action="append", default=[])
    parser.add_argument("--expected-prior", type=int, required=True)
    parser.add_argument("--seed", type=int, required=True)
    parser.add_argument("--batches", type=int, default=3)
    parser.add_argument("--cap", type=int, default=128)
    parser.add_argument("--g7-allowlist")
    parser.add_argument("--domain", action="append", default=[], help="exact grammar/schedule/initial_graph/generation; overrides default approved low domains")
    parser.add_argument("--domain-pair-cap", type=int, help="cumulative pair cap per exact domain including generation; prior/reserved pairs count")
    parser.add_argument("--executor", help="explicit compatible executor.py or fast_executor.py path; default local R3")
    parser.add_argument("--output", required=True)
    parser.add_argument("--expected-census-sha256")
    a = parser.parse_args()
    report = census(a.repo,a.commit,a.receipt,a.prior_manifest,a.expected_prior,a.seed,a.batches,a.cap,a.g7_allowlist,a.domain,a.domain_pair_cap,a.executor)
    value = encoded(report)
    if a.stage == "census":
        output = atomic.safe_workspace(a.output,a.repo)
        with output.open("xb") as file:
            file.write(value)
        print(json.dumps({"sha256":digest_bytes(value),"status_counts":report["status_counts"],"batches":[len(b) for b in report["selected_batches"]]},indent=2))
    else:
        if digest_bytes(value) != a.expected_census_sha256:
            raise ValueError("census differs from reviewed metadata plan")
        print(json.dumps(materialize(report,a.output),indent=2))


if __name__ == "__main__":
    main()
